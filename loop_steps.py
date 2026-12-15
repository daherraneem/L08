"""Building blocks for run_loop.py: claude calls, noise, metrics, logging.

Standard library only. Helper scripts (noise.py, judge_tools.py) are run with
the installed Python (sys.executable), not uv. All files are UTF-8.
"""
import json
import re
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CLAUDE = shutil.which("claude")
PYTHON = sys.executable


class StepError(RuntimeError):
    """One step of a loop failed."""


def read_text(path):
    return Path(path).read_text(encoding="utf-8")


class Logger:
    """Thread-safe JSONL system log: one line per step."""

    def __init__(self, path, run_id):
        self.path = Path(path)
        self.run_id = run_id
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()

    def write(self, **entry):
        entry = {"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "run_id": self.run_id, **entry}
        line = json.dumps(entry, ensure_ascii=False)
        with self._lock, open(self.path, "a", encoding="utf-8", newline="\n") as f:
            f.write(line + "\n")


def call_claude(model, system_prompt, text):
    """One `claude -p` call with the text on stdin. No tools, no saved session."""
    if CLAUDE is None:
        raise StepError("claude was not found on PATH")
    cmd = [CLAUDE, "-p", "--model", model, "--system-prompt", system_prompt,
           "--output-format", "json", "--tools", "", "--no-session-persistence"]
    start = time.monotonic()
    proc = subprocess.run(cmd, input=text.encode("utf-8"), capture_output=True, timeout=600)
    seconds = time.monotonic() - start
    out = proc.stdout.decode("utf-8", errors="replace")
    try:
        data = json.loads(out)
    except json.JSONDecodeError:
        err = proc.stderr.decode("utf-8", errors="replace").strip() or out.strip()
        raise StepError(f"claude exit {proc.returncode}: {err[:500]}") from None
    if proc.returncode != 0 or data.get("is_error"):
        raise StepError(f"claude error: {data.get('result') or data.get('subtype')}")
    usage = data.get("usage", {})
    return {
        "text": (data.get("result") or "").strip(),
        # all input the model read: fresh + cache writes + cache reads
        "input_tokens": usage.get("input_tokens", 0)
        + usage.get("cache_creation_input_tokens", 0)
        + usage.get("cache_read_input_tokens", 0),
        "output_tokens": usage.get("output_tokens", 0),
        "cost_usd": data.get("total_cost_usd", 0.0),
        "seconds": round(seconds, 2),
    }


def run_python(*args):
    """Run a helper script with the installed Python; return its stdout."""
    proc = subprocess.run([PYTHON, *map(str, args)], capture_output=True, cwd=ROOT, timeout=120)
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", errors="replace").strip()
        raise StepError(f"{Path(str(args[0])).name} failed: {err[:500]}")
    return proc.stdout.decode("utf-8").strip()


def add_noise(path, kind, level, seed):
    """The text of `path`, with noise.py applied unless kind is 'none'."""
    if kind == "none":
        return read_text(path).strip()
    return run_python(ROOT / "noise.py", path, "--type", kind, "--level", level, "--seed", seed)


def metrics(original, final, workdir, tag):
    """judge_tools.py metrics for two texts (written to temp files first)."""
    workdir.mkdir(parents=True, exist_ok=True)
    a, b = workdir / f"{tag}-original.txt", workdir / f"{tag}-final.txt"
    a.write_text(original, encoding="utf-8")
    b.write_text(final, encoding="utf-8")
    return json.loads(run_python(ROOT / "judge_tools.py", a, b))


EN_WORDS = set("the an and of to in is was were are be been for that with as by at it "
               "this from has have had not but we our they their its which".split())
FR_WORDS = set("le la les des et est une un pour avec que qui dans du sur pas ne je vous "
               "ce cette nous au aux on".split())


def _latin_language(text, own, other):
    """Mostly Latin letters, and more `own` than `other` function words."""
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return False
    latin = sum(c.isascii() or "\u00c0" <= c <= "\u00ff" for c in letters) / len(letters)
    words = re.findall(r"[a-z\u00e0-\u00ff]+", text.lower())
    hits = sum(w in own for w in words)
    return latin >= 0.9 and hits / max(len(words), 1) >= 0.1 and hits > sum(w in other for w in words)


def is_english(text):
    return _latin_language(text, EN_WORDS, FR_WORDS)


def is_french(text):
    return _latin_language(text, FR_WORDS, EN_WORDS)


def is_hebrew(text):
    """At least 60% of the letters are Hebrew (leaves room for Latin brand names)."""
    letters = [c for c in text if c.isalpha()]
    return bool(letters) and sum("\u0590" <= c <= "\u05ff" for c in letters) / len(letters) >= 0.6


# Expected output language of each translator step.
LANGUAGE_CHECKS = {"translator-fr": is_french, "translator-he": is_hebrew, "translator-en": is_english}


def chain_ok(outputs):
    """True if every translator step answered in its target language."""
    return all(LANGUAGE_CHECKS[step](outputs.get(step, "")) for step in LANGUAGE_CHECKS)


def parse_judge(text):
    """The judge's JSON reply (tolerates code fences around it)."""
    match = re.search(r"\{.*\}", text, re.S)
    if not match:
        raise StepError(f"judge reply is not JSON: {text[:200]}")
    return json.loads(match.group())
