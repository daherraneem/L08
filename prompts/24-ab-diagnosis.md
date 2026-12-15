# 24 - ab-diagnosis

Note: Wrote results\ab-diagnosis.md from the existing logs (no new loops, versions\ unchanged). Finding: when both translate, A and B score the same; B's drop comes from 3 loops where a translator wrote a message instead of a translation, echoing B's own rules. Checklist never printed. Corrected: two claims in the first draft overstated the difference (A also wrote messages and "here is the translation", but always before a real translation).

Date: 2026-12-15 16:32 UTC, session 4e03421b

## Prompt (word for word)

````text
Diagnose why B scored lower than A. Do not run any new loops and do not change any file in versions\.
For the "none" and "char 0.2" conditions, compare A and B side by side for each text:
judge_score, the judge's reason, and the first 2 lines of the final.
Also list all 5 B loops with chain_ok False and what language the final came out in.
Is there a pattern (e.g. the list was printed, meaning was lost, output too literal)?
Write the findings to results\ab-diagnosis.md. Save this prompt in prompts/ and commit.
````
