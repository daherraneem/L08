# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""Add controlled, reproducible noise to text.

Usage: uv run noise.py FILE --type char|word --level 0.2 --seed 42 [--out OUT]
"""
import argparse
import random
import re
import sys

# QWERTY neighbours of each lowercase letter.
KEYBOARD = {
    "q": "wa", "w": "qeas", "e": "wrsd", "r": "etdf", "t": "ryfg",
    "y": "tugh", "u": "yihj", "i": "uojk", "o": "ipkl", "p": "ol",
    "a": "qwsz", "s": "weadzx", "d": "erfsxc", "f": "rtdgcv", "g": "tyfhvb",
    "h": "yugjbn", "j": "uihknm", "k": "iojlm", "l": "opk",
    "z": "asx", "x": "zsdc", "c": "xdfv", "v": "cfgb", "b": "vghn",
    "n": "bhjm", "m": "njk",
}

RANDOM_WORDS = [
    "banana", "spaceship", "violin", "giraffe", "teapot", "volcano",
    "umbrella", "penguin", "trumpet", "cactus", "lighthouse", "pancake",
    "dinosaur", "kettle", "glacier", "harmonica", "octopus", "pillow",
    "tornado", "marble", "broccoli", "saxophone", "igloo", "zebra",
    "waffle", "comet", "lantern", "pineapple", "submarine", "accordion",
    "squirrel", "meteor", "noodle", "trampoline", "walrus", "jellyfish",
]

# A word: letters, optionally joined by apostrophes (don't, O'Neil).
WORD_RE = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*")


def _check_level(level):
    if not 0.0 <= level <= 1.0:
        raise ValueError(f"level must be between 0 and 1, got {level}")


def _neighbour(ch, rng):
    """Return a keyboard neighbour of ch, keeping its case."""
    options = KEYBOARD.get(ch.lower())
    new = rng.choice(options) if options else rng.choice("abcdefghijklmnopqrstuvwxyz")
    return new.upper() if ch.isupper() else new


def char_noise(text, level, seed):
    """Corrupt a fraction `level` of the letters in text.

    Each chosen letter is, at random, replaced by a keyboard neighbour,
    deleted, or swapped with the next letter. Non-letters are kept.
    """
    _check_level(level)
    rng = random.Random(seed)
    letters = [i for i, ch in enumerate(text) if ch.isalpha()]
    count = round(level * len(letters))
    chosen = sorted(rng.sample(letters, count))
    ops = {i: rng.choice(("replace", "delete", "swap")) for i in chosen}

    out = []
    i = 0
    while i < len(text):
        ch = text[i]
        op = ops.get(i)
        if op is None:
            out.append(ch)
        elif op == "delete":
            pass
        elif (op == "swap" and i + 1 < len(text) and text[i + 1].isalpha()
              and text[i + 1].lower() != ch.lower() and (i + 1) not in ops):
            out.append(text[i + 1])
            out.append(ch)
            i += 2
            continue
        else:  # replace, or a swap that is impossible here
            out.append(_neighbour(ch, rng))
        i += 1
    return "".join(out)


def _match_case(new, old):
    if old.isupper() and len(old) > 1:
        return new.upper()
    if old[0].isupper():
        return new.capitalize()
    return new


def word_noise(text, level, seed):
    """Replace a fraction `level` of the words with random unrelated words.

    Punctuation, numbers and spacing are kept; capitalisation is copied.
    """
    _check_level(level)
    rng = random.Random(seed)
    matches = list(WORD_RE.finditer(text))
    count = round(level * len(matches))
    chosen = set(rng.sample(range(len(matches)), count))

    out = []
    pos = 0
    for n, m in enumerate(matches):
        out.append(text[pos:m.start()])
        word = m.group()
        if n in chosen:
            new = rng.choice(RANDOM_WORDS)
            while new == word.lower():
                new = rng.choice(RANDOM_WORDS)
            word = _match_case(new, word)
        out.append(word)
        pos = m.end()
    out.append(text[pos:])
    return "".join(out)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Add reproducible noise to a text file.")
    parser.add_argument("file", help="UTF-8 text file to read")
    parser.add_argument("--type", choices=("char", "word"), required=True)
    parser.add_argument("--level", type=float, default=0.2, help="fraction 0-1 (default 0.2)")
    parser.add_argument("--seed", type=int, default=42, help="random seed (default 42)")
    parser.add_argument("--out", help="write the result to this UTF-8 file instead of stdout")
    args = parser.parse_args(argv)

    with open(args.file, encoding="utf-8") as f:
        text = f.read()
    noisy = (char_noise if args.type == "char" else word_noise)(text, args.level, args.seed)

    if args.out:
        with open(args.out, "w", encoding="utf-8", newline="") as f:
            f.write(noisy)
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stdout.write(noisy if noisy.endswith("\n") else noisy + "\n")


if __name__ == "__main__":
    main()
