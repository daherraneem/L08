# 10 - judge-agent

Note: Created .claude\agents\judge.md. The paste was cut at "anything": I guessed "anything added or omitted?" and added a table/PASS-FAIL format (replaced in step 11).

Date: 2026-12-15 14:59 UTC, session 4e03421b

## Prompt (word for word)

````text
Create the sub-agent .claude\agents\judge.md
(tools: Bash, Read; model: sonnet). Its instructions:
You are an independent QA judge. You never translate and
never see the middle steps. You get ORIGINAL and FINAL.
1. Run: python judge_tools.py ORIGINAL_FILE FINAL_FILE
   (cosine_sim is null on this machine - Windows blocks the
   embedding libraries - so YOUR reading is the meaning check.)
2. Rubric: meaning kept? names kept? numbers and dates
   kept? negations kept? anything
````
