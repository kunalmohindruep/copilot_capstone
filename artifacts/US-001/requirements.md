# Requirements: US-001

## Summary

Provide a basic HTML calculator that accepts a mathematical expression, evaluates it using standard BODMAS precedence, and presents a decimal result or `Invalid Expression` for invalid input.

## Functional

| ID | Requirement | Acceptance criteria |
|---|---|---|
| FR-1 | The user interface shall provide a text expression field and Calculate and Clear actions. | A browser-based user interface contains one text expression field, one Calculate action, and one Clear action. |
| FR-2 | The calculator shall accept the operators `+`, `-`, `*`, `/`, and `%`, including bracketed subexpressions. | A valid expression using any supported operator or brackets calculates successfully. Unsupported operators or characters are rejected as invalid. |
| FR-3 | The calculator shall evaluate expressions using standard BODMAS precedence and left-to-right associativity for operators at the same precedence level. | Brackets are evaluated before division/multiplication/modulo, which are evaluated before addition/subtraction. Examples: `2 + 3 * 4` returns `14`; `(2 + 3) * 4` returns `20`; `20 / 5 * 2` returns `8`. |
| FR-4 | Valid calculation results shall be displayed as decimal values. | A result with a fractional component is displayed in decimal form, and a whole-number result is presented as a decimal value if the implementation's decimal formatting uses decimal notation. |
| FR-5 | Empty, invalid, or malformed-bracket expressions shall produce `Invalid Expression`. | Empty or whitespace-only input and expressions containing malformed, mismatched, unclosed, or extra brackets produce exactly `Invalid Expression`. |
| FR-6 | Division by zero shall produce `Invalid Expression`. | Any expression that attempts to divide by zero produces exactly `Invalid Expression` and does not crash. |
| FR-7 | The Clear action shall reset the expression field and displayed result. | Activating Clear removes the entered expression and removes or clears the previously displayed result. |

## Non-functional

| ID | Requirement | Measure |
|---|---|---|
| NFR-1 | Invalid expression handling shall be consistent and safe. | Invalid input does not expose an exception or stack trace and produces only the required `Invalid Expression` output. Traceability: [errors](../../docs/standards/errors.md). |
| NFR-2 | External input shall be validated before calculation. | Every Calculate action validates the complete expression before evaluation. Traceability: [security](../../docs/standards/security.md). |
| NFR-3 | The calculator shall be implemented and tested in small, readable units with behaviour-based test coverage. | The implementation follows [coding](../../docs/standards/coding.md), and tests cover the happy path and invalid cases and cite FR/NFR IDs as specified by [testing](../../docs/standards/testing.md). |

## Out of scope

- Persistent calculation history
- Scientific or engineering functions beyond `+`, `-`, `*`, `/`, and `%`
- Exponentiation and unsupported operators
- Deployment, authentication, and external integrations
- Detailed visual styling and responsive-design requirements

## Questions and answers

| Question | Answer |
|---|---|
| Which operators must be supported? | `+`, `-`, `*`, `/`, and `%` |
| How should invalid or empty expressions and division by zero be handled? | Print `Invalid Expression` |
| How should malformed bracket expressions be handled? | Print `Invalid Expression` |
| What UI elements are required? | A text expression field with Calculate and Clear actions |
| Must results support decimals and standard BODMAS precedence? | Yes |
