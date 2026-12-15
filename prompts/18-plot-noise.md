# 18 - plot-noise

Note: Wrote plot.py (installed python + matplotlib) and drew results\noise-A.png: two panels, levenshtein_sim and judge_score/5 by noise level, cosine left out with a note. Word noise hurts more; the metrics disagree. Nothing corrected.

Date: 2026-12-15 15:21 UTC, session 4e03421b

## Prompt (word for word)

````text
Write plot.py and draw results\noise-A.png from
results\A.csv: two panels (char noise, word noise),
x = noise level 0-40%, y = score 0-1, lines for
levenshtein_sim and judge_score/5 (mean over texts).
cosine_sim is null on this machine: leave it out and say so in a note under the chart.
Skip the 2 blocked loops. Title, axis labels, legend.
Run it with the installed python (matplotlib works there, not with uv).
Then tell me in 2 sentences: which noise hurts more, and do the metrics agree?
At which noise level does the judge start saying "no" while levenshtein is still high?
Save this prompt in prompts/ and commit.
````
