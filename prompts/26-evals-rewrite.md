# 26 - evals-rewrite

Note: Drew results\noise-B.png with plot.py and rewrote evals.md (7 sections, kept the earlier notes on blocked libraries, uv and R1/R3). Audit from the logs: product (A translators) $0.033 = 8%, testing $0.380 = 92%; session sub-agent calls and blocked calls are not in the logs. Nothing corrected.

Date: 2026-12-15 16:42 UTC, session 4e03421b

## Prompt (word for word)

````text
First run plot.py for version B too (results\noise-B.png), same style as noise-A.png.

Then rewrite evals.md (Markdown, under one page). Keep the useful notes already in it. Use only our files:
1. Setup: agents, models (haiku translators, sonnet judge), test set t1-t4, noise grid, seed 42.
2. Results: short tables from A.csv/B.csv, links to noise-A.png, noise-B.png, confusion.md, ab.md, ab-diagnosis.md.
3. One sentence per metric: when does it lie?
   - levenshtein_sim: step 6 paradox (reversed meaning scored higher), h04/h09 FP, h02/h05 FN.
   - judge_score: h08 (Hebrew final scored as meaning kept), judge does not check the language.
   - chain_ok: checks only the language, missed "Here is the translation." alone and refusals.
   - cosine_sim: blocked on this machine by Windows Application Control, so it is null.
4. 10/90 audit: tokens and cost of the product calls (translators) vs the testing calls
   (judge, reruns, B version), from the logs. If the log cannot separate them, say so.
5. Findings: context leakage in step 4; B not better than A (p = 1.00) because rules that name
   forbidden behaviour were echoed back; safety filter blocked t1 twice.
6. Limits: only 4 texts, 10 human labels (one labeler, h05 borderline, reviewed with an AI assistant, no label changed), 1 repeat.
7. Next steps: version C that states only what to do; a "this is a translation" check; fix the judge to check English.
Save this prompt in prompts/ and commit.
````
