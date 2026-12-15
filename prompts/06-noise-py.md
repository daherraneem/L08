# 06 - noise-py

Note: Wrote noise.py (140 lines, stdlib) and printed the 4 demos on t4. First uv run was blocked by Windows Application Control; the retry worked.

Date: 2026-12-15 14:48 UTC, session 4e03421b

## Prompt (word for word)

````text
Write noise.py (max 150 lines, standard library only):
- char_noise(text, level, seed): for a fraction `level`
  of the letters: replace with a keyboard neighbour,
  delete, or swap with the next letter (random choice).
- word_noise(text, level, seed): replace a fraction
  `level` of the words with random unrelated English
  words (e.g. banana, spaceship, violin...).
- Same seed -> same output. Keep punctuation.
- CLI: uv run noise.py FILE --type char|word
        --level 0.2 --seed 42
Read and write all files as UTF-8.
Demo on texts\t4.txt: print char 20%, char 40%,
word 20%, word 40%.
````
