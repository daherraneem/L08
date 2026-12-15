# 02 - translator-agents

Note: Created .claude\agents\translator-fr/he/en.md (Read, haiku) and body-only copies in versions\A\. Nothing corrected.

Date: 2026-12-15 14:42 UTC, before restart (session 9b5e2d83)

## Prompt (word for word)

````text
Create three Claude Code sub-agents in .claude\agents\
translator-fr.md : English -> French
translator-he.md : French -> Hebrew
translator-en.md : Hebrew -> English
Each file: YAML front matter with name, description,
"tools: Read" and "model: haiku".
Body = ONE line only (version A):
"Translate the text you receive from X to Y.
 Output only the translation."
Also copy the three bodies into versions\A\ (same file
names, body only) so a script can reuse them.
Show me the three files.
````
