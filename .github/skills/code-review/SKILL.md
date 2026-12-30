---
name: code-review
description: Review the implementation before the PR
---
Input: requirements.md, the diff, and the files in `reference_docs/standards/`.
Record PASS or FAIL with evidence in `<artifacts>/code-review.md` for: Correctness, Security, Error Handling, Test Coverage, Code Clarity, DRY, Dependency Safety.
List findings using [review-findings](../review-findings/SKILL.md).
Review test coverage and implementation-stage test evidence, but do not execute the test suite during code review.
