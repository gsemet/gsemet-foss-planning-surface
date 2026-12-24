"""The Researcher card's commands and the start-researcher row, on the three hosts, head CLI."""

from __future__ import annotations

import sys

from probe import chantier, clean, new

sys.stdout.reconfigure(encoding="utf-8")
new("hosts")
ROWS = ("set-own-title", "ask-questions", "start-generic-agent", "start-study-reviewer",
        "stop-own-background-task", "start-researcher")
TOPICS = ("seat", "titles", "griller-offline", "session-shell", "reload")
for host in ("claude", "copilot", "t3code"):
    for row in ROWS:
        code, out = chantier("hosts", "head", host, "host", row)
        print(f"--- {host} host {row} [exit {code}] {len(out)} chars")
        if row == "start-researcher":
            print(clean(out).rstrip())
    for topic in TOPICS:
        code, out = chantier("hosts", "head", host, "help", topic)
        print(f"--- {host} help {topic} [exit {code}] {len(out)} chars")
code, out = chantier("hosts", "head", "claude", "help", "--for", "researcher")
print(f"--- help --for researcher [exit {code}]\n{clean(out).rstrip()}")
