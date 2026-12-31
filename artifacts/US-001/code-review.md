# Code Review: US-001

## Scope

Reviewed the approved requirements, implementation plan, architecture, design review, workspace standards, and the branch diff against `main`. This review covers the implementation as currently present; no test suite was executed and no source or test file was changed.

## Category disposition

| Category | Result | Evidence |
|---|---|---|
| Correctness | FAIL | The implemented parser is present, but calculation, decimal results, exact evaluation, divide/modulo outcomes, intermediate/final limits, and Calculate UI wiring are not implemented. The paused tasks are IMP-004 and IMP-005. |
| Security | PASS | No `innerHTML`, markup construction, `eval`, dynamic code execution, server call, secret, or third-party calculation dependency is present. `src/app.js:6-7` uses `textContent` for the shared output area. |
| Error Handling | FAIL | Parser-level invalid syntax is normalized to `Invalid Expression`, but the UI boundary, divide-by-zero/ modulo-by-zero distinction, unexpected-failure normalization, and recovery behavior required by NFR-1/FR-6/FR-7 are absent. These are paused in IMP-005. |
| Test Coverage | FAIL | Existing tests cover parser precedence and basic invalid input only. They do not cover Calculate, decimal/evaluation results, `/0`, `%0`, digit limits, Clear, text-only DOM output, or T-1 through T-12. IMP-007 is paused. |
| Code Clarity | PASS | `src/calculator.js` uses small named parser functions and clear AST types; `src/app.js` has a direct text-only output helper and Clear handler. |
| DRY | PASS | No duplicated implementation exists in the completed scope; output is routed through `setOutputText`, and parser operations share recursive-descent functions. |
| Dependency Safety | PASS | The branch adds no application dependency or dependency manifest change. `calculator.js` is self-contained and uses no third-party package. A dependency audit belongs to paused IMP-008 and was not performed or guessed. |

## Findings

| ID | Severity | Location | Finding | Recommendation | Decision |
|---|---|---|---|---|---|
| CR-001 | High | `src/index.html:11-13`; `src/app.js:1-12` | **Incomplete Calculate integration — intentionally paused in IMP-005.** The HTML exposes Calculate, but `app.js` has no Calculate listener or call to `parseExpression`, so it cannot produce a result or specified error text. FR-1, FR-5, FR-6, FR-7, NFR-1, and NFR-3/T-1, T-5 through T-7 are not implemented. | Implement only after approval of the paused IMP-005 scope; route Calculate once through a UI/parser/evaluator boundary and preserve exact text outcomes. | |
| CR-002 | High | `src/calculator.js:1-134`; `src/app.js:1-12` | **No evaluator or five-digit-position enforcement — intentionally paused in IMP-004/IMP-005.** The completed code builds a parser AST and limits input literals by string length only. It does not calculate operators, decimal results, exact rational/decimal values, intermediate/final values, divide/modulo zero, or the FR-9 fractional digit-position limit. FR-2, FR-3, FR-5, FR-9, T-2, T-3, T-5, and T-9 through T-12 are not satisfied as implemented. | Complete IMP-004 and IMP-005 using exact-value semantics and apply the limit after every input/intermediate/final stage without floating-point rounding or truncation. | |
| CR-003 | High | `tests/test_calculator.py:14-134`; `src/app.js:1-12`; `src/index.html:11-15` | **Test coverage is incomplete — intentionally paused in IMP-007.** The tests cover AST parsing and basic invalid input, but no browser/UI test verifies Calculate, decimal results, Clear, exact output text, `/0`, `%0`, limits, text-only output, or recovery. T-1 through T-12 are therefore not evidenced as complete. | Add focused tests only after IMP-005; cover confirmed T-1 through T-12 without inventing unresolved syntax or precision policy. | |

## Completed IMP-003 assessment

No confirmed bug was identified in the completed parser implementation itself. `src/calculator.js:10-134` recognizes plain-digit integer literals, the five supported operators, brackets, and standard precedence. It rejects empty/malformed/unsupported/decimal-literal input and input literals longer than five digits with `Invalid Expression`. Unexpected runtime failures are intentionally not converted by the parser; architecture assigns that normalization to the intentionally paused UI boundary in IMP-005.
