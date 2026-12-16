"""Context of the chantier sessions in a window: the first call and the averages, per role.

Reads Claude Code transcripts (*.jsonl, found under the folder given, subagents' files included),
writes nothing, uses only the standard library. See README.md for the method.

    python context.py <transcripts folder> <from> <to>

<from> and <to> are UTC instants, ISO 8601 (2026-12-10T10:20:00Z); a call counts when its
timestamp is in [from, to].
"""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROLE_LINE = re.compile(r"^chantier ([a-z][a-z-]*) for ", re.M)
SHOWN = (
    ("cr-driver", "CR Driver"),
    ("verifier", "Verifier"),
    ("inspector", "Inspector"),
    ("coder", "Coder"),
)


def instant(text: str) -> datetime:
    value = datetime.fromisoformat(text.replace("Z", "+00:00"))
    return value if value.tzinfo else value.replace(tzinfo=timezone.utc)


def first_user_text(record: dict) -> str:
    content = (record.get("message") or {}).get("content")
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(
            part.get("text", "") for part in content if isinstance(part, dict) and part.get("type") == "text"
        )
    return ""


def read_session(path: Path, start: datetime, end: datetime) -> tuple[str | None, list[int]]:
    """The role named by the first user message, and the contexts of the calls in the window."""
    role: str | None = None
    seen_user = False
    seen_ids: set[str] = set()
    contexts: list[int] = []
    with path.open(encoding="utf-8", errors="replace") as stream:
        for line in stream:
            try:
                record = json.loads(line)
            except ValueError:
                continue
            if not isinstance(record, dict):
                continue
            message = record.get("message") if isinstance(record.get("message"), dict) else {}
            if record.get("type") == "user" and not seen_user:
                found = ROLE_LINE.search(first_user_text(record))
                if found:  # T3 Code puts a line of its own first: the first message that names a role
                    role, seen_user = found.group(1), True
                continue
            if record.get("type") != "assistant" or not str(message.get("model", "")).startswith("claude"):
                continue
            usage = message.get("usage") or {}
            when = record.get("timestamp")
            if not when or not (start <= instant(when) <= end):
                continue
            key = message.get("id")
            if key:
                if key in seen_ids:  # one message written several times counts once, at its first record
                    continue
                seen_ids.add(key)
            contexts.append(
                int(usage.get("input_tokens") or 0)
                + int(usage.get("cache_read_input_tokens") or 0)
                + int(usage.get("cache_creation_input_tokens") or 0)
            )
    return role, contexts


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__)
        return 2
    folder, start, end = Path(argv[0]), instant(argv[1]), instant(argv[2])
    sessions: dict[str, list[list[int]]] = {}
    for path in sorted(folder.rglob("*.jsonl")):
        if datetime.fromtimestamp(path.stat().st_mtime, timezone.utc) < start:
            continue  # last written before the window: no call in it
        role, contexts = read_session(path, start, end)
        if role and contexts:
            sessions.setdefault(role, []).append(contexts)
    print("| Role | Sessions | First call, average | Context, average per session | Context, average per call |")
    print("|---|---|---|---|---|")
    for role, label in SHOWN:
        mine = sessions.get(role, [])
        if not mine:
            print(f"| {label} | 0 | - | - | - |")
            continue
        first = sum(s[0] for s in mine) / len(mine)
        per_session = sum(sum(s) / len(s) for s in mine) / len(mine)
        calls = [c for s in mine for c in s]
        print(
            f"| {label} | {len(mine)} | {first:,.0f} | {per_session:,.0f} | {sum(calls) / len(calls):,.0f} |"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
