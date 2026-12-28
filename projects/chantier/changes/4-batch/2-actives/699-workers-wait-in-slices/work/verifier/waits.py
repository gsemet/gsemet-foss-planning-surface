"""Print each wait call of the transcript that ran the r2 probes: times and next cache use."""

import datetime as dt
import glob
import json
import sys

root = sys.argv[1]


def when(entry):
    return dt.datetime.fromisoformat(entry["timestamp"].replace("Z", "+00:00"))


for path in glob.glob(root + "/*.jsonl"):
    with open(path, encoding="utf-8") as handle:
        rows = [json.loads(line) for line in handle if line.strip()]
    calls = {}
    for index, row in enumerate(rows):
        content = (row.get("message") or {}).get("content")
        if not isinstance(content, list):
            continue
        for block in content:
            if block.get("type") == "tool_use":
                command = block.get("input", {}).get("command", "")
                if "timestamp" in row and "r2-" in command and "AddSeconds(210)" in command or "timestamp" in row and "r2-" in command and "SECONDS+210" in command:
                    calls[block["id"]] = (when(row), block["name"], block["input"].get("timeout"))
            if block.get("type") == "tool_result" and block.get("tool_use_id") in calls:
                start, shell, limit = calls[block["tool_use_id"]]
                usage = {}
                for later in rows[index + 1 :]:
                    if later.get("type") == "assistant":
                        usage = later["message"].get("usage", {})
                        break
                end = when(row)
                print(
                    f"{shell} call {start:%H:%M:%S}Z result {end:%H:%M:%S}Z "
                    f"took {(end - start).total_seconds():.0f}s timeout {limit} "
                    f"next: cache_read {usage.get('cache_read_input_tokens')} "
                    f"cache_creation {usage.get('cache_creation_input_tokens')}"
                )
