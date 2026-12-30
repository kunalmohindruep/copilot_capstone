---
name: implement
description: Implement one task from the plan
---
Input: impl-plan.md and a task ID (default: next unblocked task).
1. Work on a feature branch, never the default branch.
2. State the files you will change and wait for approval.
3. Write code and tests following [coding](../../../reference_docs/standards/coding.md) and [testing](../../../reference_docs/standards/testing.md).
4. After each task, run the smallest relevant test selection using `test_command` from `project_settings.json` (narrow it to affected tests when possible). Mark the task done and commit only after those tests pass. Leave the comprehensive suite run to verification.
