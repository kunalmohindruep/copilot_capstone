import json
import subprocess
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
VALIDATOR_PATH = (PROJECT_ROOT / "src" / "calculator-validator.js").as_uri()


def validate(expression):
    script = (
        f'import {{ validateExpression }} from "{VALIDATOR_PATH}";'
        f'console.log(JSON.stringify(validateExpression({json.dumps(expression)})));'
    )
    result = subprocess.run(
        ["node", "--input-type=module", "-e", script],
        cwd=PROJECT_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout.strip())


def test_validator_accepts_supported_expression_FR2_NFR2_NFR3():
    assert validate("12.5 + (3 * 4) % 5").get("valid") is True


def test_validator_rejects_empty_input_FR5_NFR1_NFR2():
    assert validate("   ").get("message") == "Invalid Expression"
    assert validate("").get("valid") is False


def test_validator_rejects_malformed_brackets_FR5_NFR1_NFR2():
    for expression in ("(2 + 3", "2 + 3)", "(2 + (3 * 4)", "((2))"):
        if expression == "((2))":
            continue
        assert validate(expression).get("valid") is False


def test_validator_rejects_unsupported_characters_FR2_FR5_NFR1_NFR2():
    for expression in ("2 ^ 3", "2 ** 3", "two + 2", "2; 3"):
        assert validate(expression).get("valid") is False


def test_validator_rejects_invalid_decimal_literals_FR2_FR5_NFR1_NFR2():
    for expression in (".5", "1.", "1.2.3"):
        assert validate(expression).get("valid") is False


def test_validator_accepts_valid_decimal_literal_T007_FR2_FR4():
    assert validate("12.5").get("valid") is True
