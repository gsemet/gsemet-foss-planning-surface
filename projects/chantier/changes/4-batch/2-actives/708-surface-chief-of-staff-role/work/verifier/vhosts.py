"""The Verifier's check of C39 and C31's rows: the host rows at the base and at the head.
`python -I vhosts.py <worktree>`"""

import json
import subprocess
import sys

BASE, HEAD, ROLE = "f4767f4", "13d32ca", "chief-of-staff"
# the rows the spec says the role joins
JOINS = (
    "set-own-title list-sessions message-session session-link own-session-id run-watcher "
    "ask-questions message-limit compact reload-after-compact skills load-skill"
).split()
sys.stdout.reconfigure(encoding="utf-8")
worktree = sys.argv[1]


def show(rev: str, path: str) -> str:
    return subprocess.run(
        ["git", "-C", worktree, "show", f"{rev}:{path}"],
        capture_output=True,
        encoding="utf-8",
        check=True,
    ).stdout


def marks(row: dict) -> list[tuple[str, str]]:
    """(who the way is for, its mark); the row's own mark first."""
    out = [("row", str(row.get("mark")))]
    for way in row.get("ways") or []:
        keys = {k: v for k, v in way.items() if k not in ("means", "mark", "text", "way")}
        out.append((json.dumps(keys, sort_keys=True), str(way.get("mark"))))
    return out


for host in ("claude-code", "t3code", "copilot"):
    path = f"skills/chantier/references/hosts/{host}.json"
    base, head = (json.loads(show(rev, path))["rows"] for rev in (BASE, HEAD))
    proofs = show(HEAD, f"docs/proofs/{host}.md")
    print(f"== {host}: rows as {type(head).__name__}")

    def by_name(rows):
        if isinstance(rows, dict):
            return rows
        return {r.get("capability") or r.get("name"): r for r in rows}

    old, new = by_name(base), by_name(head)
    for name in JOINS:
        row = new.get(name)
        if row is None:
            print(f"  {name}: NO SUCH ROW")
            continue
        ways = row.get("ways") or []
        mine = [w for w in ways if ROLE in json.dumps(w)]
        in_roles = ROLE in json.dumps(row)
        state = "row untested" if row.get("mark") == "untested" else "row " + str(row.get("mark"))
        extra = f"; own way mark={[w.get('mark') for w in mine]}" if mine else ""
        print(f"  {name}: names role={in_roles}; {state}{extra}")
    print("  marks of the other roles, base against head:")
    changed = 0
    for name, row in old.items():
        now = new.get(name)
        before = [m for w, m in marks(row) if ROLE not in w]
        after = [m for w, m in marks(now or {}) if ROLE not in w]
        if before != after:
            changed += 1
            print(f"    {name}: {marks(row)} -> {marks(now or {})}")
    print(f"    rows with a changed mark: {changed} of {len(old)}; rows added: {set(new) - set(old)}")
    heading = ""
    said = []
    for line in proofs.splitlines():
        if line.startswith("#"):
            heading = line
        elif "Chief of Staff" in line or ROLE in line:
            said.append((heading, line))
    print(f"  proofs lines naming the role, by heading ({len({h for h, _ in said})} headings):")
    for h, line in said:
        print(f"    [{h}] {line[:230]}")
