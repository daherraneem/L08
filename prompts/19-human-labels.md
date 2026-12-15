# 19 - human-labels

Note: Sampled 10 completed rows with random.Random(1): 4 at 40% noise, 4 at 20%, 2 without noise, in shuffled order. Wrote results\human.csv (UTF-8 with BOM, human_kept empty) and results\human-key.csv (id -> text, noise, level). Nothing corrected.

Date: 2026-12-15 15:25 UTC, session 4e03421b

## Prompt (word for word)

````text
Pick 10 rows of results\A.csv (seed 1, mix of noise levels, at least 4 from 40% noise,
skip the 2 blocked loops). Write results\human.csv with columns:
id, original, final, human_kept   (human_kept empty).
Do NOT include any score or judge column. Save it as UTF-8 with BOM so Excel shows it correctly.
Do NOT fill human_kept yourself - I label it.
Save this prompt in prompts/ and commit.
````
