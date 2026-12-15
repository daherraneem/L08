# L08 – Back-translation loop with noise and evals

**Course:** AI Agents and Vibe Coding — University of Haifa, Dr. Yoram Segal
**Team code:** rr-mkcom
**Student:** Raneem Daher (working alone)

## What the project does

Four short English texts from marketing communications go around a translation loop:
**English → French → Hebrew → English**. Each step is a separate AI agent (Claude haiku) that sees only the previous step's output. The final English is then compared with the original:

- **Noise:** before the loop starts, `noise.py` corrupts the input with character noise (typos) or word noise (random unrelated words) at 0%, 20% or 40% (seed 42).
- **Metrics:** `judge_tools.py` computes `levenshtein_sim`; a **judge** agent (Claude sonnet) scores meaning from 1 to 5 and checks names, numbers, negations and invented content.
- **Evals:** human labels, confusion matrices, a comparison of two prompt versions (A and B) with a permutation test, and a written diagnosis.

## Folder structure

```
.claude/agents/   translator-fr, translator-he, translator-en and judge sub-agents
versions/         prompts used by run_loop.py: A/ and B/ (translators), judge.md
texts/            t1–t4: abstract, news item, idioms, facts (names, numbers, a date, negations)
runs/             t1-loop.md (first manual loop), orig/r1/r3.txt (step 6), log-A/B.jsonl (every intermediate text)
results/          A.csv, B.csv, charts, human labels, confusion.md, ab.md, ab-diagnosis.md
screenshots/      the lecturer checkpoints shown below
prompts/          every prompt given to Claude Code, word for word, numbered 01–28
noise.py          character / word noise (reproducible with a seed)
judge_tools.py    levenshtein_sim (cosine_sim is null on this machine)
run_loop.py       runs the grid: 4 texts × 5 noise conditions, 4 loops in parallel
loop_steps.py     claude calls, noise, metrics, language checks, logging
backfill_language.py   adds final_is_english / chain_ok columns from a log
plot.py · confusion.py · ab_test.py   charts, confusion matrices, A/B test
evals.md          one-page summary of the evaluation
```

## How to run

Everything uses **only the Python standard library** (plus matplotlib for the charts) and runs with the **installed Python**, not `uv`:

```
python run_loop.py --version A          # 20 loops; needs the claude CLI on PATH
python backfill_language.py --version A # recompute language columns from runs/log-A.jsonl
python plot.py --version A              # results/noise-A.png
python confusion.py                     # results/confusion.md + confusion.png (needs human labels)
python ab_test.py                       # results/ab.md
python judge_tools.py runs/orig.txt runs/r3.txt
python noise.py texts/t4.txt --type char --level 0.2 --seed 42
```

**Why not uv or embeddings:** on the machine used for this project, Windows Application Control blocks uv's script environments (`Failed to spawn: python … os error 4551`) and the native libraries behind sentence embeddings (sentence-transformers' `regex` DLL and model2vec's `model2vec_rs` DLL). So Levenshtein is implemented by hand and `cosine_sim` is always `null`.

## Lecturer checkpoints

### Step 4 – Context leakage

![Step 4: the t1 loop with the blind and the same-session back-translation](screenshots/step04-leakage.png)

We ran the loop on t1 with sub-agents, where each translator saw only the previous output, and then had the main session translate the same Hebrew back itself. The blind final turned "this study" into "this passage", an error introduced by the Hebrew step. The same-session version matched the original's wording in 3 places where the blind one did not, because that session had already seen the original. Only blind finals are valid measurements.

### Step 6 – The Levenshtein paradox

![Step 6: judge_tools.py on R1 and R3](screenshots/step06-paradox.png)

We compared one sentence with a faithful paraphrase (R1) and with a version that drops the negation and changes the name (R3). Levenshtein scored the reversed meaning higher (0.7595) than the faithful paraphrase (0.7342). Character similarity cannot be used to judge meaning on its own.

### Step 9 – Score vs noise

![Step 9: version A, score vs noise](screenshots/step09-noise-A.png)
![Step 9: version B, score vs noise](screenshots/step09-noise-B.png)

We plotted the mean judge score (÷5) and levenshtein_sim against noise level for both prompt versions. Word noise hurts most: the judge drops to 0.2 already at 20%. Levenshtein does not follow meaning; it even rises at 20% character noise.

### Step 10 – Agreement with human labels

![Step 10: confusion matrices](screenshots/step10-confusion.png)
![Step 10: confusion table](screenshots/step10-table.png)

10 loops were labelled by hand ("was the meaning kept?") and compared with the judge and with `levenshtein_sim ≥ 0.6`. The judge agreed on 9 of 10 (its only miss, h08, was a final that came back in Hebrew); Levenshtein agreed on 6 of 10, with errors in both directions.

### Step 11 – A/B test

![Step 11: A/B permutation test](screenshots/step11-ab-test.png)

Version B gave the translators structured rules (role, a silent checklist, "never refuse, no comments"). A paired permutation test on 18 loops (10,000 sign flips, seed 0) found no evidence that B is better than A (judge_score p = 1.00). The diagnosis showed why: in some loops B's translators answered their own rules ("Here is the translation.") instead of translating.

## Key results and insights

- **The judge is the useful metric** (0.90 agreement with humans), but it does not check that the final is in English.
- **Levenshtein is misleading for meaning** (0.60 agreement; the step 6 paradox).
- **Longer prompt rules can backfire:** naming the forbidden behaviour got it echoed back (B not better than A).
- **Testing costs more than the product:** the judge and the B run were 92% of the API cost.
- **Limits:** 4 texts, 1 run per loop, 10 human labels from one labeler.

Details: [evals.md](evals.md) · [results/confusion.md](results/confusion.md) · [results/ab.md](results/ab.md) · [results/ab-diagnosis.md](results/ab-diagnosis.md)

## How this was built

The project was built with **Claude Code**. The translators and the judge are Claude Code **sub-agents** (`.claude/agents/`); the grid runs call the `claude` CLI directly with the prompts in `versions/`. Every prompt given to Claude Code is saved word for word in [prompts/](prompts/), each with a one-line note on what was done and what was corrected.
