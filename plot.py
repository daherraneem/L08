"""Plot score vs noise level for one version's results.

Usage: python plot.py [--version A]   (installed Python; matplotlib is blocked under uv)
Reads results/<V>.csv, writes results/noise-<V>.png. Rows without a judge score
(loops blocked before finishing) are skipped. The 0% point (no noise) is shared
by both panels. cosine_sim is null on this machine, so it is not plotted.
"""
import argparse
import csv
from statistics import mean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from loop_steps import ROOT

LEVELS = [0.0, 0.2, 0.4]
SERIES = [  # (key, label, colour, marker) - palette slots 1 and 2
    ("levenshtein_sim", "levenshtein_sim", "#257de0", "o"),
    ("judge", "judge_score / 5", "#f47230", "s"),
]
INK, INK_2, GRID = "#191919", "#666666", "#e5e5e5"


def load(version):
    with open(ROOT / "results" / f"{version}.csv", encoding="utf-8", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["judge_score"]]
    for r in rows:
        r["level"] = float(r["level"])
        r["levenshtein_sim"] = float(r["levenshtein_sim"])
        r["judge"] = int(r["judge_score"]) / 5
    return rows


def curve(rows, kind, key):
    """Mean of `key` over texts at each level; level 0 is the 'none' condition."""
    points = []
    for level in LEVELS:
        noise = "none" if level == 0 else kind
        values = [r[key] for r in rows if r["noise"] == noise and r["level"] == level]
        points.append((level * 100, mean(values), len(values)))
    return points


def main(argv=None):
    parser = argparse.ArgumentParser(description="Plot score vs noise level.")
    parser.add_argument("--version", default="A")
    args = parser.parse_args(argv)
    rows = load(args.version)

    fig, axes = plt.subplots(1, 2, figsize=(10, 4.6), sharey=True)
    for ax, (kind, title) in zip(axes, [("char", "Character noise"), ("word", "Word noise")]):
        for key, label, colour, marker in SERIES:
            pts = curve(rows, kind, key)
            xs, ys = [p[0] for p in pts], [p[1] for p in pts]
            ax.plot(xs, ys, color=colour, lw=2, marker=marker, ms=8, label=label,
                    markeredgecolor="white", markeredgewidth=1.5, zorder=3)
            ax.annotate(f"{ys[-1]:.2f}", (xs[-1], ys[-1]), xytext=(8, 0),
                        textcoords="offset points", va="center", color=INK, fontsize=9)
        counts = [p[2] for p in curve(rows, kind, "judge")]
        ax.set_title(title, color=INK, fontsize=12, loc="left")
        ax.set_xlabel("Noise level (% of letters / words)", color=INK_2)
        ax.set_xticks([0, 20, 40], [f"0%\nn={counts[0]}", f"20%\nn={counts[1]}", f"40%\nn={counts[2]}"])
        ax.set_xlim(-3, 48)
        ax.set_ylim(0, 1)
        ax.grid(axis="y", color=GRID, lw=0.8)
        ax.tick_params(colors=INK_2, length=0)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color(GRID)
    axes[0].set_ylabel("Score (0-1, mean over texts)", color=INK_2)
    axes[1].legend(loc="upper right", frameon=False, labelcolor=INK)

    fig.suptitle(f"Version {args.version}: back-translation quality vs input noise",
                 x=0.06, ha="left", color=INK, fontsize=14)
    fig.text(0.06, 0.015,
             "Note: cosine_sim is not shown - it is null on this machine (Windows Application Control "
             "blocks the embedding libraries).\nBlocked loops are skipped (n = texts per point). "
             "Loops with broken chains (wrong language, refusals) are included.",
             color=INK_2, fontsize=8.5, ha="left", va="bottom")
    fig.tight_layout(rect=(0, 0.09, 1, 0.95))
    out = ROOT / "results" / f"noise-{args.version}.png"
    fig.savefig(out, dpi=150, facecolor="white")
    print(f"wrote {out}")
    for kind in ("char", "word"):
        for key, label, *_ in SERIES:
            print(kind, label, [(x, round(y, 3), n) for x, y, n in curve(rows, kind, key)])


if __name__ == "__main__":
    main()
