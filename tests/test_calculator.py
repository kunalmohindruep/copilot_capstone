import json
import subprocess

import pytest


NODE_PARSE_SCRIPT = """
const { parseExpression } = require("./src/calculator.js");
let source = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => { source += chunk; });
process.stdin.on("end", () => {
  process.stdout.write(JSON.stringify(parseExpression(source)));
});
"""


def parse_expression(source):
    completed = subprocess.run(
        ["node", "-e", NODE_PARSE_SCRIPT],
        input=source,
        capture_output=True,
        check=True,
        text=True,
    )
    return json.loads(completed.stdout)


def test_FR2_FR3_T2_T3_parses_operators_with_BODMAS_precedence():
    result = parse_expression("2 + 3 * 4")

    assert result["status"] == "valid"
    assert result["ast"] == {
        "type": "binary",
        "operator": "+",
        "left": {"type": "integer", "value": "2"},
        "right": {
            "type": "binary",
            "operator": "*",
            "left": {"type": "integer", "value": "3"},
            "right": {"type": "integer", "value": "4"},
        },
    }


@pytest.mark.parametrize(
    ("source", "operator"),
    [("1+2", "+"), ("3-1", "-"), ("2*3", "*"), ("6/2", "/"), ("5%2", "%")],
)
def test_FR2_T2_accepts_each_supported_operator(source, operator):
    result = parse_expression(source)

    assert result["status"] == "valid"
    assert result["ast"]["operator"] == operator


def test_FR3_T3_parses_nested_bracketed_subexpressions():
    result = parse_expression("((1+2)*3)")

    assert result == {
        "status": "valid",
        "ast": {
            "type": "binary",
            "operator": "*",
            "left": {
                "type": "binary",
                "operator": "+",
                "left": {"type": "integer", "value": "1"},
                "right": {"type": "integer", "value": "2"},
            },
            "right": {"type": "integer", "value": "3"},
        },
    }


def test_FR4_T4_accepts_plain_integer_literals_within_digit_limit():
    result = parse_expression("12345")

    assert result == {
        "status": "valid",
        "ast": {"type": "integer", "value": "12345"},
    }


def test_FR4_FR6_unexpected_parser_errors_propagate_instead_of_becoming_invalid():
    script = """
const { parseExpression } = require("./src/calculator.js");
const originalSlice = String.prototype.slice;
String.prototype.slice = () => { throw new TypeError("unexpected parser failure"); };
try {
  let outcome;
  try {
    parseExpression("1");
    outcome = { status: "returned" };
  } catch (error) {
    outcome = { status: "thrown", name: error.name, message: error.message };
  }
  process.stdout.write(JSON.stringify(outcome));
} finally {
  String.prototype.slice = originalSlice;
}
"""
    completed = subprocess.run(
        ["node", "-e", script],
        capture_output=True,
        check=True,
        text=True,
    )

    assert json.loads(completed.stdout) == {
        "status": "thrown",
        "name": "TypeError",
        "message": "unexpected parser failure",
    }


@pytest.mark.parametrize(
    "source",
    [
        "",
        "1+",
        "(1+2",
        "1+2)",
        "1.5",
        "1^2",
        "1a2",
        "123456",
    ],
)
def test_FR4_FR6_FR9_T4_T6_T9_rejects_invalid_or_overlong_input(source):
    assert parse_expression(source) == {
        "status": "invalid",
        "message": "Invalid Expression",
    }
