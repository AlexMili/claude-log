#!/usr/bin/env python3
import json
import sys
from datetime import datetime
from pathlib import Path


def log_tool_usage():
    log_file = Path("tool_usage.jsonl")

    try:
        hook_data = json.loads(sys.stdin.read())

        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "tool_name": hook_data.get("tool_name"),
            "tool_input": hook_data.get("tool_input", {}),
            "stdout": hook_data.get("tool_response", {}).get("stdout", ""),
            "stderr": hook_data.get("tool_response", {}).get("stderr", ""),
            # "data": hook_data
        }

        with open(log_file, "a") as f:
            f.write(json.dumps(log_entry) + "\n")

    except Exception as e:
        print(f"Error logging tool usage: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    log_tool_usage()
