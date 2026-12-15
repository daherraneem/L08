# 20 - confusion

Note: Wrote confusion.py; all 10 labels were valid yes/no. Judge: accuracy 0.90 (1 FP: h08, Hebrew final); levenshtein >= 0.6: accuracy 0.60. Corrected: FP and FN cells were swapped in the first confusion.png. human-notes.md waits for the notes.

Date: 2026-12-15 16:14 UTC, session 4e03421b

## Prompt (word for word)

````text
Save my labeling notes as results\human-notes.md (I will paste them in the next message, keep them as-is in a table).

Then write confusion.py: join human.csv with A.csv by id, using results\human-key.csv
to map each id (h01..h10) to its text, noise and level.
First check that every human_kept is exactly "yes" or "no"; if not, stop and tell me which row.
Positive = meaning kept. Two confusion matrices vs the human label:
(1) judge meaning_preserved, (2) levenshtein_sim >= 0.6
(cosine is null on this machine, so levenshtein replaces it).
For each: TP, FP, FN, TN, accuracy, precision, recall.
Save results\confusion.md + confusion.png. Run with the installed python.
Which judge agrees more with the humans?
Save this prompt in prompts/ and commit.
````
