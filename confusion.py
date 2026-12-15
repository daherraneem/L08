"""Compare the judge and levenshtein_sim with the human labels.

Usage: python confusion.py [--version A] [--threshold 0.6]   (installed Python)
Joins results/human.csv with results/<V>.csv through results/human-key.csv
(id -> text, noise, level). Positive = meaning kept. Writes results/confusion.md
and results/confusion.png. cosine_sim is null on this machine, so
levenshtein_sim >= threshold stands in for it.
"""
import argparse
import csv
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from loop_steps import ROOT

INK, INK_2 = "#191919", "#666666"
BLUES = ["#ffffff", "#cce3fd", "#84b9f3", "#338ced", "#1757ac"]  # sequential blue ramp


def read_csv(name):
    with open(ROOT / "results" / name, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def load(version):
    human = read_csv("human.csv")
    for row in human:
        if row["human_kept"] not in ("yes", "no"):
            sys.exit(f"STOP: row {row['id']} has human_kept = {row['human_kept']!r}; "
                     "it must be exactly 'yes' or 'no'.")
    key = {r["id"]: (r["text"], r["noise"], r["level"]) for r in read_csv("human-key.csv")}
    results = {(r["text"], r["noise"], r["level"]): r for r in read_csv(f"{version}.csv")}
    joined = []
    for row in human:
        res = results[key[row["id"]]]
        joined.append({"id": row["id"], "text": res["text"], "noise": res["noise"],
                       "level": res["level"], "human": row["human_kept"] == "yes",
                       "judge": res["meaning_preserved"] == "True",
                       "lev": float(res["levenshtein_sim"])})
    return joined


def confusion(rows, predict):
    m = {"TP": 0, "FP": 0, "FN": 0, "TN": 0}
    for r in rows:
        p, h = predict(r), r["human"]
        m[("T" if p == h else "F") + ("P" if p else "N")] += 1
    n = sum(m.values())
    m["accuracy"] = (m["TP"] + m["TN"]) / n
    m["precision"] = m["TP"] / (m["TP"] + m["FP"]) if m["TP"] + m["FP"] else None
    m["recall"] = m["TP"] / (m["TP"] + m["FN"]) if m["TP"] + m["FN"] else None
    return m


def fmt(x):
    return "n/a" if x is None else f"{x:.2f}"


def write_md(rows, mats, threshold, path):
    yn = lambda b: "yes" if b else "no"
    lines = ["# Confusion matrices: judge and Levenshtein vs human labels", "",
             f"Positive = meaning kept. n = {len(rows)} loops from results/human.csv. "
             f"cosine_sim is null on this machine, so levenshtein_sim >= {threshold} replaces it.", "",
             "## Rows", "", "| id | text | noise | level | human | judge | levenshtein_sim | lev >= "
             f"{threshold} |", "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['id']} | {r['text']} | {r['noise']} | {r['level']} | {yn(r['human'])} | "
                     f"{yn(r['judge'])} | {r['lev']:.4f} | {yn(r['lev'] >= threshold)} |")
    lines += ["", "## Metrics", "", "| method | TP | FP | FN | TN | accuracy | precision | recall |",
              "|---|---|---|---|---|---|---|---|"]
    for name, m in mats:
        lines.append(f"| {name} | {m['TP']} | {m['FP']} | {m['FN']} | {m['TN']} | "
                     f"{fmt(m['accuracy'])} | {fmt(m['precision'])} | {fmt(m['recall'])} |")
    lines += ["", "precision = TP / (TP + FP); recall = TP / (TP + FN); n/a = no positive predictions.", ""]
    path.write_text("\n".join(lines), encoding="utf-8")


def draw(mats, path):
    fig, axes = plt.subplots(1, 2, figsize=(9, 4.4))
    top = max(max(m[k] for k in ("TP", "FP", "FN", "TN")) for _, m in mats)
    for ax, (name, m) in zip(axes, mats):
        # rows = predicted (kept, not kept); columns = human (kept, not kept)
        grid = [[("TP", m["TP"]), ("FP", m["FP"])], [("FN", m["FN"]), ("TN", m["TN"])]]
        for i, row in enumerate(grid):
            for j, (label, v) in enumerate(row):
                colour = BLUES[round(v / top * (len(BLUES) - 1))] if top else BLUES[0]
                ax.add_patch(plt.Rectangle((j, 1 - i), 0.97, 0.97, color=colour))
                text_ink = "white" if colour in BLUES[3:] else INK
                ax.text(j + 0.485, 1.485 - i, f"{v}", ha="center", va="center",
                        fontsize=22, color=text_ink)
                ax.text(j + 0.485, 1.2 - i, label, ha="center", va="center",
                        fontsize=9, color=text_ink)
        ax.set_xlim(0, 2)
        ax.set_ylim(0, 2)
        ax.set_xticks([0.485, 1.485], ["human: kept", "human: not kept"])
        ax.set_yticks([1.485, 0.485], ["predicted:\nkept", "predicted:\nnot kept"])
        ax.tick_params(length=0, colors=INK_2)
        for side in ax.spines.values():
            side.set_visible(False)
        ax.set_aspect("equal")
        ax.set_title(f"{name}\naccuracy {fmt(m['accuracy'])} · precision {fmt(m['precision'])} · "
                     f"recall {fmt(m['recall'])}", color=INK, fontsize=10.5, loc="left")
    fig.suptitle("Agreement with human labels (positive = meaning kept)", x=0.04, ha="left",
                 color=INK, fontsize=13)
    fig.text(0.04, 0.02, "Note: cosine_sim is null on this machine (Windows Application Control blocks "
             "the embedding libraries); levenshtein_sim stands in for it.", color=INK_2, fontsize=8.5)
    fig.tight_layout(rect=(0, 0.05, 1, 0.94))
    fig.savefig(path, dpi=150, facecolor="white")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--version", default="A")
    parser.add_argument("--threshold", type=float, default=0.6)
    args = parser.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")

    rows = load(args.version)
    mats = [("judge meaning_preserved", confusion(rows, lambda r: r["judge"])),
            (f"levenshtein_sim >= {args.threshold}",
             confusion(rows, lambda r: r["lev"] >= args.threshold))]
    write_md(rows, mats, args.threshold, ROOT / "results" / "confusion.md")
    draw(mats, ROOT / "results" / "confusion.png")
    for name, m in mats:
        print(f"{name}: " + ", ".join(f"{k}={fmt(v) if isinstance(v, float) or v is None else v}"
                                      for k, v in m.items()))
    print("wrote results/confusion.md and results/confusion.png")


if __name__ == "__main__":
    main()
