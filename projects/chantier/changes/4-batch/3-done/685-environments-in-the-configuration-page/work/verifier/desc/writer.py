"""Probe the list writer at the worktree's head: the description's claims about comments."""

import sys

sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[1] + "/skills/chantier/scripts/cli/src")

from chantier.playbook import edit_environments as ee  # noqa: E402

print("module:", ee.__file__.replace("\\", "/").split("/worktrees/")[-1].split("chantier.")[-1])


def change(text, edit):
    old, bad = ee.listed(text, "f")
    assert not bad, bad
    cut, held = ee.taken_out(text)
    value = [
        {"name": e.name, "slots": e.slots, "tags": list(e.tags), "about": e.about, "main": e.main}
        for e in old
    ]
    return ee.put_back(cut, held, old, {"value": edit(value)})


def show(title, text, edit):
    print(f"--- {title}\n{text}=> \n{change(text, edit)}")


show("empty list with a comment, first machine added", "environments: []  # none yet\n",
     lambda v: [{"name": "Rig", "slots": 1}])
two = "environments:\n  # head\n  - name: a\n    slots: 1  # in a\n  # above b\n  - name: b\n    slots: 2  # in b\n"
show("untouched", two, lambda v: v)
show("b changed", two, lambda v: [v[0], {**v[1], "slots": 5}])
show("b removed", two, lambda v: [v[0]])
show("a (first) removed", two, lambda v: [v[1]])
show("only entry removed", "environments:\n  # head\n  - name: a\n    slots: 1\n", lambda v: [])
