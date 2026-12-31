import json
import subprocess
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
EVALUATOR_PATH = (PROJECT_ROOT / "src" / "calculator-evaluator.js").as_uri()


def evaluate(expression):
    script = (
        f'import {{ evaluateExpression, formatFiniteResult }} from "{EVALUATOR_PATH}";'
        f'const value = evaluateExpression({json.dumps(expression)});'
        f'console.log(JSON.stringify(value === null ? null : formatFiniteResult(value)));'
    )
    result = subprocess.run(
        ["node", "--input-type=module", "-e", script],
        cwd=PROJECT_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout.strip())


def test_bodmas_precedence_FR3():
    assert evaluate("2 + 3 * 4") == "14"
    assert evaluate("(2 + 3) * 4") == "20"


def test_left_to_right_associativity_FR3():
    assert evaluate("20 / 5 * 2") == "8"


def test_supported_operators_and_decimal_results_FR2_FR4():
    assert evaluate("12.5 + 3.5") == "16"
    assert evaluate("10 % 4") == "2"
    assert evaluate("10 - 3") == "7"


def test_division_by_zero_FR6_NFR1():
    assert evaluate("10 / 0") is None
    assert evaluate("10 / (0)") is None
    assert evaluate("10 / (-0)") is None


def test_modulo_by_zero_FR2_FR5_NFR1():
    assert evaluate("10 % 0") is None
    assert evaluate("10 % (0)") is None


def test_overflow_returns_invalid_result_FR4_FR5_NFR1():
    assert evaluate("1e309") is None
    large_operand = "9" * 400
    assert evaluate(f"{large_operand} * {large_operand}") is None
