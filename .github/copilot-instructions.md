# Automated Documentation Sync

Settings (story ID, paths, commands) are in `project.json`.
`<artifacts>` means `<artifacts_dir>/<story_id>` from that file.

Stage order: requirements, architecture, design review, plan, implementation, code review, verification, pull request.

## Always
- Read a stage's inputs first. If one is missing, stop and say which.
- Never invent requirements. Ask. Write `Not Found` for information the sources do not contain.
- Get human approval before the next stage starts.
- If you are a subagent and need an answer or approval, return the question and stop.
- Trace work by ID: FR-n, NFR-n, T-n.
- Quality rules live in `docs/standards/`. Link to them; do not restate them.
