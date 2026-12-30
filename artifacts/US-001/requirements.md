# Requirements: US-001
## Summary

Provide a basic HTML calculator page that accepts a text expression containing plain-integer input literals and calculates results using standard BODMAS precedence for `+`, `-`, `*`, `/`, and `%`. Calculation results may be decimals. The UI provides Calculate and Clear actions and reports invalid expressions consistently.

Each numeric input literal, intermediate numeric value, and final result may contain at most five digit positions. Fractional digit positions count toward the limit. If any input/intermediate/result exceeds the limit, the page shall display exactly `Invalid Expression`, without rounding or truncation of the over-limit value.

## Functional
| ID | Requirement | Acceptance criteria |
|---|---|---|
| FR-1 | The page shall provide a text expression input and a visible Calculate action. | T-1: With a valid text expression, selecting Calculate produces a result. |
| FR-2 | The calculator shall support the operators `+`, `-`, `*`, `/`, and `%`. | T-2: Each supported operator is accepted and its mathematical operation is reflected in the result. |
| FR-3 | The calculator shall evaluate expressions using standard BODMAS precedence. | T-3: `2 + 3 * 4` returns `14`, and bracketed subexpressions are evaluated before operators outside the brackets. |
| FR-4 | Expression numeric input literals shall be plain integers only; no decimal input literals are allowed. | T-4: Expressions using plain integers are accepted. A decimal input literal, such as `1.5`, displays exactly `Invalid Expression`. |
| FR-5 | The calculator shall support decimal calculation results. | T-5: A valid operation that produces a decimal value displays that decimal value. Required decimal result precision/rounding: Not Found. |
| FR-6 | The calculator shall treat empty expressions, malformed or invalid expressions, malformed brackets, and division by zero as invalid. | T-6: Each case displays exactly `Invalid Expression`, with no crash or additional displayed error text. |
| FR-7 | The calculator shall treat modulo by zero as an incorrect operation. | T-7: An expression that attempts modulo by zero, such as `10 % 0`, displays exactly `Incorrect`, with no crash or additional displayed error text. |
| FR-8 | The page shall provide a Clear action that removes the entered expression and any displayed result/error. | T-8: After entering or calculating an expression, selecting Clear leaves the text input and result/error area empty. |
| FR-9 | Each plain-integer input literal, intermediate numeric value, and final result shall contain at most five digit positions; integer and fractional digit positions both count, while a decimal point and sign do not count as digit positions. Any input literal, intermediate value, or final result that exceeds five digit positions shall display exactly `Invalid Expression`, without rounding or truncating the over-limit value. | T-9: An input literal with more than five digits, such as `123456`, displays exactly `Invalid Expression`. T-10: An expression that produces an over-limit intermediate, such as `99999 + 1 + 1`, displays exactly `Invalid Expression`. T-11: An expression that produces an over-limit final result, such as `99999 * 2`, displays exactly `Invalid Expression`. T-12: A decimal result or intermediate represented with more than five total digit positions, such as `12.3456`, displays exactly `Invalid Expression`; no rounding or truncation is performed. |

## Non-functional
| ID | Requirement | Measure |
|---|---|---|
| NFR-1 | User input shall be validated before calculation and the page shall remain usable after an invalid expression. | T-4, T-6, T-7, T-8, T-9, T-10, T-11, T-12: No crash occurs; exact `Invalid Expression` or `Incorrect` behavior is verified for the applicable input. |
| NFR-2 | Implementation shall follow the workspace coding, security, error-handling, and testing standards. | T-7: Review and tests cite applicable FR/NFR IDs and comply with [coding](../../reference_docs/standards/coding.md), [security](../../reference_docs/standards/security.md), [errors](../../reference_docs/standards/errors.md), and [testing](../../reference_docs/standards/testing.md). |
| NFR-3 | The UI shall clearly present the result, `Invalid Expression`, or `Incorrect`. | T-1, T-5, T-6, T-7: The result/error is visible in the page after Calculate is selected. |

## Out of scope
- Scientific, trigonometric, logarithmic, exponent, or other operators not listed in FR-2.
- Server-side processing, persistence, calculation history, and external-network features.
- An on-screen calculator keypad or mouse-only expression entry.
- Accessibility, browser-support, performance, and visual-design targets not supplied in the source material.
- Decimal result rounding or precision rules beyond the five-digit-position limit; required precision/rounding is Not Found.
- Additional numeric input forms or syntax rules not established by the supplied clarification.

## Questions and answers
- Q1: Which operators must be supported?
  - A1: `+`, `-`, `*`, `/`, and `%`.
- Q2: How shall invalid input and divide-by-zero be handled?
  - A2: Empty, malformed/invalid expressions, malformed brackets, and divide-by-zero shall display exactly `Invalid Expression`.
- Q3: What UI controls are required?
  - A3: A text expression input, Calculate, and Clear.
- Q4: Are decimal results required?
  - A4: Yes, decimal results are required.
- Q5: What precedence is required?
  - A5: Standard BODMAS precedence.
- Q6: May expression input literals contain decimals?
  - A6: No. Numeric inputs shall be plain integers only. Decimal input literals are invalid and shall display exactly `Invalid Expression`.
- Q7: May calculation results contain decimals?
  - A7: Yes. Required decimal result precision/rounding is Not Found.
- Q8: How shall modulo by zero be handled?
  - A8: `Incorrect`, exactly.
- Q9: How shall unary signs and other parser grammar decisions be handled?
  - A9: Not Found. No additional syntax rules shall be inferred beyond the stated plain-integer input clarification.
- Q10: What numeric-size limit applies to inputs, intermediates, and results?
  - A10: At most five digit positions are allowed for each plain-integer input literal, intermediate numeric value, and final result. Integer and fractional digit positions count; a decimal point and sign do not count as digit positions. An over-limit input, intermediate, or result shall display exactly `Invalid Expression` without rounding or truncation.
