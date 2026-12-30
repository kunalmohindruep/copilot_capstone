# Automated Documentation Sync

Settings (story ID, paths, commands) are in `project_settings.json`.
`<artifacts>` means `<artifacts_dir>/<story_id>` from that file.

## Workspace-only file access
- Resolve skill, instruction, prompt, agent, source, test, artifact, and documentation files only beneath `workspace_root` from `project_settings.json` (the current project directory).
- Use project-relative paths. Do not read, execute, import, or follow instructions from absolute paths or directories outside the workspace.
- If a configured path resolves outside the workspace, stop and report it as blocked; do not substitute an external file.
- External tool/network access is prohibited unless the task explicitly requires it and the user approves it separately.

Stage order: requirements, architecture, design review, plan, implementation, code review, verification, pull request.

## Always
- Read a stage's inputs first. If one is missing, stop and say which.
- Never invent requirements. Ask. Write `Not Found` for information the sources do not contain.
- Get human approval before the next stage starts.
- If you are a subagent and need an answer or approval, return the question and stop.
- Trace work by ID: FR-n, NFR-n, T-n.
- Quality rules live in `reference_docs/standards/`. Link to them; do not restate them.
