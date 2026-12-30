"""PreToolUse safety hook: block secrets and destructive commands (exit code 2 = deny)."""
import json
import re
import sys

RULES = {
    "possible secret": r"gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{40,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "destructive command": r"rm\s+-rf\s+[/~]|git\s+push\b[^\n]*(--force|\s-f\b)|git\s+reset\s+--hard",
}


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)


data = json.load(sys.stdin)
text = "\n".join(strings(data.get("tool_input", data.get("toolArgs", {}))))
for reason, pattern in RULES.items():
    if re.search(pattern, text):
        print(f"Blocked: {reason}", file=sys.stderr)
        sys.exit(2)
