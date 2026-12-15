# 23 - version-b

Note: Checked run_loop.py reads versions\<V>\ (it does), wrote versions\B\ (ROLE/TASK/RULES/FORMAT), ran B: 19/20 loops, $0.21, 103 s; A.csv unchanged (same SHA-256). B is worse overall (1.58 vs 2.11): no refusals, but translator-en once output only "Here is the translation." (echoing the prompt) and translator-he still answered in Arabic/Persian. chain_ok False: 5. Nothing corrected.

Date: 2026-12-15 16:28 UTC, session 4e03421b

## Prompt (word for word)

````text
Create versions\B\translator-fr.md, translator-he.md, translator-en.md (same directions as A).
Change ONLY the translator instructions. Do not change the judge, the texts, the grid or the seed.
Each one:
ROLE: professional translator X -> Y.
TASK: first, silently list every name, number, date and negation in the text; translate;
check that each listed item survived.
RULES: Never print the list. Write ONLY in the target language (Y). No notes, no comments,
no introduction like "here is the translation". The input may contain typos or random words:
never refuse, never explain, just translate it as well as you can.
FORMAT: output only the final translation, nothing else.

First check that run_loop.py reads the prompts from versions\<V>\; if not, tell me before changing anything.
Then run: run_loop.py --version B, the same way version A was run. Make sure results\A.csv is not changed.
Show me: average judge_score per noise condition for A and B side by side, and how many B loops have chain_ok False.
Save this prompt in prompts/ and commit.
````
