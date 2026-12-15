# 27 - screenshots

Note: Captured 7 screenshots with System.Windows.Forms + System.Drawing (maximized, 3 s, closed without saving) and checked each image. Step 4 used a read-only viewer window instead of Notepad, because the user's Notepad had unsaved changes in human-notes.md; runs\r1.txt does not exist, so step 6 shows only R3. Corrected: step04 retaken with a smaller font so section 5 is visible.

Date: 2026-12-15 16:53 UTC, session 4e03421b

## Prompt (word for word)

````text
Take real screenshots for the README of the 5 lecturer checkpoints (steps 4, 6, 9, 10, 11).
Use PowerShell with System.Windows.Forms + System.Drawing (built into Windows) to capture the screen.
For each item: open it in its own window, maximize it, wait ~3 seconds, capture, then close the window without saving:
  step04-leakage.png      -> notepad runs\t1-loop.md
  step06-paradox.png      -> a new PowerShell window showing:
                             python judge_tools.py runs\orig.txt runs\r1.txt (if r1.txt exists)
                             python judge_tools.py runs\orig.txt runs\r3.txt
  step09-noise-A.png      -> results\noise-A.png
  step09-noise-B.png      -> results\noise-B.png
  step10-confusion.png    -> results\confusion.png
  step10-table.png        -> a new PowerShell window showing results\confusion.md (UTF-8)
  step11-ab-test.png      -> a new PowerShell window showing results\ab.md (UTF-8)
Save them in screenshots\. Then look at every image yourself: it must show the content clearly,
and must not show emails, tokens, ID numbers or private windows. If one is bad, retake it.
Do not change any result file. Commit. Do not push yet.
Save this prompt in prompts/ and commit.
````
