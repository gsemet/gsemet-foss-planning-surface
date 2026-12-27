"""C4: compare the test file at the base and at the head, top-level node by node.

usage: python c4.py <clone> <base> <head>
"""

from __future__ import annotations

import ast
import subprocess
import sys

PATH = "skills/chantier/scripts/cli/tests/test_board_web_commands.py"
TEST = "test_a_default_port_held_walks_to_the_first_free_port_above_it"


def nodes(clone: str, commit: str) -> dict[str, str]:
    text = subprocess.run(
        ["git", "-C", clone, "show", f"{commit}:{PATH}"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    ).stdout
    found = {}
    for node in ast.parse(text).body:
        name = getattr(node, "name", None) or ast.unparse(node)
        found[name] = ast.get_source_segment(text, node) + "".join(
            "@" + ast.get_source_segment(text, d) for d in getattr(node, "decorator_list", [])
        )
    return found


def main() -> None:
    clone, base, head = sys.argv[1:4]
    old, new = nodes(clone, base), nodes(clone, head)
    changed = sorted(k for k in old.keys() & new.keys() if old[k] != new[k])
    print("top-level nodes at base/head:", len(old), len(new))
    print("changed:", changed)
    print("added:", sorted(new.keys() - old.keys()))
    print("removed:", sorted(old.keys() - new.keys()))
    print(f"{TEST} (body and decorators) identical:", old[TEST] == new[TEST])
    print("module pytestmark:", any("pytestmark" in k for k in new))


if __name__ == "__main__":
    main()
