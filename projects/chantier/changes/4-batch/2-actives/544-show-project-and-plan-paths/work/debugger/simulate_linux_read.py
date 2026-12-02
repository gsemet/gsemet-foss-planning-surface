"""Simulate the scenario's `read` normalisation (29a5794) on the Linux spelling of the CR's
STATUS.json `worktree` line, and on the proposed fix."""

import json
import re

root = "/tmp/cs-surface-board-abc/summary"
work, twin = f"{root}/proj", f"{root}/proj2"
line = f'"worktree": "{root}/proj.worktrees/batch-01-CR-101",'  # same text in both copies


def current(project: str, text: str) -> str:
    for form in sorted({project, json.dumps(project)[1:-1]}, key=len, reverse=True):
        text = text.replace(form, "<project>")
    return text


def fixed(text: str) -> str:
    return re.sub(r'"project_path": "[^"]*"', '"project_path": "<project>"', text)


print("current, proj :", current(work, line))
print("current, proj2:", current(twin, line))
print("current equal :", current(work, line) == current(twin, line))
idx = '"project_path": "%s",'
print("fixed equal   :", fixed(line) == fixed(line) and fixed(idx % work) == fixed(idx % twin))
