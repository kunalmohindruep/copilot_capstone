# Architecture: US-001

## Component diagram (Mermaid)

```mermaid
flowchart LR
    User[Browser user] --> UI[HTML calculator UI]
    UI --> Calculator[Expression calculator]
    Calculator --> Validator[Expression validator]
    Calculator --> Parser[Precedence parser]
    Parser --> Result[Decimal result or Invalid Expression]
    Result --> UI
```

## Data flow (Mermaid)

```mermaid
sequenceDiagram
    actor User
    participant UI as Calculator UI
    participant Validation as Expression Validator
    participant Evaluation as Expression Evaluator

    User->>UI: Enter expression and select Calculate
    UI->>Validation: Submit complete expression
    Validation-->>UI: Invalid Expression if empty, unsupported, or malformed
    Validation->>Evaluation: Validated expression
    Evaluation-->>UI: Decimal result or Invalid Expression
    User->>UI: Select Clear
    UI-->>UI: Clear expression field and displayed result
```

## Components and responsibilities

- **HTML calculator UI:** Renders one text expression field, one Calculate action, and one Clear action; forwards the complete input to validation and displays only a decimal result or exactly `Invalid Expression`.
- **Expression validator:** Checks the entire input before evaluation for non-empty content, supported characters and operators, matched, well-formed brackets, and the decimal-literal grammar.
- **Expression evaluator:** Parses bracketed subexpressions and operators according to standard precedence and left-to-right associativity, then returns decimal formatting or `Invalid Expression` for invalid operations such as division or modulo by zero and non-finite/overflow results.
- **Automated tests:** Verify UI behaviour and calculator behaviour with the traceable happy-path and invalid-case matrix below, including precedence, decimal literals, division/modulo by zero, clear behaviour, and non-finite results.

## Technology choices and reasons

Options considered:

1. **Static HTML with browser JavaScript (recommended):** Smallest implementation for a browser-only calculator. It requires no server or external integration and keeps validation and evaluation in small, readable units.
2. **HTML UI served by Python with server-side evaluation:** Adds deployment and request-handling complexity and does not improve this in-scope calculator.
3. **Library-based expression parser:** Avoided because a general library dependency would add versioning and audit cost without addressing requirements beyond the small supported grammar.

Recommended technologies:

- Browser HTML for FR-1 and FR-7.
- Vanilla JavaScript for input validation, parsing, evaluation, and display.
- Python `pytest` for behaviour-based tests, matching `project.json`.
- Pinned dependencies if any package is introduced; the default implementation should remain dependency-free.

No technology choice is specified by the requirements for a calculator engine or UI framework, so the static browser implementation is the simplest fitting architecture.

## Failure and security design

- Validation is the boundary before evaluation for every Calculate action, satisfying [security](../../docs/standards/security.md).
- Invalid empty, unsupported, malformed, division-by-zero, modulo-by-zero, or non-finite results return exactly `Invalid Expression`; exceptions and stack traces are not exposed, satisfying [errors](../../docs/standards/errors.md).
- The evaluator accepts only decimal literals, whitespace, `+`, `-`, `*`, `/`, `%`, and balanced brackets after validation. Unsupported characters are rejected.
- A decimal literal is `DIGITS [ '.' DIGITS ]`, where `DIGITS` is one or more ASCII digits (`0`-`9`). The optional fractional part is therefore required to contain at least one digit. Leading-and-trailing-dot forms (`.5`, `1.`), repeated separators (`1.2.3`), and other numeric spellings are invalid. A decimal point is the only supported decimal separator. Validation consumes the complete input; no prefix of a malformed expression may be evaluated.
- Every operation result is checked before being used: it must be a finite JavaScript number and must have finite decimal formatting. If an operation produces `NaN`, `Infinity`, `-Infinity`, or a result outside the finite numeric representation, the complete expression is invalid and the UI receives exactly `Invalid Expression`. Valid finite results are formatted as decimal text, without exposing `NaN`, infinities, or exponent-only/error states.
- Division by zero and modulo by zero are invalid operations. The evaluator rejects a zero divisor before division or remainder; this includes direct zero literals, bracketed zero subexpressions, and signed/negative zero. Any such expression returns exactly `Invalid Expression`.
- There are no secrets, network calls, credentials, external integrations, or persistent inputs.
- Dependency risk is minimized by avoiding third-party runtime dependencies. Any future dependency must be pinned and checked with the audit command in `project.json`.

## Automated test matrix

| Test ID | Behaviour-based test | Required coverage |
|---|---|---|
| T-001 | UI exposes one expression field, Calculate, and Clear | FR-1 |
| T-002 | UI accepts a valid expression and displays the decimal result | FR-1, FR-4 |
| T-003 | Supported operators and bracketed subexpressions calculate successfully | FR-2 |
| T-004 | Unsupported operators/characters and complete malformed expressions are rejected | FR-2, FR-5, NFR-1, NFR-2 |
| T-005 | Empty and whitespace-only input produces exactly `Invalid Expression` | FR-5, NFR-1, NFR-2 |
| T-006 | Mismatched, unclosed, and extra brackets produce exactly `Invalid Expression` | FR-5, NFR-1, NFR-2 |
| T-007 | Decimal literals accept `12.5` and reject `.5`, `1.`, and `1.2.3` at the complete-input boundary | FR-2, FR-4, FR-5, NFR-1, NFR-2 |
| T-008 | BODMAS and left-to-right associativity cover `2 + 3 * 4`, `(2 + 3) * 4`, and `20 / 5 * 2` | FR-3 |
| T-009 | Division by zero, including bracketed zero, produces exactly `Invalid Expression` | FR-6, NFR-1 |
| T-010 | Modulo by zero, including `(0)`, `(-0)`, and bracketed zero, produces exactly `Invalid Expression` | FR-2, FR-5, NFR-1 |
| T-011 | Overflow and non-finite operation results, including `Infinity`/`NaN`-producing cases, produce exactly `Invalid Expression` | FR-4, FR-5, NFR-1 |
| T-012 | Valid finite fractional and whole-number results use decimal formatting | FR-4 |
| T-013 | Clear removes the expression and any previous displayed result | FR-7 |
| T-014 | Invalid results and malformed inputs expose no exception or stack trace | NFR-1, NFR-2 |

## Requirement coverage

| Requirement ID | Component |
|---|---|
| FR-1 | HTML calculator UI |
| FR-2 | Expression validator; Expression evaluator |
| FR-3 | Expression evaluator |
| FR-4 | Expression evaluator; HTML calculator UI |
| FR-5 | Expression validator; Expression evaluator |
| FR-6 | Expression evaluator |
| FR-7 | HTML calculator UI |
| NFR-1 | Expression validator; Expression evaluator; HTML calculator UI |
| NFR-2 | Expression validator |
| NFR-3 | HTML calculator UI; Expression validator; Expression evaluator; Automated tests |

Quality rules: [coding](../../docs/standards/coding.md), [testing](../../docs/standards/testing.md), [errors](../../docs/standards/errors.md), [security](../../docs/standards/security.md).
