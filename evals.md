# Evals: translation loop (English → French → Hebrew → English)

## 1. Setup
- **Agents** (`versions/`): translator-fr, translator-he, translator-en on **haiku**; the judge (`versions/judge.md`) on **sonnet** returns JSON with a 1–5 score and checks for names, numbers, negations and invented content. Version A = one-line translator prompts; version B = structured prompts (role, silent checklist, rules). The judge, texts, grid and seed are the same for both.
- **Test set:** `texts/t1–t4` (marketing communications, 88–93 words): t1 academic abstract, t2 news item, t3 idioms, t4 facts (names, numbers, a date, negations).
- **Grid:** 4 texts × {none, char 0.2, char 0.4, word 0.2, word 0.4} = 20 loops per version. `noise.py` (seed **42**) adds noise before translator-fr only. Run with `python run_loop.py --version V` (4 in parallel; each call is `claude -p`).
- **Machine:** Windows Application Control blocks uv's script environments (`Failed to spawn: python … os error 4551`) and native libraries, so every script is standard library and runs with the installed Python (3.15.2). `judge_tools.py` computes Levenshtein itself (no rapidfuzz).

## 2. Results
Mean judge score (1–5) and mean levenshtein_sim per condition. Blocked loops are skipped: A has 18 of 20 loops, B has 19.

| condition | A judge | B judge | A lev | B lev |
|---|---|---|---|---|
| none | 3.75 | 2.25 | 0.55 | 0.36 |
| char 0.2 | 3.00 | 2.25 | 0.71 | 0.50 |
| char 0.4 | 1.33 | 1.25 | 0.50 | 0.50 |
| word 0.2 | 1.00 | 1.00 | 0.51 | 0.47 |
| word 0.4 | 1.00 | 1.00 | 0.29 | 0.50 |

Against 10 human labels the judge agrees on 9 of 10 (accuracy 0.90) and levenshtein_sim ≥ 0.6 on 6 of 10 (0.60). Details: [noise-A.png](results/noise-A.png), [noise-B.png](results/noise-B.png), [confusion.md](results/confusion.md), [ab.md](results/ab.md), [ab-diagnosis.md](results/ab-diagnosis.md).

## 3. When each metric lies
- **levenshtein_sim** counts characters, not meaning: in the step 6 test, R3 ("Dr. Kahn approved…", negation lost, wrong name) scored 0.7595, higher than the faithful R1 at 0.7342; it accepted h04/h09 (0.65/0.67, facts wrong) and rejected h02/h05 (0.48/0.59, faithful but reworded).
- **judge_score** does not check the language of the final: h08 (t4, a Hebrew final) was scored 4 and judged meaning kept.
- **chain_ok** checks only the language of each step, so it passes a final that says only "Here is the translation." (B, t2 / none) and refusals written in the right language (A, word 0.4).
- **cosine_sim** is null everywhere: Windows Application Control blocks the embedding libraries (sentence-transformers: the `regex` DLL; model2vec `minishlab/potion-base-8M`: the `model2vec_rs` DLL).

## 4. 10/90 audit (from `runs/log-A.jsonl` and `runs/log-B.jsonl`)

| | calls | input tokens | output tokens | cost |
|---|---|---|---|---|
| Product: A translators | 54 | 65,732 | 40,231 | $0.033 (8%) |
| Testing: A judge | 18 | 30,804 | 5,140 | $0.175 |
| Testing: B translators + B judge | 76 | 120,307 | 39,594 | $0.205 |
| **Testing total** | 94 | 151,111 | 44,734 | **$0.380 (92%)** |

The judge (sonnet) costs about 5× the three haiku translators together. There were no reruns: the `final_is_english`/`chain_ok` columns were added from the logs without calling `claude`. **Not in the logs, so not counted:** the 3 blocked calls (no cost reported), the sub-agent tests in the Claude Code session (the translator-fr test, the t1 loop, the judge test), and the session's own tokens. Each `claude -p` call also reads about 4.8k tokens of built-in context, which is most of the input.

## 5. Findings
- **Context leakage in step 4:** the same-session back-translation (`prompts/05`) was done by a model that had already seen the original. It matched the original's wording in 3 places where the blind translator-en did not, so only blind finals are valid measurements.
- **B is not better than A** (paired permutation test on 18 pairs, judge_score p = 1.00, levenshtein_sim p = 0.75). When both versions translated, they scored the same. B lost points where a translator answered its rules instead of translating ("Here is the translation.", "No — translation only."): rules that name the forbidden behaviour were echoed back.
- **The API safety filter blocked t1** (category `[bio]`, a false positive on a marketing abstract with noise): 2 loops in A and 1 in B.
- **Word noise always scores 1:** the judge compares the final with the clean original, so the inserted words count as meaning lost.

## 6. Limits
Only 4 texts and 1 repeat per loop (haiku output varies between runs). 10 human labels from one labeler; h05 is a borderline "yes"; the labels were reviewed with an AI assistant and no label was changed. A permutation test on 18 pairs has little power.

## 7. Next steps
- **Version C:** translator prompts that state only what to do (translate the full text into Y, output nothing else) without quoting forbidden phrases.
- **A "this is a translation" check:** output length close to the input's, and no message about translating; it would catch what `chain_ok` misses.
- **Fix the judge:** add "FINAL is in English" to its rubric, so a final like h08 scores 1.
