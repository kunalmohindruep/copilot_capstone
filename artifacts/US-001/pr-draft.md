# PR Draft: US-001

## Summary

**Title:** Add partial US-001 calculator foundation

Adds a static calculator page shell, Clear behavior, a parser for integer-expression syntax, and parser tests. This is a partial implementation: Calculate is not wired and the parser does not evaluate expressions.

## Changes Made

- `src/index.html`: Add the calculator page shell, expression input, Calculate and Clear controls, and result area.
- `src/app.js`: Add a text-only output helper and Clear behavior; Calculate is not wired.
- `src/calculator.js`: Add integer-expression parsing, supported operator/bracket syntax, BODMAS AST precedence, and invalid-input handling. It does not evaluate expressions.
- `tests/test_calculator.py`: Add parser tests for operator/precedence parsing and supported invalid-input cases.
- `artifacts/US-001/requirements.md`: Record US-001 requirements and acceptance criteria.
- `artifacts/US-001/architecture.md`: Record architecture and failure/security design.
- `artifacts/US-001/design-review.md`: Record design-review findings and dispositions.
- `artifacts/US-001/impl-plan.md`: Record implementation tasks, including paused work.
- `artifacts/US-001/code-review.md`: Record review findings, including failed categories and incomplete implementation.
- `artifacts/US-001/verification.md`: Record verification evidence and incomplete requirements.
- `artifacts/US-001/workflow_execution_status.md`: Track workflow state as Pull Request / awaiting approval.
- `CHANGELOG.md`: Add an Unreleased note describing this partial implementation.
- `artifacts/US-001/pr-draft.md`: Record this unapproved PR draft.

## Test Evidence

- `python -m pytest -q`: The verification artifact records `17 passed in 2.08s` for the existing parser tests. This does not establish that the calculator requirements are met; evaluator and Calculate UI tests are absent.
- `pip-audit`: Unavailable on `PATH`; the verification artifact records that the command failed with exit code 1. No dependency audit result is claimed.

Code review failed **Correctness**, **Error Handling**, and **Test Coverage** because IMP-004, IMP-005, and IMP-007 are intentionally paused: Correctness gaps relate to IMP-004/IMP-005, Error Handling to IMP-005, and Test Coverage to IMP-007.

## Known Limitations

- This is a partial calculator implementation. Calculate is not wired to the parser, and no expression evaluation/result display is implemented.
- Exact decimal evaluation, divide-by-zero and modulo-by-zero UI outcomes, intermediate/final digit-limit enforcement, and the related UI/evaluator tests remain incomplete.
- The 17 recorded passing tests cover parser behavior only; they do not demonstrate full US-001 acceptance.
- `pip-audit` was unavailable, so no dependency-audit pass or findings are claimed.
- Requirements and architecture retain unresolved syntax and decimal display precision/rounding policies as **Not Found**.

## Reviewer Checklist

- [ ] Requirements met — this partial implementation does not meet all US-001 requirements.
- [ ] Tests pass — 17 existing parser tests passed per the verification artifact; required evaluator/UI coverage remains incomplete.
- [x] No secrets — the verification artifact reports none found in `src` or `tests`.
- [ ] Review findings resolved — Correctness, Error Handling, and Test Coverage failed as described above.

**Approval gate:** Draft only. Do not commit, push, or create/publish a PR until the user approves this draft.
