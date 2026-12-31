const INVALID_EXPRESSION = "Invalid Expression";
const MAX_LITERAL_DIGITS = 5;

class InvalidExpressionError extends Error {}

class ExpressionParser {
  constructor(source) {
    this.source = source;
    this.position = 0;
  }

  parse() {
    const expression = this.parseExpression();
    this.skipSpaces();

    if (this.position !== this.source.length) {
      throw new InvalidExpressionError(INVALID_EXPRESSION);
    }

    return expression;
  }

  parseExpression() {
    let expression = this.parseTerm();

    while (true) {
      this.skipSpaces();
      const operator = this.source[this.position];

      if (operator !== "+" && operator !== "-") {
        return expression;
      }

      this.position += 1;
      expression = this.createBinaryExpression(
        operator,
        expression,
        this.parseTerm()
      );
    }
  }

  parseTerm() {
    let expression = this.parseFactor();

    while (true) {
      this.skipSpaces();
      const operator = this.source[this.position];

      if (operator !== "*" && operator !== "/" && operator !== "%") {
        return expression;
      }

      this.position += 1;
      expression = this.createBinaryExpression(
        operator,
        expression,
        this.parseFactor()
      );
    }
  }

  parseFactor() {
    this.skipSpaces();
    const character = this.source[this.position];

    if (character === "(") {
      this.position += 1;
      const expression = this.parseExpression();
      this.skipSpaces();

      if (this.source[this.position] !== ")") {
        throw new InvalidExpressionError(INVALID_EXPRESSION);
      }

      this.position += 1;
      return expression;
    }

    if (character >= "0" && character <= "9") {
      const start = this.position;

      while (
        this.source[this.position] >= "0" &&
        this.source[this.position] <= "9"
      ) {
        this.position += 1;
      }

      const value = this.source.slice(start, this.position);
      if (value.length > MAX_LITERAL_DIGITS) {
        throw new InvalidExpressionError(INVALID_EXPRESSION);
      }

      return { type: "integer", value };
    }

    throw new InvalidExpressionError(INVALID_EXPRESSION);
  }

  createBinaryExpression(operator, left, right) {
    return { type: "binary", operator, left, right };
  }

  skipSpaces() {
    while (this.source[this.position] === " ") {
      this.position += 1;
    }
  }
}

function parseExpression(source) {
  try {
    if (typeof source !== "string") {
      throw new Error(INVALID_EXPRESSION);
    }

    return {
      status: "valid",
      ast: new ExpressionParser(source).parse(),
    };
  } catch (error) {
    if (!(error instanceof InvalidExpressionError)) {
      throw error;
    }

    return {
      status: "invalid",
      message: INVALID_EXPRESSION,
    };
  }
}

module.exports = { parseExpression };
