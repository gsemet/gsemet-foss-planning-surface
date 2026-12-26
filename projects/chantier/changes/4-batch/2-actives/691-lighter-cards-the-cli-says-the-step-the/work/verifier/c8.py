"""C8: the shipped shape test's `differences` on the real parser, on altered copies of the table and
on a parser altered in memory. `base` as argument: the head's table against origin/main's parser."""

import argparse
import sys
from pathlib import Path

WT = Path(r"C:\Users\gaeta\Projets\chantier.worktrees\batch-37-CR-691")
sys.path.insert(0, str(WT / "skills/chantier/scripts/cli/tests"))
import test_cli_shape as shape  # noqa: E402

import chantier  # noqa: E402

print("parser from", Path(chantier.__file__).parents[5].name)
table = shape._lines(shape.TABLE)
found = shape._walk("", shape._parser())
print("table lines", len(table), "| parser commands", len(found))
print("real parser:", shape.differences(table, found))
if sys.argv[1:] == ["base"]:
    raise SystemExit


def alter(path: str, old: str, new: str, what: str) -> None:
    assert old in table[path], (path, old, table[path])
    copy = {**table, path: table[path].replace(old, new, 1)}
    print(f"table {what}: `{path}: {copy[path]}`\n   ->", shape.differences(copy, found))


print("-- push:", table["push"], "\n-- gate:", table["gate"], "\n-- note:", table["note"])
alter("gate", "--lease=", "--lease= --dry-run", "holds an option the parser lacks (removed)")
alter("note", " cr ", " ident ", "names an argument otherwise (renamed)")
alter("note", "--lease=", "--lease=", "unchanged (control)")
alter("msg", "--cr=!", "--cr=", "holds as optional what the parser requires (newly required)")


def parser_case(path: str, change, what: str) -> None:
    root = shape._parser()
    p = root
    for word in path.split():
        sub = next(a for a in p._actions if isinstance(a, argparse._SubParsersAction))
        p = sub.choices[word]
    change(p)
    print(f"parser {what} ({path}) ->", shape.differences(table, shape._walk("", root)))


def act(p, name):
    return next(a for a in p._actions if name in (a.option_strings or [a.dest]))


parser_case("note", lambda p: p._actions.remove(act(p, "--lease")), "loses --lease")
parser_case("note", lambda p: setattr(act(p, "cr"), "dest", "ident"), "renames argument cr")
parser_case("note", lambda p: setattr(act(p, "--lease"), "required", True), "requires --lease")
