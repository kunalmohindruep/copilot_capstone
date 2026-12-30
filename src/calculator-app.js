import { validateExpression } from "./calculator-validator.js";
import { evaluateExpression, formatFiniteResult } from "./calculator-evaluator.js";

const expressionInput = document.querySelector("#expression");
const calculateButton = document.querySelector("#calculate-button");
const clearButton = document.querySelector("#clear-button");
const resultOutput = document.querySelector("#result");

calculateButton.addEventListener("click", () => {
  try {
    const validation = validateExpression(expressionInput.value);
    if (!validation.valid) {
      resultOutput.textContent = "Invalid Expression";
      return;
    }

    const value = evaluateExpression(expressionInput.value);
    const formatted = value === null ? null : formatFiniteResult(value);
    resultOutput.textContent = formatted === null ? "Invalid Expression" : formatted;
  } catch {
    resultOutput.textContent = "Invalid Expression";
  }
});

clearButton.addEventListener("click", () => {
  expressionInput.value = "";
  resultOutput.textContent = "";
  expressionInput.focus();
});
