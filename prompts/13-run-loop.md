# 13 - run-loop

Note: Wrote run_loop.py + loop_steps.py and ran version A: 18/20 loops, $0.21, 107 s. 2 loops blocked by an API safety filter ([bio] false positive); wrong-language chains and refusals found.

Date: 2026-12-15 15:04 UTC, session 4e03421b

## Prompt (word for word)

````text
Write run_loop.py (max 150 lines; split into modules
if needed). For --version A or B:
- prompts: versions\<V>\translator-fr|he|en.md and
  versions\judge.md
- grid: every texts\t*.txt x conditions
  [none 0, char 0.2, char 0.4, word 0.2, word 0.4],
  seed 42 (noise.py, applied before translator-fr only)
- each step = one call: claude -p --model haiku
  --system-prompt <prompt> --output-format json
  (text on stdin). Judge: --model sonnet, input =
  original + final + judge_tools.py metrics.
- Call claude via shutil.which("claude").
- 4 loops in parallel. Log EVERY intermediate text to
  runs\log-<V>.jsonl (system log).
- results\<V>.csv: text, noise, level, cosine_sim,
  levenshtein_sim, judge_score, meaning_preserved,
  input_tokens, output_tokens, cost_usd, seconds
Windows blocks uv's libraries on this machine: use only the standard library,
call judge_tools.py and noise.py with the installed python, and run with python.
cosine_sim stays null. Read and write all files as UTF-8.
Run it: python run_loop.py --version A
````
