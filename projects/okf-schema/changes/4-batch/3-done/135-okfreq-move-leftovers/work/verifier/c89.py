"""C8 (wrong value that would be copied is refused), C9 (merges that must keep working, as base)."""

import re

from lib import SCRATCH, fresh, git_init, ok, run, show


def bundle(name, wording_block=True, extra=""):
    folder = fresh(name)
    git_init(folder)
    ok(run("head", ["init", str(folder / "requirements")]))
    config = folder / "requirements" / "config.yml"
    text = config.read_text(encoding="utf-8")
    if not wording_block:
        text, count = re.subn(r"(?ms)^wording:\n(?:[ #].*\n|\n)*", "", text)
        assert count == 1
    config.write_text(text + extra, encoding="utf-8")
    return folder, config


def source(text):
    path = SCRATCH / "src.yml"
    path.write_text(text, encoding="utf-8")
    return path


folder, config = bundle("c8i")
print("init config has: wording block", bool(re.search(r"(?m)^wording:", config.read_text("utf-8"))),
      "| missing_markers key", bool(re.search(r"(?m)^missing_markers:", config.read_text("utf-8"))))

WRONG = {
    "wording rule": "custom: true\nwording: {no_such_rule: warning}\n",
    "wording level": "wording: {one_shall: {level: loud}}\n",
    "missing_markers": "custom: true\nmissing_markers: loud\n",
}
print("== C8")
for wording_block in (False, True):
    for name, text in WRONG.items():
        for command in ("config-merge", "import"):
            for side in ("head", "base"):
                folder, config = bundle("c8", wording_block)
                before = config.read_bytes()
                src = source(text)
                r = run(side, [command, str(src), "--path", str(folder)])
                unchanged = config.read_bytes() == before
                named = r.stderr.startswith(f"Error: {src}: ")
                print(f"{side} {command} [{name}] dest-wording-block={wording_block}: exit={r.returncode} "
                      f"config-identical={unchanged} names-source={named} lines={r.stderr.count(chr(10))} stdout={r.stdout!r}")
                if side == "head":
                    show("  head", r, 3)
                else:
                    after = run("base", ["validate", str(folder)])
                    last = after.stderr.splitlines()[-1:]
                    print(f"      then base validate: exit={after.returncode} {last}".replace(str(SCRATCH), "<v>")[:220])

print("== C9 head against base")
CASES = [
    ("wording block naming a destination tier only", False, "", "wording: {sections: {level: warning, tiers: {SwRS: [Statement]}}}\n"),
    ("wrong wording level conflicting with destination value", True, "", "wording: {one_shall: {level: loud}}\n"),
    ("wrong missing_markers conflicting with destination value", True, "missing_markers: warning\n", "missing_markers: loud\n"),
    ("unknown keys", True, "", "unknown_key: {kept: true}\nanother: [1, 2]\n"),
    ("valid missing_markers copied", True, "", "missing_markers: error\n"),
    ("valid wording level on a bundle without wording", False, "", "wording: {one_shall: {level: error}}\n"),
]
for command in ("config-merge", "import"):
    for label, wording_block, extra, text in CASES:
        outcomes = {}
        for side in ("head", "base"):
            folder, config = bundle("c9", wording_block, extra)
            before = config.read_bytes()
            r = run(side, [command, str(source(text)), "--path", str(folder)])
            outcomes[side] = (r.returncode, r.stdout, r.stderr, config.read_bytes())
        h, b = outcomes["head"], outcomes["base"]
        print(f"{command} [{label}]: head exit={h[0]} base exit={b[0]} same-stdout={h[1] == b[1]} "
              f"same-stderr={h[2] == b[2]} same-config={h[3] == b[3]} config-changed={h[3] != before} err={h[2].strip()!r}")
