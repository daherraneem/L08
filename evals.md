# Evals

## Notes

- **Cosine similarity is unavailable (2026-12-15).** Windows Application Control on this machine blocks the native DLLs of both embedding options:
  - sentence-transformers: the `regex` DLL fails to load.
  - model2vec (`minishlab/potion-base-8M`): `ImportError: DLL load failed while importing model2vec_rs: An Application Control policy has blocked this file.` With model2vec in the script's dependencies, uv's Python would not start at all.

  `judge_tools.py` therefore reports only `levenshtein_sim`; `cosine_sim` and `cosine_dist` are `null`. Levenshtein measures surface (character) similarity only, not meaning: a reworded but faithful translation scores lower, and a small edit that reverses the meaning (e.g. dropping "not") still scores high. Read the scores with that in mind.

- **`judge_tools.py` is standard library only, run with the installed Python (2026-12-15).** `uv run` script environments fail to start here (`Failed to spawn: python ... os error 4551`), so the tool now implements Levenshtein itself (no rapidfuzz) and is run as `python judge_tools.py FILE_A FILE_B` (Python 3.15.2).

- **Test pairs show why Levenshtein alone is not enough.** ORIG = "Dr. Cohen did not approve the budget for 2025, because the report arrived late."

  | Pair | Meaning | levenshtein_sim | cosine_sim |
  |---|---|---|---|
  | ORIG vs ORIG | identical | 1.0000 | null |
  | ORIG vs R1 ("…did not approve the 2025 budget because the report came late.") | preserved | 0.7342 | null |
  | ORIG vs R3 ("Dr. Kahn approved the budget for 2025, although the report arrived late.") | reversed, wrong name | 0.7595 | null |

  The faithful paraphrase (R1) scores *lower* than the meaning-reversing version (R3). Do not rank translations by levenshtein_sim alone; meaning errors (negation, names, connectives) need a human or LLM check.
