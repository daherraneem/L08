# 11 - judge-agent-fix

Note: Correction of step 10: rubric ends "anything invented?", JSON-only reply; body copied to versions\judge.md; saved runs\orig.txt and runs\r3.txt.

Date: 2026-12-15 15:00 UTC, session 4e03421b

## Prompt (word for word)

````text
The paste was cut. Replace the judge's instructions so it matches the task exactly:
- Rubric ends with: "anything invented?"
- A high levenshtein score alone is NOT enough: one lost "not" breaks the meaning.
- Reply ONLY with JSON (no table, no PASS/FAIL): {"score": 1-5, "meaning_preserved": true|false,
  "names_ok", "numbers_ok", "negation_ok", "invented", "cosine_sim", "levenshtein_sim",
  "reason": "one line"}
Keep your rule that the score never overrides the judge's own reading.
Then copy the body to versions\judge.md, and save ORIG and R3 from step 6
as runs\orig.txt and runs\r3.txt (UTF-8).
````
