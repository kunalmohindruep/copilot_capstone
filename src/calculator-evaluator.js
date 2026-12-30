export function evaluateExpression(expression) {
  const text = expression.replace(/\s/g, "");
  let index = 0;

  function parseExpression() {
    let value = parseTerm();
    if (value === null) {
      return null;
    }

    while (index < text.length) {
      if (text[index] === "+" || text[index] === "-") {
        const operator = text[index];
        index += 1;
        const right = parseTerm();
        if (right === null) {
          return null;
        }
        value = operator === "+" ? value + right : value - right;
        if (!Number.isFinite(value)) {
          return null;
        }
      } else {
        break;
      }
    }

    return value;
  }

  function parseTerm() {
    let value = parseUnary();
    if (value === null) {
      return null;
    }

    while (index < text.length) {
      if (text[index] !== "*" && text[index] !== "/" && text[index] !== "%") {
        break;
      }

      const operator = text[index];
      index += 1;
      const right = parseUnary();
      if (right === null) {
        return null;
      }

      if (operator === "*") {
        value *= right;
      } else if (operator === "/") {
        if (right === 0) {
          return null;
        }
        value /= right;
      } else {
        if (right === 0) {
          return null;
        }
        value %= right;
      }

      if (!Number.isFinite(value)) {
        return null;
      }
    }

    return value;
  }

  function parseUnary() {
    let sign = 1;
    while (text[index] === "+" || text[index] === "-") {
      if (text[index] === "-") {
        sign *= -1;
      }
      index += 1;
    }
    const value = parseFactor();
    return value === null ? null : sign * value;
  }

  function parseFactor() {
    if (text[index] === "(") {
      index += 1;
      const value = parseExpression();
      if (value === null) {
        return null;
      }
      index += 1;
      return value;
    }

    return parseNumber();
  }

  function parseNumber() {
    const start = index;
    while (/[0-9]/.test(text[index] || "")) {
      index += 1;
    }

    if (text[index] === ".") {
      index += 1;
      while (/[0-9]/.test(text[index] || "")) {
        index += 1;
      }
    }

    return Number(text.slice(start, index));
  }

  const result = parseExpression();
  return index === text.length && Number.isFinite(result) ? result : null;
}

export function formatFiniteResult(value) {
  if (!Number.isFinite(value)) {
    return null;
  }

  if (Object.is(value, -0) || value === 0) {
    return "0";
  }

  let text = String(value);
  if (!text.includes("e") && !text.includes("E")) {
    return text;
  }

  const [coefficient, exponentText] = text.toLowerCase().split("e");
  const exponent = Number(exponentText);
  const sign = coefficient.startsWith("-") ? "-" : "";
  const unsigned = coefficient.replace("-", "");
  const parts = unsigned.split(".");
  const digits = parts.join("");
  const decimalIndex = (parts[0]?.length || 0) + exponent;

  if (decimalIndex <= 0) {
    return `${sign}0.${"0".repeat(-decimalIndex)}${digits}`;
  }
  if (decimalIndex >= digits.length) {
    return `${sign}${digits}${"0".repeat(decimalIndex - digits.length)}`;
  }

  return `${sign}${digits.slice(0, decimalIndex)}.${digits.slice(decimalIndex)}`;
}
