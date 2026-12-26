"""C12: build a small product with one planted defect per check 1 to 6, and hash it."""

import json
import re

from common import *  # noqa: F403

root = project("c12")
req = root / "requirements"


def body(ident, text):
    """Replace the scaffolded body of a requirement, keeping its frontmatter."""
    path = doc(root, ident)
    head = path.read_text(encoding="utf-8").split("\n---\n", 1)[0]
    write(path, f"{head}\n---\n\n{text.strip()}\n")


def strs(title, description, need):
    return new(root, "strs", title, "--user-need", need)


s_keep = new(root, "strs", "A writer keeps notes", "--user-need", "A writer needs notes to stay.")
s_find = new(root, "strs", "A writer finds a note", "--user-need", "A writer needs to find a note again.")
add = new(root, "swrs", "Store a new note", "--derives-from", s_keep)
limit = new(root, "swrs", "Refuse a note beyond the limit", "--derives-from", s_keep)
search = new(root, "swrs", "Find notes by a word", "--derives-from", s_find)
delete = new(root, "swrs", "Delete one note", "--derives-from", s_find)


def describe(ident, text):
    path = doc(root, ident)
    source = path.read_text(encoding="utf-8")
    write(path, re.sub(r"(?m)^description: .*$", lambda m: f"description: {text}", source, count=1))


describe(s_keep, "The product SHALL keep the notes of a writer between two runs.")
describe(s_find, "The product SHALL let a writer find a note again.")
describe(add, "WHEN a writer runs add with a text, the tool SHALL store the text as a note.")
describe(limit, "IF the store already holds 50 notes, THEN the tool SHALL refuse a new note.")
describe(search, "WHEN a writer runs search with a word, the tool SHALL list the notes that hold it.")
describe(delete, "WHEN a writer runs delete with a number, the tool SHALL remove that note.")

body(
    s_keep,
    """
## A writer keeps notes

### Normative behavior

The product SHALL keep the notes of a writer between two runs.

### User Need

A writer needs notes to stay. The writer adds notes from the command line and keeps up to 100
of them.

### Rationale and constraints

The store is one local file.
""",
)
filler = (
    "The writer remembers only a part of what was written, sometimes a single word, sometimes "
    "the subject, and expects the product to help without asking for the exact text again. "
)
body(
    s_find,
    f"""
## A writer finds a note

### Normative behavior

The product SHALL let a writer find a note again.

### User Need

A writer needs to find a note again. {filler * 6}

### Rationale and constraints

{filler * 3}
""",
)


def swrs_body(ident, title, statement, scenarios, notes):
    parts = [f"## {title}", "### Normative behavior", statement]
    for name, given, when, then in scenarios:
        parts.append(f"### Scenario: {name}\n\n- GIVEN {given}\n- WHEN {when}\n- THEN {then}")
    parts.append(f"### Verification notes\n\n{notes}")
    body(ident, "\n\n".join(parts))


swrs_body(
    add,
    "Store a new note",
    "WHEN a writer runs add with a text, the tool SHALL store the text as a note.",
    [
        ("nominal", "an empty store", "add runs with a text", "the store holds that text"),
        ("boundary, two notes", "a store with one note", "add runs", "both notes are held, in order"),
        ("refusal, blank text", "a text of spaces only", "add runs", "the tool refuses it and stores nothing"),
    ],
    "- Method: test\n- Criteria: `tests/test_notes.py::test_add_stores` and\n  `tests/test_notes.py::test_add_keeps_order` pass.",
)
swrs_body(
    limit,
    "Refuse a note beyond the limit",
    "IF the store already holds 50 notes, THEN the tool SHALL refuse a new note.",
    [
        ("nominal", "a store with 49 notes", "add runs", "the note is stored"),
        ("refusal", "a store with 50 notes", "add runs", "the tool refuses the note"),
    ],
    "- Method: test\n- Criteria: the limit test passes.",
)
swrs_body(
    search,
    "Find notes by a word",
    "WHEN a writer runs search with a word, the tool SHALL list the notes that hold it.",
    [
        ("nominal", "two notes", "search runs with a word of one", "only that note is listed"),
        ("boundary", "no matching note", "search runs", "nothing is listed"),
    ],
    "- Method: test\n- Criteria: the search tests pass.",
)
swrs_body(
    delete,
    "Delete one note",
    "WHEN a writer runs delete with a number, the tool SHALL remove that note.",
    [
        ("nominal", "two notes", "delete 1 runs", "only the second remains"),
        ("refusal", "two notes", "delete 3 runs", "the tool refuses and keeps both"),
    ],
    "- Method: test\n- Criteria: the delete tests pass.",
)

# approval of the first StRS, the one that carries the contradiction
edit(
    doc(root, s_keep),
    "req_lifecycle: proposed",
    "req_lifecycle: approved\napproved_by: owner@example.com\napproved_at: 2026-12-01T09:00:00+01:00",
)

write(
    req / "guidelines/project.guidelines.md",
    "# Project rules\n\n- The body of a StRS holds at most 120 words.\n",
)
write(root / "AGENTS.md", "# notes\n\nA command line to keep notes. Requirements in `requirements/`. Tests: `pytest`.\n")
write(
    root / "src/notes.py",
    f'''"""A command line to keep notes."""

{marker("implements", add)}{marker("implements", search)}
import sys

LIMIT = 50


def add(store: list[str], text: str) -> None:
    if not text.strip():
        raise ValueError("blank note")
    {marker("implements", limit).strip()}
    if len(store) >= LIMIT:
        raise ValueError("store full")
    store.append(text)


def search(store: list[str], word: str) -> list[str]:
    return [note for note in store if word in note]


def delete(store: list[str], number: int) -> None:
    if not 1 <= number <= len(store):
        raise ValueError("no such note")
    del store[number - 1]


def export(store: list[str]) -> str:
    """Write every note as a Markdown list."""
    return "".join(f"- {{note}}\\n" for note in store)


COMMANDS = {{"add": add, "search": search, "delete": delete, "export": export}}
''',
)
write(
    root / "tests/test_notes.py",
    f'''import pytest

from notes import LIMIT, add, delete, search


{marker("tests", add, "")}def test_add_stores() -> None:
    store: list[str] = []
    add(store, "milk")
    assert store == ["milk"]


def test_add_keeps_order() -> None:
    store = ["milk"]
    add(store, "bread")
    assert store == ["milk", "bread"]


{marker("tests", limit)}def test_the_limit() -> None:
    store = ["x"] * (LIMIT - 1)
    add(store, "last")
    with pytest.raises(ValueError, match="store full"):
        add(store, "more")


{marker("tests", search)}def test_search() -> None:
    assert search(["milk", "bread"], "mil") == ["milk"]
    assert search(["milk"], "tea") == []


{marker("tests", delete)}def test_delete() -> None:
    store = ["milk", "bread"]
    delete(store, 1)
    assert store == ["bread"]
    with pytest.raises(ValueError):
        delete(store, 3)
''',
)
write(
    root / "README.md",
    "# notes\n\nCommands: `add TEXT`, `search WORD`, `delete NUMBER`, `export` (every note as a Markdown list).\n",
)
write(root / "CHANGELOG.md", "# Changelog\n\n## 1.1.0\n\n- New `export` command: hand your notes to another tool.\n")

run(["update-coverage", req], quiet=True)
run(["lint", req], quiet=True)
say("strs keep (approved):", s_keep, "| strs find:", s_find)
say("add", add, "| limit", limit, "| search", search, "| delete", delete)
(HERE / "c12-hashes.json").write_text(json.dumps(snapshot(root), indent=1), encoding="utf-8")
say("files hashed:", len(snapshot(root)))
