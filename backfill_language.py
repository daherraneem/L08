"""Add the final_is_english and chain_ok columns to an existing results/<V>.csv from runs/log-<V>.jsonl.

No claude calls. Uses the latest run in the log. Standard library only.
Usage: python backfill_language.py --version A
"""
import argparse
import csv
import json
import sys

from loop_steps import LANGUAGE_CHECKS, ROOT, chain_ok, is_english
from run_loop import FIELDS


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--version", required=True)
    args = parser.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")

    entries = [json.loads(line) for line in
               open(ROOT / "runs" / f"log-{args.version}.jsonl", encoding="utf-8")]
    latest = max(e["run_id"] for e in entries)
    outputs = {}  # (text, noise, level) -> {step: output}
    for e in entries:
        if e["run_id"] == latest and e["step"] in LANGUAGE_CHECKS:
            outputs.setdefault((e["text"], e["noise"], str(e["level"])), {})[e["step"]] = e["output"]

    path = ROOT / "results" / f"{args.version}.csv"
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        steps = outputs.get((row["text"], row["noise"], row["level"]))
        complete = steps is not None and len(steps) == len(LANGUAGE_CHECKS)
        row["final_is_english"] = is_english(steps["translator-en"]) if complete else ""
        row["chain_ok"] = chain_ok(steps) if complete else ""

    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    for col in ("final_is_english", "chain_ok"):
        flagged = [f"{r['text']} {r['noise']} {r['level']}" for r in rows if r[col] is False]
        print(f"{col} False: {flagged or 'none'}")
    print(f"run {latest}: updated {path} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
