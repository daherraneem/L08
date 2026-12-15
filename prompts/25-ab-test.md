# 25 - ab-test

Note: Wrote ab_test.py (stdlib paired permutation test, 10,000 sign flips, seed 0, one-sided) and results\ab.md: 18 pairs used, 2 skipped; judge_score p = 1.000, levenshtein_sim p = 0.751 -> no evidence that B is better than A. The 'planned before the diagnosis' note is attributed to the experimenter (it cannot be checked from the session). Nothing corrected.

Date: 2026-12-15 16:36 UTC, session 4e03421b

## Prompt (word for word)

````text
Write ab_test.py (standard library only, run with the installed python): pair A.csv and B.csv by (text, noise, level).
Use only pairs where both A and B have a result; report how many pairs were used and which were skipped.
H0: B is not better than A. Paired permutation test on judge_score and on levenshtein_sim
(cosine is null on this machine, so levenshtein replaces it): 10,000 random sign flips, seed 0, one-sided p.
Report mean A, mean B, mean difference, p, effect size (mean diff / sd diff).
Write results\ab.md with H0 and ONE conclusion sentence: "B is better than A" only if p < 0.05,
otherwise "no evidence that B is better than A" (never "B is worse").
Note in ab.md that this test was planned before the diagnosis and was not changed after seeing B's results.
Save this prompt in prompts/ and commit.
````
