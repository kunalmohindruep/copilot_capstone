# PR Draft — US-001: Basic BODMAS Calculator

## Summary
Added a basic browser-based calculator that validates and evaluates expressions using `+`, `-`, `*`, `/`, `%`, brackets, and standard BODMAS precedence. It displays decimal results or `Invalid Expression`, and provides Calculate and Clear actions.

## Changes Made
- `src/index.html`, `src/styles.css`, `src/calculator-app.js`: add the calculator UI and wire Calculate/Clear behavior.
- `src/calculator-validator.js`, `src/calculator-evaluator.js`: validate complete expressions and evaluate supported operations with precedence and safe invalid-result handling.
- `tests/test_calculator_validator.py`, `tests/test_calculator_evaluator.py`: add behavior-based validator and evaluator coverage.
- `package.json`: configure the project.
- `artifacts/US-001/`: record requirements, architecture, design review, implementation plan, code review, verification, status, and this PR draft.
- `CHANGELOG.md`: record the calculator feature.

## Test Evidence
- `python -m pytest -q` — PASS; `12 passed in 5.96s` (from `artifacts/US-001/verification.md`).
- `pip-audit` — unavailable; the command was not recognized (from `artifacts/US-001/verification.md`).
- Code review — **FAIL, accepted by the user**. Blocking gap: no browser/UI or end-to-end coverage for the expression field, Calculate/Clear behavior, and visible result contract.

## Known Limitations
- The accepted UI coverage gap remains; FR-1/FR-7 and related visible-result behavior are only partially verified.
- Architecture test-matrix IDs T-010 (broader modulo-by-zero cases), T-011 (overflow/non-finite cases), and T-012 (fractional/whole-number decimal-format coverage) remain explicitly deferred. These are deferred test-matrix IDs, not implementation-plan tasks; the implementation plan contains T-001 through T-009 only. Existing unit coverage includes some related cases, but the deferred scope is not represented as fully covered.
- `pip-audit` did not run successfully because it was unavailable.
- PR number/URL: https://github.com/kunalmohindruep/copilot_capstone/pull/1
- The workspace is on `feature/US-001-basic-bodmas-calculator`; the PR will target `origin/main`.

## Reviewer Checklist
- [ ] Requirements met
- [ ] Tests pass
- [ ] No secrets
- [ ] Review findings resolved
