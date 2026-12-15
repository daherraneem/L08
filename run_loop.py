"""Run the translation-loop grid for one prompt version. Standard library only.

Usage: python run_loop.py --version A [--workers 4]

For every texts/t*.txt x noise condition: noise (seed 42) -> translator-fr ->
translator-he -> translator-en (haiku) -> judge_tools.py metrics -> judge (sonnet).
Every intermediate text goes to runs/log-<V>.jsonl; one row per loop goes to
results/<V>.csv.
"""
import argparse
import csv
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from loop_steps import (ROOT, Logger, StepError, add_noise, call_claude, chain_ok,
                        is_english, metrics, parse_judge, read_text)

CONDITIONS = [("none", 0.0), ("char", 0.2), ("char", 0.4), ("word", 0.2), ("word", 0.4)]
SEED = 42
CHAIN = [("translator-fr", "haiku"), ("translator-he", "haiku"), ("translator-en", "haiku")]
JUDGE_MODEL = "sonnet"
FIELDS = ["text", "noise", "level", "cosine_sim", "levenshtein_sim", "judge_score",
          "meaning_preserved", "final_is_english", "chain_ok", "input_tokens", "output_tokens", "cost_usd", "seconds"]


def load_prompts(version):
    folder = ROOT / "versions" / version
    prompts = {name: read_text(folder / f"{name}.md").strip() for name, _ in CHAIN}
    prompts["judge"] = read_text(ROOT / "versions" / "judge.md").strip()
    return prompts


def judge_input(original, final, scores):
    return (f"ORIGINAL:\n{original}\n\nFINAL:\n{final}\n\n"
            "judge_tools.py metrics (already computed for you; do not run anything):\n"
            f"{json.dumps(scores)}")


def run_one(version, prompts, text_path, kind, level, log):
    """One full loop; returns its CSV row."""
    ctx = {"version": version, "text": text_path.name, "noise": kind, "level": level}
    start = time.monotonic()
    totals = {"input_tokens": 0, "output_tokens": 0, "cost_usd": 0.0}

    original = read_text(text_path).strip()
    log.write(**ctx, step="original", output=original)
    current = add_noise(text_path, kind, level, SEED)
    log.write(**ctx, step="noise", seed=SEED, output=current)

    def claude_step(name, model, text):
        result = call_claude(model, prompts[name], text)
        for key in totals:
            totals[key] += result[key]
        log.write(**ctx, step=name, model=model, input=text, output=result["text"],
                  **{k: result[k] for k in ("input_tokens", "output_tokens", "cost_usd", "seconds")})
        return result["text"]

    outputs = {}
    for name, model in CHAIN:
        current = outputs[name] = claude_step(name, model, current)

    scores = metrics(original, current, ROOT / "runs" / f"tmp-{version}",
                     f"{text_path.stem}-{kind}-{level}")
    log.write(**ctx, step="metrics", output=scores)
    verdict = parse_judge(claude_step("judge", JUDGE_MODEL, judge_input(original, current, scores)))
    log.write(**ctx, step="verdict", output=verdict)

    return {"text": text_path.name, "noise": kind, "level": level,
            "cosine_sim": scores.get("cosine_sim"), "levenshtein_sim": scores.get("levenshtein_sim"),
            "judge_score": verdict.get("score"), "meaning_preserved": verdict.get("meaning_preserved"),
            "final_is_english": is_english(current), "chain_ok": chain_ok(outputs),
            "input_tokens": totals["input_tokens"], "output_tokens": totals["output_tokens"],
            "cost_usd": round(totals["cost_usd"], 6), "seconds": round(time.monotonic() - start, 1)}


def safe_run(version, prompts, text_path, kind, level, log):
    """run_one, but a failure becomes a logged, mostly empty row instead of a crash."""
    try:
        row = run_one(version, prompts, text_path, kind, level, log)
        print(f"done  {text_path.name} {kind} {level}: score {row['judge_score']}, "
              f"lev {row['levenshtein_sim']}, {row['seconds']}s", flush=True)
        return row
    except (StepError, OSError, ValueError) as exc:
        log.write(version=version, text=text_path.name, noise=kind, level=level,
                  step="error", output=f"{type(exc).__name__}: {exc}")
        print(f"FAIL  {text_path.name} {kind} {level}: {exc}", file=sys.stderr, flush=True)
        return {"text": text_path.name, "noise": kind, "level": level}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Run the translation-loop grid.")
    parser.add_argument("--version", required=True, help="prompt version folder, e.g. A or B")
    parser.add_argument("--workers", type=int, default=4, help="loops in parallel (default 4)")
    args = parser.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

    prompts = load_prompts(args.version)
    texts = sorted((ROOT / "texts").glob("t*.txt"))
    grid = [(t, kind, level) for t in texts for kind, level in CONDITIONS]
    run_id = time.strftime("%Y%m%d-%H%M%S")
    log = Logger(ROOT / "runs" / f"log-{args.version}.jsonl", run_id)
    print(f"version {args.version}: {len(grid)} loops, {args.workers} in parallel, run {run_id}")

    start = time.monotonic()
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        rows = list(pool.map(lambda g: safe_run(args.version, prompts, *g, log), grid))

    out = ROOT / "results" / f"{args.version}.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)

    failed = sum(1 for r in rows if r.get("judge_score") is None)
    cost = sum(r.get("cost_usd") or 0 for r in rows)
    print(f"wrote {out} ({len(rows)} rows, {failed} failed), "
          f"cost ${cost:.4f}, {time.monotonic() - start:.0f}s")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
