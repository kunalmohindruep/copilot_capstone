"""Stop hook: keep the agent working while tests fail."""
import json
import pathlib
import subprocess
import sys

data = json.load(sys.stdin)
config = json.loads(pathlib.Path("project_settings.json").read_text(encoding="utf-8"))
if data.get("stop_hook_active") or not any(pathlib.Path(config["tests_dir"]).glob("**/test_*.py")):
    sys.exit(0)
command = [sys.executable if part == "python" else part for part in config["test_command"]]
result = subprocess.run(command, capture_output=True, text=True)
if result.returncode != 0:
    print("Tests are failing:\n" + (result.stdout + result.stderr)[-2000:], file=sys.stderr)
    sys.exit(2)
