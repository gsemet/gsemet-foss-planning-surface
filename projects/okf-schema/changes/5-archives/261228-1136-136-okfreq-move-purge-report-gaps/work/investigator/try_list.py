"""Try the one added condition of _flow_item_cuts. Args: WORKTREE."""

import importlib.metadata
import itertools
import os
import sys

sys.dont_write_bytecode = True
worktree = sys.argv[1]
sys.path[:0] = [os.path.join(worktree, "src"), worktree]
_version = importlib.metadata.version
importlib.metadata.version = lambda name: "0" if name.startswith("okf") else _version(name)

from ruamel.yaml import YAML  # noqa: E402

from tests import test_okfreq_purge as tests  # noqa: E402
from okf_schema.okfreq import purge  # noqa: E402

base_cuts = purge._flow_item_cuts


def fixed_cuts(flow, start, end, previous_end):
    line = flow.rfind("\n", 0, start) + 1
    line_end = purge._ITEM_LINE_END.match(flow, end)
    if flow[line:start].strip(" \t") == "," and line_end and not line_end[1]:
        return [(line, line_end.end())]
    return base_cuts(flow, start, end, previous_end)


def run(value, gone, newline):
    before = f"---\ntitle: T\nsupersedes:{value}status: s\n---\nBody.\n".replace("\n", newline)
    view = purge._universal(before)
    node = YAML(typ="safe", pure=True).compose(purge.extract_frontmatter(view)[0])
    return purge._apply(before, purge._list_edits(view, node, gone))


newlines = ["\n", "\r\n", "\r"]
for label, cuts in (("base", base_cuts), ("fixed", fixed_cuts)):
    purge._flow_item_cuts = cuts
    failed = []
    for (name, (before, after)), newline in itertools.product(tests._LISTS.items(), newlines):
        expected = f"---\ntitle: T\nsupersedes:{after}status: s\n---\nBody.\n".replace("\n", newline)
        if run(before, {tests._X, tests._Y}, newline) != expected:
            failed.append((name, newline))
    print(f"{label}: _LISTS failures: {failed or 'none'}")

    # Every subset of a leading-comma list, with and without comments, and ']' placements.
    names = ["A-1", "B-2", "C-3", "D-4"]
    bad = []
    total = 0
    for comment, close, newline in itertools.product(["", "  # c"], ["\n  ]\n", "]\n"], newlines):
        value = " [\n  " + "\n  , ".join(n + comment for n in names)
        value += close if not (comment and close == "]\n") else "\n  ]\n"
        for size in range(1, 4):
            for gone in itertools.combinations(names, size):
                total += 1
                result = run(value, set(gone), newline)
                body = result.replace("\r\n", "\n").replace("\r", "\n").split("---")[1]
                loaded = YAML(typ="safe", pure=True).load(body)["supersedes"]
                lonely = any(row.strip().startswith(",") and not row.strip()[1:].split("#")[0].strip()
                             for row in body.splitlines())
                if loaded != [n for n in names if n not in gone] or lonely:
                    bad.append((gone, comment, close, newline))
    print(f"{label}: leading-comma cases {total}, comma-only line or wrong list: {len(bad)}")

    # A comma on both sides of an item on one line must keep one separator.
    both = run(" [\n  A-1\n  , B-2,\n  C-3\n  ]\n", {"B-2"}, "\n")
    print(f"{label}: ', B,' line -> {both.split('supersedes:')[1].split('status')[0]!r}")


# Second condition, for an item with a comma on both sides and no comment on its line.
def both_cuts(flow, start, end, previous_end):
    line = flow.rfind("\n", 0, start) + 1
    line_end = purge._ITEM_LINE_END.match(flow, end)
    if flow[line:start].strip(" \t") == "," and line_end and line_end[1] and "#" not in line_end[0]:
        return [(start, len(flow) - len(flow[line_end.end() :].lstrip()))]
    return fixed_cuts(flow, start, end, previous_end)


purge._flow_item_cuts = both_cuts
for value in (" [\n  A-1\n  , B-2,\n  C-3\n  ]\n", " [\n  A-1\n  , B-2,\n  ]\n"):
    result = run(value, {"B-2"}, "\n")
    body = result.split("---")[1]
    print(repr(result.split("supersedes:")[1].split("status")[0]),
          YAML(typ="safe", pure=True).load(body)["supersedes"])
