# Verification: US-001

## Commands and output

| Command | Result | Output |
|---|---|---|
| `python -m pytest -q` | PASS (exit code 0) | `12 passed in 5.96s` |
| `pip-audit` | NOT RUN SUCCESSFULLY (exit code 1) | `pip-audit : The term 'pip-audit' is not recognized...` |

The configured test command passed with 12 tests.

## Requirement to test

| Requirement ID | Test | Result |
|---|---|---|
| FR-1 | Static source check of `src/index.html`; T-001 UI structure is implemented but not browser-tested | PARTIAL — implementation present; accepted UI test coverage gap; no browser/UI test |
| FR-2 | `test_validator_accepts_supported_expression_FR2_NFR2_NFR3`, `test_validator_rejects_unsupported_characters_FR2_FR5_NFR1_NFR2`, `test_supported_operators_and_decimal_results_FR2_FR4` | PASS |
| FR-3 | `test_bodmas_precedence_FR3`, `test_left_to_right_associativity_FR3` | PASS |
| FR-4 | `test_validator_accepts_valid_decimal_literal_T007_FR2_FR4`, `test_supported_operators_and_decimal_results_FR2_FR4`, `test_overflow_returns_invalid_result_FR4_FR5_NFR1` | PASS for existing unit coverage |
| FR-5 | Empty, malformed-bracket, unsupported-character, invalid-decimal, modulo-zero, and overflow validator/evaluator tests | PASS for existing unit coverage |
| FR-6 | `test_division_by_zero_FR6_NFR1` | PASS |
| FR-7 | Static source check of Clear wiring in `src/calculator-app.js`; T-013 is not browser-tested | PARTIAL — implementation present; accepted UI test coverage gap; no browser/UI test |
| NFR-1 | Invalid-input and zero-operation tests in validator/evaluator suites; static UI catch fallback check | PASS for existing unit/static coverage |
| NFR-2 | Complete-expression validation tests; static UI invokes `validateExpression()` before evaluation | PASS for existing unit/static coverage |
| NFR-3 | 12 behaviour-based unit tests cite FR/NFR IDs | PARTIAL — implementation and tests are present, but browser/UI coverage remains missing |

## Accepted verification gaps

- The code-review finding is accepted by the user: the repository has no browser UI or end-to-end coverage for Calculate/Clear and the visible result contract.
- T-010, T-011, and T-012 remain explicitly deferred and were not implemented or added to tests:
  - T-010 — modulo-by-zero/bracketed/signed-zero coverage
  - T-011 — overflow/non-finite operation coverage
  - T-012 — valid finite fractional and whole-number decimal-format coverage
- No source or test files were modified.

## Document quality checks

| Check | Result |
|---|---|
| Required output document | Not Applicable — this is a browser app and no generated output document is produced |
| Required document sections | Not Applicable — no generated output document |
| Accuracy against source | Not Applicable — no generated output document |
| `Not Found` handling | Not Found — no generated output document exists to apply this handling |
| Secrets check | PASS — verification report contains no secrets |
| Working links | Not Applicable — no generated output document |
| Traceability | PASS — requirements, tests, code, and deferred T-010 through T-012 are recorded |
