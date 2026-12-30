---
name: requirements
description: Turn the user story into requirements.md
---
Input: the user story.

- **Jira key given:** unless told to reuse `<artifacts>/user_story.md`, read the issue with the Atlassian MCP read tools and save its key, URL, type, status, fetch time, summary, description and comments, verbatim, as `<artifacts>/user_story.md`. Work from that file. If the issue cannot be read (no tools, sign-in, permission, wrong site or not found), stop and report the exact error; do not fall back to the `user_story` file.
- **No Jira key:** `user_story` in project_settings.json. Read a `.docx` with `python scripts/docx_to_md.py <path>`; read any other file directly.

1. Ask up to five questions at a time about scope, inputs, outputs, errors, security and acceptance.
2. Write `<artifacts>/requirements.md` using [template](template.md), replacing any existing file.
3. After approval, commit it, with `<artifacts>/user_story.md` if there is one.
