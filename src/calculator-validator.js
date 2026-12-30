export function validateExpression(expression) {
  if (typeof expression !== "string" || expression.trim() === "") {
    return { valid: false, message: "Invalid Expression" };
  }

  const text = expression.replace(/\s/g, "");
  if (text === "") {
    return { valid: false, message: "Invalid Expression" };
  }

  if (!/^[0-9+\-*\/%().]+$/.test(text)) {
    return { valid: false, message: "Invalid Expression" };
  }

  let index = 0;
  let parentheses = 0;

  function parseExpression() {
    if (!parseTerm()) {
      return false;
    }

    while (index < text.length) {
      if (text[index] !== "+" && text[index] !== "-") {
        break;
      }
      index += 1;
      if (!parseTerm()) {
        return false;
      }
    }

    return true;
  }

  function parseTerm() {
    if (!parseUnary()) {
      return false;
    }

    while (index < text.length) {
      if (!["*", "/", "%"].includes(text[index])) {
        break;
      }
      index += 1;
      if (!parseUnary()) {
        return false;
      }
    }

    return true;
  }

  function parseUnary() {
    while (text[index] === "+" || text[index] === "-") {
      index += 1;
    }
    return parseFactor();
  }

  function parseFactor() {
    if (text[index] === "(") {
      parentheses += 1;
      index += 1;
      if (!parseExpression()) {
        return false;
      }
      if (text[index] !== ")") {
        return false;
      }
      index += 1;
      parentheses -= 1;
      return true;
    }

    return parseNumber();
  }

  function parseNumber() {
    const start = index;
    while (/[0-9]/.test(text[index] || "")) {
      index += 1;
    }

    if (index === start) {
      return false;
    }

    if (text[index] === ".") {
      index += 1;
      const fractionStart = index;
      while (/[0-9]/.test(text[index] || "")) {
        index += 1;
      }
      if (index === fractionStart) {
        return false;
      }
    }

    return true;
  }

  const valid = parseExpression() && index === text.length && parentheses === 0;
  return valid
    ? { valid: true, message: "" }
    : { valid: false, message: "Invalid Expression" };
}
