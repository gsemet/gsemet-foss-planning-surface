# CR-706 one-off: the readers of old stored data in the CLI and web: python -I readers.py <worktree>
import sys
from pathlib import Path

src = Path(sys.argv[1]) / "skills/chantier/scripts/cli/src/chantier"


def edit(rel: str, old: str, new: str, count: int = 1) -> None:
    path = src / rel
    text = path.read_bytes().decode("utf-8")
    nl = "\r\n" if "\r\n" in text else "\n"
    old, new = old.replace("\n", nl), new.replace("\n", nl)
    assert text.count(old) == count, (rel, old, text.count(old))
    path.write_bytes(text.replace(old, new).encode("utf-8"))


edit(
    "core/records.py",
    "class EventRecord(Record):\n",
    '''# History: a record made before the rename names the steering role by its old id. It is read,
# never rewritten, and shown as the new one.
OLD_STEERING = "chief-of-staff"
STEERING_TYPES = ("site-manager", OLD_STEERING)


def shown_actor(actor: str) -> str:
    """An event's `actor` as shown."""
    return "site-manager" if actor == OLD_STEERING else actor


class EventRecord(Record):
''',
)
edit(
    "board/state.py",
    "        data = e.to_data()\n        out.append(",
    "        data = e.to_data()\n        data[\"actor\"] = shown_actor(e.actor)\n        out.append(",
)
edit("commands/facts.py", 'f"{e.t} {e.actor} {e.kind}"', 'f"{e.t} {shown_actor(e.actor)} {e.kind}"')
edit(
    "commands/cost/breakdown.py",
    'if r["agent"] == "main" and r.get("type") == "site-manager":',
    'if r["agent"] == "main" and r.get("type") in STEERING_TYPES:',
)
edit(
    "commands/cost/command.py",
    'mains = [r.get("type") == "site-manager" for r in rows if r["agent"] == "main"]',
    'mains = [r.get("type") in STEERING_TYPES for r in rows if r["agent"] == "main"]',
)
edit(
    "costs/sessions.py",
    'label = kind.replace("-", " ").capitalize()',
    "label = WHOSE.get(kind, kind.capitalize())",
)
edit(
    "clients/web/js/model/receipt.js",
    "// The steering session's name: the label up to its first comma.\n"
    "export const steeringName = (label) => String(label ?? '').split(',')[0];",
    "// The steering session's name: the label up to its first comma. A receipt written before the\n"
    "// rename holds the role's old name: it is shown under the new one, never rewritten.\n"
    "export const steeringName = (label) =>\n"
    "  String(label ?? '').split(',')[0].replace('Chief of Staff', 'Site Manager');",
)
