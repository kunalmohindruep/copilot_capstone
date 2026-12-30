# Architecture: US-001

## Architecture options considered

| Option | Trade-offs |
|---|---|
| Static HTML/JavaScript page with a small recursive-descent parser | Selected. Matches the browser-only, no-persistence scope, avoids unsafe expression evaluation, and keeps UI and calculation logic separated. It is small enough for the required operators and BODMAS precedence. |
| Use JavaScript `eval` or an expression-construction library | Rejected. `eval` adds unnecessary injection risk; a library would add dependency and setup cost for behavior already expressible by a small parser. |
| Client UI plus server-side calculation API | Rejected. Requires backend hosting and conflicts with the out-of-scope server-side-processing requirement. |

## Component diagram (Mermaid)
```mermaid
flowchart TD
    User[User] --> UI[HTML UI]
    UI --> Validator[Expression validation and parser]
    Validator --> Evaluator[Operator evaluator]
    Evaluator --> Validator
    Validator --> UI
```

## Data flow (Mermaid)
```mermaid
sequenceDiagram
    actor User
    participant UI as HTML UI
    participant Parser as Validation and expression parser
    participant Result as Result area

    User->>UI: Enter expression and select Calculate
    UI->>Parser: Submit expression text through the UI error boundary
    Parser->>Parser: Validate integer literals, parse brackets and operators, and evaluate with BODMAS precedence
    alt Valid expression
        Parser-->>UI: Numeric result
        UI->>Result: Display result as text
    else FR-6 invalid, FR-9 over-limit, or NFR-1 unexpected calculation failure
        Parser-->>UI: Invalid state
        UI->>Result: Display exactly "Invalid Expression" as text
    else FR-7 modulo by zero
        Parser-->>UI: Incorrect state
        UI->>Result: Display exactly "Incorrect" as text
    end
    User->>UI: Select Clear
    UI->>UI: Empty input and result/error area
```

## Components and responsibilities

### HTML UI
- Provides the text expression input, visible Calculate action, Clear action, and result/error area.
- Sends the current input text only to the local expression parser.
- Clears both input and result/error content when Clear is selected.
- Writes expression results and error text only through text-only DOM APIs (for example, `textContent` or an equivalent text node operation).
- Does not use `innerHTML`, HTML construction, or markup interpretation for result or error output.
- Meets the FR-1, FR-8, and NFR-3 UI outcomes.

### Expression validation and parser
- Validates that the input is non-empty and composed only of the supported expression grammar required by FR-2 through FR-7.
- Accepts plain-integer numeric literals, `+`, `-`, `*`, `/`, `%`, and balanced brackets.
- Decimal input literals are rejected. An expression containing a decimal input literal, including examples such as `1.5`, produces exactly `Invalid Expression` under FR-4 and FR-6.
- The approved requirements establish plain-digit integer literals but do not establish complete parser tokenization grammar. Details such as unary signs, whitespace policy, leading-zero policy, adjacent operators, exponent notation, and other numeric forms are **Not Found**; the parser must not invent rules for those details.
- Applies the FR-9/T-9 through T-12 five-digit-position limit to every plain-integer input literal and to each intermediate and final numeric value.
- Counts integer digit positions and fractional digit positions toward the five-position maximum; the decimal point and sign do not count.
- Rejects any input literal or intermediate/final value over the limit as exactly `Invalid Expression`, before any over-limit value is passed to the UI.
- Rejects malformed expressions and malformed brackets without executing any expression.
- Detects divide-by-zero and returns the invalid state required by FR-6.
- Detects modulo-by-zero and returns the distinct `Incorrect` state required by FR-7.
- Parses multiplication/division/modulo and addition/subtraction with standard BODMAS precedence and bracketed subexpressions, implementing FR-2 and FR-3.

### Operator evaluator
- Applies the precedence levels represented by brackets, multiplication/division/modulo, and addition/subtraction.
- Supports decimal-valued calculation results under FR-5, with FR-9/T-9–T-12 applied to the exact mathematical value.
- Uses exact mathematical decimal-value semantics for limit checking, not binary floating-point approximation or runtime display rounding. Intermediate values are therefore checked before further operations and the final value is checked before display.
- A non-terminating decimal result, such as `1/3`, exceeds the five-digit-position cap and is rejected as exactly `Invalid Expression` because it has no finite exact decimal representation within the limit.
- For a terminating exact result that has at most five integer and fractional digit positions, the evaluator may pass it to the UI subject to the existing requirement that separate decimal display precision/rounding remains **Not Found**.
- Does not add a rounding or trailing-zero policy. No over-limit value is rounded or truncated; it is rejected. No finite result display behavior is invented beyond the existing requirements.
- Applies no decimal precision rule to hide or manufacture fractional positions when determining whether an exact mathematical value exceeds FR-9.
- The parser/evaluator returns numeric results for display; it does not persist, log, or transmit expressions.

## Technology choices and reasons
- **Vanilla HTML, CSS, and JavaScript:** the simplest browser-only implementation for the stated UI and no-server scope.
- **Small recursive-descent parser:** provides explicit validation and precedence without unsafe expression evaluation or a new dependency.
- **No backend, database, external service, or third-party calculation dependency:** consistent with the out-of-scope server processing, persistence, history, and network features.
- Dependencies, if later needed by implementation, must use pinned versions in accordance with the coding standard.

## Failure and security design

### Invalid Expression outcome
- FR-6 requires exactly `Invalid Expression` for empty expressions, malformed or invalid expressions, malformed brackets, and divide-by-zero.
- FR-9 requires exactly `Invalid Expression` for an input literal, intermediate value, or final result that exceeds five digit positions, including `123456`, `99999 + 1 + 1`, `99999 * 2`, `12.3456`, and any non-terminating exact value such as `1/3`.
- Unsupported characters/operators, decimal input literals (FR-4), malformed expressions, malformed brackets, divide-by-zero, and FR-9 over-limit values are normalized to this same outcome.
- The UI boundary catches handled invalid states and unexpected parser or runtime failures and converts them to exactly `Invalid Expression` with no extra text.
- This satisfies NFR-1 by keeping the page usable after failure and NFR-3 by presenting the exact text visibly.

### Incorrect outcome
- FR-7 requires exactly `Incorrect` for modulo by zero, such as `10 % 0`.
- Modulo-by-zero is handled distinctly from divide-by-zero and is never rewritten as `Invalid Expression`, `NaN`, or an implementation-specific message.
- The UI remains usable after this outcome under NFR-1.

### Security and error controls
- DR-004: write results and errors only through text-only DOM APIs such as `textContent`; do not use `innerHTML`, HTML construction, or markup interpretation.
- DR-005: route Calculate submission and parser/evaluator calls through one UI error boundary. Normalize handled invalid states and unexpected failures to the applicable specified outcome: `Invalid Expression` or `Incorrect`.
- Do not expose stack traces, exception names, parser internals, or implementation details in the UI.
- Keep parsing local and perform validation before evaluation.
- Do not use `eval`, dynamic code execution, or server calls.
- Avoid displaying stack traces or implementation details.
- After failure, leave the UI usable and allow Calculate or Clear to be selected again.

## Requirement coverage

| Requirement ID | Component |
|---|---|
| FR-1 | HTML UI; Expression validation and parser |
| FR-2 | Expression validation and parser; Operator evaluator |
| FR-3 | Expression validation and parser; Operator evaluator |
| FR-4 | Expression validation and parser; HTML UI |
| FR-5 | Operator evaluator; HTML UI |
| FR-6 | HTML UI; Expression validation and parser; UI error boundary |
| FR-7 | Expression validation and parser; Operator evaluator; HTML UI |
| FR-8 | HTML UI |
| FR-9; T-9, T-10, T-11, T-12 | Expression validation and parser; Operator evaluator; HTML UI |
| NFR-1 | HTML UI; Expression validation and parser; UI error boundary |
| NFR-2 | Implementation constraints across all components: coding, security, error-handling, and testing standards |
| NFR-3 | HTML UI result/error area |

## Design-review controls

| Finding | Architecture disposition |
|---|---|
| DR-001 | Accepted integer-only input contract from FR-4. Decimal input literals are rejected. Remaining parser grammar details are **Not Found**, not invented. |
| DR-002 | Accepted distinct modulo-by-zero contract: `Incorrect` exactly, while divide-by-zero remains `Invalid Expression`. |
| DR-003 | Accepted no-invented-rule control: decimal results are supported, while precision and rounding remain **Not Found**. |
| DR-004 | Accepted text-only DOM output control. |
| DR-005 | Accepted one UI/parser error boundary for exact outcome normalization and containment of unexpected failures. |
| DR-006 | Accepted five-digit-position limit across input literals, intermediates, and final results. Fractional positions count. Limit checks use exact mathematical decimal values and therefore reject non-terminating exact results such as `1/3` rather than rounding them. No rounding or truncation is applied to over-limit values. |
