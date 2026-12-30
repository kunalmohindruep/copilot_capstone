# Automated Documentation Sync: Copilot kit

## Setup
1. Update VS Code and sign in to GitHub Copilot. Install Git, Python 3 and GitHub CLI (`gh auth login`).
2. Copy everything (including `.github`) into a GitHub repo and commit.
3. `pip install pytest pip-audit`
4. Add your user story as `reference_docs/user-story.docx`.
5. Open the repo root in VS Code and trust the workspace.

## Run
**Orchestrated:** choose the `orchestrator` agent and type `Start the pipeline`. To resume later, type `Continue`.

**Manual:** choose an agent and type its command.

| Agent | Command |
|---|---|
| analyst | /requirements |
| architect | /architecture |
| design-reviewer | /design-review |
| planner | /impl-plan |
| developer | /implement T-1 |
| code-reviewer | /code-review |
| release | /verify, then /create-pr |

## Where to change things
| To change | Edit |
|---|---|
| Story, paths, commands | `project_settings.json` |
| Quality rules | `reference_docs/standards/` |
| A stage's steps or output layout | `.github/skills/<stage>/` |
| Who can do what | `.github/agents/` |

If you move `src/` or `tests/`, also update `applyTo` in `.github/instructions/`.

## Limits
- Subagents and hooks depend on your VS Code version and organisation settings. Check both work before a demo.
- "Wait for approval" is an instruction to the model, not an enforced gate. Watch each stage.
- `agent_tool_use_safety_script.py` catches only a few obvious patterns.
