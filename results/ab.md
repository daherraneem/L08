# A/B test: version B vs version A

**H0:** B is not better than A. **H1:** B is better than A (one-sided).

**Conclusion:** There is no evidence that B is better than A (judge_score p = 1.000, levenshtein_sim p = 0.751).

## Method

- Paired by (text, noise, level); only pairs where both versions have a result.
- Paired permutation test on the differences B - A: 10,000 random sign flips, seed 0, one-sided p = (flips with mean >= observed + 1) / (10,000 + 1).
- Effect size = mean difference / standard deviation of the differences.
- cosine_sim is null on this machine (Windows Application Control blocks the embedding libraries), so levenshtein_sim replaces it.

## Pairs: 18 used, 2 skipped

- skipped t1.txt / char 0.4: no result in A
- skipped t1.txt / word 0.4: no result in A and B

## Results

| metric | mean A | mean B | mean difference (B - A) | p (one-sided) | effect size |
|---|---|---|---|---|---|
| judge_score | 2.111 | 1.556 | -0.556 | 1.0000 | -0.533 |
| levenshtein_sim | 0.527 | 0.465 | -0.062 | 0.7514 | -0.165 |

## Note

According to the experimenter, this test (H0, metrics, number of flips, seed and decision rule) was planned before the A/B diagnosis (results/ab-diagnosis.md) and was not changed after seeing B's results.
