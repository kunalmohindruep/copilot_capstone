---
name: create-pr
description: Changelog and pull request
---
Input: all artifacts and `git diff` against the default branch.
1. Update CHANGELOG.md.
2. Draft the PR text using [template](template.md) and wait for approval.
3. Commit remaining files, push the branch, run `gh pr create`.
