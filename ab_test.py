"""Paired permutation test: is version B better than version A?

Standard library only. Usage: python ab_test.py [--a A] [--b B] [--n 10000] [--seed 0]
Pairs results/<A>.csv and results/<B>.csv by (text, noise, level), keeps pairs where
both have a result, and tests judge_score and levenshtein_sim (cosine_sim is null on
this machine). H0: B is not better than A. One-sided p from random sign flips of the
paired differences (B - A). Writes results/ab.md.
"""
import argparse
import csv
import random
import statistics
import sys

from loop_steps import ROOT

METRICS = ["judge_score", "levenshtein_sim"]


def load(version):
    with open(ROOT / "results" / f"{version}.csv", encoding="utf-8", newline="") as f:
        return {(r["text"], r["noise"], r["level"]): r for r in csv.DictReader(f)}


def has_result(row):
    return row is not None and row["judge_score"] != ""


def permutation_test(diffs, n, seed):
    """One-sided p for mean(diffs) > 0 under random sign flips: (hits + 1) / (n + 1)."""
    rng = random.Random(seed)
    observed = statistics.mean(diffs)
    hits = 0
    for _ in range(n):
        flipped = statistics.mean(d if rng.random() < 0.5 else -d for d in diffs)
        if flipped >= observed:
            hits += 1
    return (hits + 1) / (n + 1)


def analyse(pairs, metric, n, seed):
    a = [float(ra[metric]) for _, ra, _ in pairs]
    b = [float(rb[metric]) for _, _, rb in pairs]
    diffs = [y - x for x, y in zip(a, b)]
    sd = statistics.stdev(diffs)
    return {"mean_a": statistics.mean(a), "mean_b": statistics.mean(b),
            "mean_diff": statistics.mean(diffs), "sd_diff": sd,
            "effect": statistics.mean(diffs) / sd if sd else None,
            "p": permutation_test(diffs, n, seed)}


def conclusion(results, a, b, alpha=0.05):
    better = [m for m in METRICS if results[m]["p"] < alpha]
    if len(better) == len(METRICS):
        return f"{b} is better than {a} (p < {alpha} on both judge_score and levenshtein_sim)."
    if not better:
        ps = ", ".join(f"{m} p = {results[m]['p']:.3f}" for m in METRICS)
        return f"There is no evidence that {b} is better than {a} ({ps})."
    other = [m for m in METRICS if m not in better][0]
    return (f"{b} is better than {a} on {better[0]} (p = {results[better[0]]['p']:.3f}), but there is "
            f"no evidence that {b} is better than {a} on {other} (p = {results[other]['p']:.3f}).")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--a", default="A")
    parser.add_argument("--b", default="B")
    parser.add_argument("--n", type=int, default=10_000, help="random sign flips (default 10000)")
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")

    A, B = load(args.a), load(args.b)
    pairs, skipped = [], []
    for key in sorted(set(A) | set(B)):
        ok_a, ok_b = has_result(A.get(key)), has_result(B.get(key))
        if ok_a and ok_b:
            pairs.append((key, A[key], B[key]))
        else:
            missing = [v for v, ok in ((args.a, ok_a), (args.b, ok_b)) if not ok]
            skipped.append((key, missing))
    results = {m: analyse(pairs, m, args.n, args.seed) for m in METRICS}
    sentence = conclusion(results, args.a, args.b)

    fmt = lambda x: "n/a" if x is None else f"{x:.3f}"
    lines = [f"# A/B test: version {args.b} vs version {args.a}", "",
             f"**H0:** {args.b} is not better than {args.a}. "
             f"**H1:** {args.b} is better than {args.a} (one-sided).", "",
             f"**Conclusion:** {sentence}", "",
             "## Method", "",
             f"- Paired by (text, noise, level); only pairs where both versions have a result.",
             f"- Paired permutation test on the differences {args.b} - {args.a}: {args.n:,} random sign "
             f"flips, seed {args.seed}, one-sided p = (flips with mean >= observed + 1) / ({args.n:,} + 1).",
             "- Effect size = mean difference / standard deviation of the differences.",
             "- cosine_sim is null on this machine (Windows Application Control blocks the embedding "
             "libraries), so levenshtein_sim replaces it.", "",
             f"## Pairs: {len(pairs)} used, {len(skipped)} skipped", ""]
    lines += [f"- skipped {k[0]} / {k[1]} {k[2]}: no result in {' and '.join(m)}" for k, m in skipped]
    lines += ["", "## Results", "",
              f"| metric | mean {args.a} | mean {args.b} | mean difference ({args.b} - {args.a}) | "
              "p (one-sided) | effect size |", "|---|---|---|---|---|---|"]
    for m in METRICS:
        r = results[m]
        lines.append(f"| {m} | {r['mean_a']:.3f} | {r['mean_b']:.3f} | {r['mean_diff']:+.3f} | "
                     f"{r['p']:.4f} | {fmt(r['effect'])} |")
    lines += ["", "## Note", "",
              "According to the experimenter, this test (H0, metrics, number of flips, seed and decision "
              "rule) was planned before the A/B diagnosis (results/ab-diagnosis.md) and was not changed "
              "after seeing B's results.", ""]
    (ROOT / "results" / "ab.md").write_text("\n".join(lines), encoding="utf-8")

    print(f"pairs used: {len(pairs)}; skipped: {[(k, m) for k, m in skipped]}")
    for m in METRICS:
        print(m, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in results[m].items()})
    print(sentence)


if __name__ == "__main__":
    main()
