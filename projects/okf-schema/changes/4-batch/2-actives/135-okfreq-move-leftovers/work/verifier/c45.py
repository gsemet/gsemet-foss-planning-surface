"""C4 (no config.yml: every command), C5 (index, search, graph as on the base)."""

import shutil

from lib import SCRATCH, fresh, git_init, project, requirement_file, run, show, tree

source = SCRATCH / "source.yml"
source.write_text("producer: demo\n", encoding="utf-8")
moves = SCRATCH / "moves.yml"
moves.write_text("SwRS-default-001: export\n", encoding="utf-8")
new = ["--description", "D", "--project", "p"]
out = fresh("c4-out")

# (arguments before the folder)
COMMANDS = [
    ["validate"], ["validate", "--json"], ["lint"], ["lint", "--check"], ["trace"], ["trace", "--json"],
    ["status"], ["scope"], ["update-coverage"], ["update-coverage", "--check"],
    ["generate-report"],
    ["generate-report", "--output-json", str(out / "r.json"), "--output-summary-md", str(out / "r.md")],
    ["generate-report", "--html-single", str(out / "r.html"), "--html-site", str(out / "site"),
     "--html-chunks", str(out / "chunks")],
    ["move", "SwRS-default-001", "--scope", "export", "--path"],
    ["move", "SwRS-default-001", "--scope", "export", "--yes", "--path"],
    ["move", "--from", str(moves), "--path"],
    ["purge", "--path"], ["purge", "--yes", "--path"], ["purge", "--scope", "default", "--path"],
    ["new", "strs", "T", *new, "--user-need", "n", "--path"],
    ["new", "swrs", "T", *new, "--path"],
    ["config-merge", str(source), "--path"], ["import", str(source), "--path"],
]


def line(folder):
    return (f"Error: no config.yml in {folder.resolve()}, nor in its requirements, "
            ".agents/requirements or .github/requirements folder\n")


folder = fresh("c4")
git_init(folder)
print("== C4 empty folder (git repository without a bundle), head")
for command in COMMANDS:
    r = run("head", [*command, str(folder)])
    exact = r.stderr == line(folder)
    label = " ".join(command).replace(str(SCRATCH), "<v>")
    print(f"exit={r.returncode} stdout={r.stdout!r} one-line-exact={exact} "
          f"tree={sorted(tree(folder))} out={sorted(tree(out))} :: {label}")
    if not exact or r.returncode != 1 or r.stdout:
        show(label, r)
show("sample: validate", run("head", ["validate", str(folder)]))
print("-- relative: cwd = folder, no path argument")
for command in (["validate"], ["status"], ["move", "SwRS-default-001", "--scope", "export"], ["purge"]):
    r = run("head", command, cwd=folder)
    print(f"exit={r.returncode} exact={r.stderr == line(folder)} stdout={r.stdout!r} :: {' '.join(command)}")
print("-- same commands on the base: last line")
for command in COMMANDS:
    r = run("base", [*command, str(folder)])
    lines = r.stderr.splitlines()
    label = " ".join(command).replace(str(SCRATCH), "<v>")
    print(f"base exit={r.returncode} traceback={'Traceback (most recent call last):' in lines} :: {label}")

print("== C4 other shapes: empty requirements/ folder given, a .agents layout, a file as path")
(folder / "requirements").mkdir()
for command in (["validate"], ["new", "swrs", "T", *new, "--path"]):
    r = run("head", [*command, str(folder / "requirements")])
    print(f"exit={r.returncode} exact={r.stderr == line(folder / 'requirements')} :: {command[0]} requirements/")
for command in (["validate"], ["trace"], ["index"]):
    r = run("head", [*command, str(source)])
    show(f"head {command[0]} on a file", r, 4)
    r = run("base", [*command, str(source)])
    show(f"base {command[0]} on a file", r, 3)

print("== C4 archive / retire / supersede on an existing requirement without config.yml")
LIFE = [
    ["archive", "SwRS-default-001", "--yes"], ["archive", "SwRS-default-001"],
    ["retire", "SwRS-default-002", "--yes"], ["supersede", "SwRS-default-001", "SwRS-default-002", "--yes"],
]
made = project("c4-life")
(made / "requirements" / "config.yml").unlink()
before = tree(made)
for command in LIFE:
    for side in ("head", "base"):
        r = run(side, [*command, "--path", str(made / "requirements")])
        if side == "head":
            print(f"head exit={r.returncode} stdout={r.stdout!r} exact={r.stderr == line(made / 'requirements')} "
                  f"unchanged={tree(made) == before} :: {' '.join(command)}")
            if r.stderr != line(made / "requirements"):
                show("  got", r)
        else:
            show(f"base {' '.join(command)}", r, 3)
    assert tree(made) == before or print("base changed files", command)
for command in (["archive", "SwRS-default-999", "--yes"],):
    show("head unknown ID", run("head", [*command, "--path", str(made / "requirements")]))

print("-- .agents/requirements layout, project folder given")
made = project("c4-agents")
(made / ".agents").mkdir()
shutil.move(made / "requirements", made / ".agents" / "requirements")
(made / ".agents" / "requirements" / "config.yml").unlink()
before = tree(made)
for command in LIFE:
    r = run("head", [*command, "--path", str(made)])
    print(f"exit={r.returncode} stdout={r.stdout!r} exact={r.stderr == line(made)} "
          f"unchanged={tree(made) == before} :: {' '.join(command)}")
    if r.stderr != line(made):
        show("  got", r)

print("== C5 index, search, graph: head against base")
empty = fresh("c5")
git_init(empty)
made = project("c5-noconfig")
(made / "requirements" / "config.yml").unlink()
for folder_, label in ((empty, "empty folder"), (made / "requirements", "bundle without config.yml")):
    for command in (["index"], ["search", "export"], ["graph"]):
        h = run("head", [*command, str(folder_)])
        b = run("base", [*command, str(folder_)])
        same = (h.returncode, h.stdout, h.stderr) == (b.returncode, b.stdout, b.stderr)
        print(f"{label}: {' '.join(command)} head exit={h.returncode} base exit={b.returncode} "
              f"identical={same} out-bytes={len(h.stdout)} err={h.stderr!r}")
