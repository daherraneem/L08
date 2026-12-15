"""Similarity measures for judging translations against an original.

Standard library only. Usage: python judge_tools.py FILE_A FILE_B
Prints JSON: {"levenshtein_sim": ..., "cosine_sim": null, "cosine_dist": null}

cosine_sim is DISABLED on this machine: Windows Application Control blocks
both sentence-transformers (regex DLL) and model2vec (model2vec_rs DLL:
"DLL load failed ... An Application Control policy has blocked this file"),
and uv's script environments fail to start. cosine_sim and cosine_dist
always return None (JSON null). See evals.md.
"""
import argparse
import json
import sys

COSINE_UNAVAILABLE = (
    "cosine disabled: model2vec (minishlab/potion-base-8M) is blocked by "
    "Windows Application Control"
)


def levenshtein_distance(a, b):
    """Minimum number of single-character insertions, deletions and
    substitutions that turn a into b (classic dynamic programming, two rows)."""
    if len(a) < len(b):
        a, b = b, a  # keep the row as short as possible
    previous = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        current = [i]
        for j, cb in enumerate(b, start=1):
            current.append(min(
                previous[j] + 1,               # delete ca
                current[j - 1] + 1,            # insert cb
                previous[j - 1] + (ca != cb),  # substitute (free if equal)
            ))
        previous = current
    return previous[-1]


def levenshtein_sim(a, b):
    """1 - edit distance / length of the longer string (1.0 = identical)."""
    longest = max(len(a), len(b))
    if longest == 0:
        return 1.0
    return 1.0 - levenshtein_distance(a, b) / longest


def cosine_sim(a, b):
    """Cosine similarity of normalised embeddings. Unavailable here: None."""
    return None


def cosine_dist(a, b):
    """1 - cosine_sim. Unavailable here: None."""
    sim = cosine_sim(a, b)
    return None if sim is None else 1.0 - sim


def compare(a, b):
    """All measures for one pair, as a dict (rounded to 4 decimals)."""
    sim = cosine_sim(a, b)
    return {
        "levenshtein_sim": round(levenshtein_sim(a, b), 4),
        "cosine_sim": None if sim is None else round(sim, 4),
        "cosine_dist": None if sim is None else round(1.0 - sim, 4),
    }


def _read(path):
    with open(path, encoding="utf-8") as f:
        return f.read().strip()


def main(argv=None):
    parser = argparse.ArgumentParser(description="Compare two UTF-8 text files.")
    parser.add_argument("file_a")
    parser.add_argument("file_b")
    args = parser.parse_args(argv)

    result = compare(_read(args.file_a), _read(args.file_b))
    sys.stderr.reconfigure(encoding="utf-8")
    print(f"note: {COSINE_UNAVAILABLE}", file=sys.stderr)
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
