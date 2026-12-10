"""Run the real CLI (subprocess) on a scratch batch: argv = <scratch dir> <cli src dir>."""

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

scratch, src = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
proj = scratch / "p"
assert not proj.exists(), proj
proj.mkdir(parents=True)
(scratch / "home").mkdir(exist_ok=True)

env = {
    k: v
    for k, v in os.environ.items()
    if not k.startswith(("CHANTIER_", "CLAUDE", "T3CODE", "COPILOT")) and k != "AI_AGENT"
}
env.update(
    PYTHONPATH=str(src),
    PYTHONUTF8="1",
    CHANTIER_HOST="claude",
    CLAUDE_CODE_ENTRYPOINT="claude-desktop",
    CHANTIER_CONFIG_HOME=str(scratch / "home"),
    HOME=str(scratch / "home"),
    USERPROFILE=str(scratch / "home"),
)


def git(*args):
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *args],
        cwd=proj, check=True, capture_output=True, env=env,
    )


def run(*args):
    r = subprocess.run(
        [sys.executable, "-c", "import sys; from chantier.cli import main; sys.exit(main())", *map(str, args)],
        cwd=proj, env=env, capture_output=True, text=True, encoding="utf-8",
    )
    return r.returncode, r.stdout.strip(), r.stderr.strip()


def ok(*args):
    code, out, err = run(*args)
    assert code == 0, (args, code, out, err)
    return out


git("init", "--quiet", "-b", "main", ".")
(proj / "README.md").write_text("demo\n")
(proj / "AGENTS.md").write_text("# Project instructions\n\nRun `just check`.\n")
git("add", ".")
git("commit", "--quiet", "-m", "init")
git("remote", "add", "origin", "git@gitlab.example.com:acme/demo.git")

where = subprocess.run(
    [sys.executable, "-c", "import chantier; print(chantier.__file__)"],
    env=env, cwd=proj, capture_output=True, text=True,
).stdout.strip()
print("cli source:", Path(where).parent.relative_to(src.parents[3]).as_posix(), "under", src.parents[3].name)

folders = []
for title in ("One", "Two"):
    out = ok("file", title)
    folder = proj / out.splitlines()[0].removeprefix("filed ").split(";")[0]
    (folder / "03-change-spec.md").write_text(f"# {title}\n\nDo it.\n", encoding="utf-8")
    folders.append(folder)
ok("open", *folders, "--default-branch", "main", "--slots", "2")
changes = proj / ".agents" / "changes"
rec = lambda: json.loads((changes / "4-batch" / "batch.json").read_text("utf-8"))
ok("foreman", "set", "local_foreman_t", "--epoch", "1")
cr = rec()["crs"][0]["id"]
take = ok("take", cr, "--epoch", "1")
print("setup:", take.splitlines()[0])
print("foreman_epoch:", rec().get("foreman_epoch"))
lease = str(rec()["crs"][0]["lease"]["n"])


def tree():
    h = hashlib.sha256()
    for p in sorted(changes.rglob("*")):
        if p.is_file() and not p.name.endswith(".lock"):
            h.update(p.relative_to(changes).as_posix().encode() + b"\0" + p.read_bytes())
    return h.hexdigest()[:12]


def counts():
    d = rec()
    return len(d["crs"][0].get("notes", [])), len(d.get("asks", []))


def show(*args, full=False):
    before, c0 = tree(), counts()
    code, out, err = run(*args)
    after, c1 = tree(), counts()
    text = (err or out).splitlines()
    body = text if full else text[:1]
    print(f"$ chantier {' '.join(map(str, args))}")
    print(
        f"  exit {code}; notes,asks {c0}->{c1}; planning folder "
        + ("unchanged" if before == after else "changed")
    )
    for line in body[-12:] if full else body:
        print("  | " + line[:200])
    if code == 2 and not full and len(text) > 1:
        print("  | " + text[-1][:200])


forms = [("note", cr, "a note"), ("log", cr), ("handoff", cr), ("asks",), ("asks", "an ask")]
print("\n== stale number (9, then 0)")
for f in forms:
    show(*f, "--epoch", 9)
    show(*f, "--epoch", 0)
print("\n== stale number before the command name")
for f in forms:
    show("--epoch", 9, *f)
show("handoff", cr, "--log", "--epoch", 9)
show("--epoch", 9, "handoff", cr, "--log")
print("\n== stale number with a live --lease (lease not renewed)")
for f in (("note", cr, "a note"), ("log", cr), ("handoff", cr)):
    show(*f, "--lease", lease, "--epoch", 9)
print("\n== right number")
for f in forms:
    show(*f, "--epoch", 1)
print("\n== right number before the command name")
for f in forms:
    show("--epoch", 1, *f)
print("\n== no number")
for f in forms:
    show(*f)
print("\n== right number with --lease; wrong lease with right number")
for f in (("note", cr, "a note"), ("log", cr), ("handoff", cr)):
    show(*f, "--lease", lease, "--epoch", 1)
    show(*f, "--lease", 7, "--epoch", 1)
print("\n== other written forms of note and asks, stale then right")
draft = proj / "draft.md"
draft.write_text("a drafted note\n", encoding="utf-8")
show("note", cr, "--draft", draft, "--epoch", 9, full=True)
show("asks", "--read", "A-1", "--epoch", 9)
show("asks", "--read", "A-1", "--epoch", 1)
print("\n== handoff --log folds to log and prints the CR's events")
show("handoff", cr, "--log", "--epoch", 1, full=True)
show("--epoch", 1, "handoff", cr, "--log", full=True)
print("\n== same output with and without the right number (read-only commands)")
for f in (("log", cr), ("handoff", cr), ("asks",)):
    a, b = run(*f), run(*f, "--epoch", 1)
    print(f"{' '.join(f)}: identical={a == b} exit={a[0]}")
print("\n== --help")
for name in ("note", "log", "handoff", "asks"):
    code, out, err = run(name, "--help")
    hits = [x.strip() for x in out.splitlines() if "--epoch" in x or "stale" in x]
    print(f"{name} --help exit {code}:")
    for x in hits:
        print("  | " + x)
