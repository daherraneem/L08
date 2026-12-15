# 08 - judge-tools-model2vec

Note: model2vec was blocked too (model2vec_rs DLL) and uv's script env would not start; cosine set to null, evals.md created. No table produced.

Date: 2026-12-15 14:54 UTC, session 4e03421b

## Prompt (word for word)

````text
Windows Application Control blocks sentence-transformers (the regex DLL fails to load).
In judge_tools.py use model2vec with minishlab/potion-base-8M instead for cosine_sim
(it is enough: we only compare English with English).
If model2vec is blocked too, keep only levenshtein_sim, set cosine to null, tell me,
and note it for evals.md - do not try other workarounds.

Write judge_tools.py (max 150 lines). Put its
dependencies in an inline "# /// script" block (model2vec, rapidfuzz) so "uv run" works.
- levenshtein_sim(a, b): 1 - distance / max(len)
- cosine_sim(a, b): normalized embeddings, dot product. cosine_dist = 1 - cosine_sim.
- CLI: uv run judge_tools.py FILE_A FILE_B
  -> prints JSON {levenshtein_sim, cosine_sim, cosine_dist}
Read and write all files as UTF-8.
Test it on these pairs and print a table:
ORIG = "Dr. Cohen did not approve the budget for 2025,
because the report arrived late."
R1 = "Dr. Cohen did not approve the 2025 budget because
the report came late."
R3 = "Dr. Kahn approved the budget for 2025, although
the report arrived late."
````
