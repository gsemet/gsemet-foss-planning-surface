"""Matrix probe of CR-123: the installed okfreq console script against real links."""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
S = HERE / "repo"
WT = "<worktree>"  # set to the CR worktree to run again
HEAD = "cfd4270c187122b2d277f2aceb880187cbf8ec21"
BASE = "5bfe42a"
PYS = ["3.12", "3.13"]
HIDDEN = "SwRS-default-099"
ENV = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "VIRTUAL_ENV")}
ENV["PYTHONUTF8"] = "1"
EXE = {}
FAILS = []


def say(*a):
    line = " ".join(str(x) for x in a)
    for p in (str(S), str(S).replace("\\", "/"), str(S).replace("\\", "\\\\")):
        line = line.replace(p, "<S>")
    home = str(Path.home())
    for p in (home, home.replace("\\", "/"), home.replace("\\", "\\\\")):
        line = line.replace(p, "<home>")
    print(line, flush=True)


def check(cond, what):
    if not cond:
        FAILS.append(what)
        say("  FAIL:", what)
    return cond


def run(args, cwd):
    p = subprocess.run(args, cwd=cwd, env=ENV, capture_output=True, timeout=120)
    norm = lambda b: b.decode("utf-8", "replace").replace("\r\n", "\n")
    return p.returncode, norm(p.stdout), norm(p.stderr)


def provision(ver, side):
    src = str(HERE / side)
    code = (
        "import shutil,sys,okf_schema,hashlib,pathlib;"
        "d=pathlib.Path(okf_schema.__file__).parent;"
        "print(sys.version.split()[0]);print(shutil.which('okfreq'));"
        "[print(hashlib.sha256((d/n).read_bytes().replace(b'\\r\\n',b'\\n')).hexdigest()) "
        "for n in ('okfreq/core.py','okfreq/cli.py','_internal/utils.py')]"
    )
    rc, out, err = run(
        ["uvx", "--quiet", "--python", ver, "--from", src, "python", "-I", "-c", code], str(HERE)
    )
    assert rc == 0, err
    pyv, exe, *hashes = out.split()
    sha = HEAD if side == "head" else BASE
    want = []
    for n in ("okfreq/core.py", "okfreq/cli.py", "_internal/utils.py"):
        blob = subprocess.run(
            ["git", "-C", WT, "show", f"{sha}:src/okf_schema/{n}"], capture_output=True, check=True
        ).stdout
        want.append(hashlib.sha256(blob.replace(b"\r\n", b"\n")).hexdigest())
    say(f"provision {side} py={ver} interpreter={pyv} installed core/cli/utils == blobs of {sha[:7]}: {hashes == want}")
    check(hashes == want and pyv.startswith(ver + "."), f"provision {side} {ver}")
    EXE[(ver, side)] = exe


def cli(ver, args, cwd, side="head"):
    return run([EXE[(ver, side)], *args], str(cwd))


def wipe(path):
    if path.exists():
        shutil.rmtree(path)


def junction(link, target):
    p = subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)], capture_output=True)
    assert p.returncode == 0, p.stderr
    assert os.path.isjunction(link)


def symlink(link, target):
    os.symlink(target, link, target_is_directory=True)
    assert os.path.islink(link)


MAKE = {"junction": junction, "symlink": symlink}


def snapshot(root):
    """Every entry below root, links recorded and never followed."""
    out = {}

    def walk(d):
        for e in os.scandir(d):
            p = Path(e.path)
            rel = p.relative_to(root).as_posix()
            if os.path.islink(p) or os.path.isjunction(p):
                out[rel] = ("link", os.readlink(p))
            elif e.is_dir(follow_symlinks=False):
                out[rel] = ("dir",)
                walk(p)
            else:
                out[rel] = ("file", hashlib.sha256(p.read_bytes()).hexdigest(), os.stat(p).st_mtime_ns)

    walk(root)
    return out


def build_template(ver):
    t = S / f"t{ver[-2:]}"
    wipe(t)
    t.mkdir(parents=True)
    common = ["--project", "demo", "--path", "requirements"]
    steps = [
        ["init", "requirements"],
        ["new", "strs", "Export", "--description", "The tool SHALL export.", "--user-need", "Export.", *common],
        ["new", "swrs", "First", "--description", "The tool SHALL first.", "--derives-from", "StRS-default-001", "--lifecycle", "proposed", *common],
        ["new", "swrs", "Draft", "--description", "The tool SHALL draft.", "--derives-from", "StRS-default-001", *common],
        ["update-coverage", "requirements"],
        ["lint", "requirements"],
    ]
    for s in steps:
        rc, out, err = cli(ver, s, t)
        say(f"setup py={ver}: okfreq {' '.join(s[:3])} -> {rc}")
        assert rc == 0, out + err
    return t


def make_outside(folder, template):
    folder.mkdir()
    (folder / "notes.md").write_text("# Notes\n", encoding="utf-8")
    (folder / "binary.md").write_bytes(b"\xff\xfe\x00 not UTF-8")
    src = next(p for p in (template / "requirements/tiers/swrs").rglob("*.md") if "SwRS-default-002" in p.read_text(encoding="utf-8") and p.name != "index.md" and p.name != "log.md")
    text = src.read_text(encoding="utf-8").replace("SwRS-default-002", HIDDEN)
    lines = [f"uuid: {uuid.uuid4()}" if line.startswith("uuid:") else line for line in text.split("\n")]
    (folder / f"{HIDDEN}.md").write_text("\n".join(lines), encoding="utf-8")


def fresh(template):
    c = S / "c"
    wipe(c)
    shutil.copytree(template, c, symlinks=True)
    return c


NEW = ["--description", "The tool SHALL second.", "--project", "demo"]
CMDS = {
    "validate": ["validate", "{r}"],
    "lint": ["lint", "{r}"],
    "index": ["index", "{r}"],
    "search": ["search", "tool", "{r}"],
    "trace": ["trace", "{r}"],
    "status": ["status", "{r}"],
    "graph": ["graph", "{r}"],
    "update-coverage": ["update-coverage", "{r}"],
    "generate-report": ["generate-report", "{r}"],
    "new strs": ["new", "strs", "Second", *NEW, "--path", "{r}"],
    "new swrs": ["new", "swrs", "Second", *NEW, "--derives-from", "StRS-default-001", "--path", "{r}"],
    "archive": ["archive", "SwRS-default-001", "--path", "{r}", "--yes"],
    "retire": ["retire", "SwRS-default-002", "--path", "{r}", "--yes"],
    "supersede": ["supersede", "SwRS-default-001", "SwRS-default-002", "--path", "{r}", "--yes"],
}
EXTRA = {
    "validate --json": ["validate", "{r}", "--json"],
    "lint --check": ["lint", "{r}", "--check"],
    "lint --diff": ["lint", "{r}", "--diff"],
}


def args_of(name, root):
    return [a.replace("{r}", str(root)) for a in {**CMDS, **EXTRA}[name]]


def message(root, path):
    tiers = str(root.resolve() / "tiers")
    return f"{tiers}: Concept path is outside the bundle: {path} (bundle: {tiers}). Copy the content into the bundle, or remove the link."


def refusal_cell(ver, template, kind, where):
    path = "swrs/ext" if where == "ext" else "_schema"
    say(f"\n## cell py={ver} {kind} at tiers/{path}")
    ok = 0
    names = [*CMDS, *EXTRA]
    for name in names:
        c = fresh(template)
        root = c / "requirements"
        outside = c / "elsewhere"
        if where == "ext":
            make_outside(outside, template)
        else:
            shutil.move(root / "tiers/_schema", outside)
        MAKE[kind](root / "tiers" / path, outside)
        before = snapshot(c)
        rc, out, err = cli(ver, args_of(name, root), c)
        after = snapshot(c)
        msg = message(root, path)
        n = len(FAILS)
        tag = f"{ver} {kind} {path} [{name}]"
        check(rc == 2, f"{tag}: exit {rc}")
        check(err == f"Error: {msg}\n", f"{tag}: stderr {err!r}")
        if name == "validate --json":
            try:
                got = json.loads(out)
            except ValueError:
                got = out
            check(got == {"errors": [msg], "warnings": [], "infos": [], "requirements": 0}, f"{tag}: json {out!r}")
        else:
            check(out == "", f"{tag}: stdout {out!r}")
        both = out + err
        check("Traceback" not in both, f"{tag}: traceback")
        check(HIDDEN not in both, f"{tag}: hidden ID in output")
        check("mapping frontmatter" not in both, f"{tag}: frontmatter error")
        check(before == after, f"{tag}: files changed {sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))}")
        check(not list(S.rglob("dist")), f"{tag}: dist/ exists")
        good = len(FAILS) == n
        ok += good
        say(f"  {name}: exit={rc} exact-stderr={err == f'Error: {msg}' + chr(10)} stdout-bytes={len(out)} unchanged={before == after} dist={bool(list(S.rglob('dist')))} {'ok' if good else 'FAIL'} ({len(before)} entries compared)")
        if name in ("validate", "validate --json"):
            say("    stderr:", err.strip())
            if out:
                say("    stdout:", out.strip())
    say(f"cell result py={ver} {kind} tiers/{path}: {ok}/{len(names)} commands ok")


def main():
    for ver in PYS:
        provision(ver, "head")
        provision(ver, "base")
    for ver in PYS:
        t = build_template(ver)

        say(f"\n## control py={ver}: no link, same command lines")
        res = []
        for name in [*CMDS, *EXTRA]:
            c = fresh(t)
            rc, out, err = cli(ver, args_of(name, c / "requirements"), c)
            check(rc == 0, f"control {ver} [{name}] exit {rc} {out}{err}")
            res.append(f"{name}={rc}")
        say("  " + ", ".join(res))

        say(f"\n## control py={ver}: the outside requirement is loadable when inside the bundle")
        c = fresh(t)
        make_outside(c / "elsewhere", t)
        shutil.copy(c / "elsewhere" / f"{HIDDEN}.md", c / "requirements/tiers/swrs" / f"{HIDDEN}.md")
        rc, out, err = cli(ver, ["index", str(c / "requirements")], c)
        say(f"  index -> {rc}: {out.split()} {err.strip()}")
        check(rc == 0 and HIDDEN in out, f"control hidden loadable {ver}")

        say(f"\n## control py={ver}: build of {BASE} with the junction (the old fault)")
        c = fresh(t)
        make_outside(c / "elsewhere", t)
        junction(c / "requirements/tiers/swrs/ext", c / "elsewhere")
        rc, out, err = cli(ver, ["validate", str(c / "requirements")], c, "base")
        say(f"  validate -> {rc}: {(out + err).strip()[-300:]}")
        check(rc == 1, f"base control {ver} exit {rc}")

        for kind in MAKE:
            refusal_cell(ver, t, kind, "ext")
        refusal_cell(ver, t, "junction", "schema")

        say(f"\n## C8 py={ver}: link inside tiers/ to inside tiers/, {BASE} against head")
        for kind in MAKE:
            for target in ("swrs", "spare"):
                for name in ("validate", "index", "trace"):
                    got = {}
                    for side in ("base", "head"):
                        c = fresh(t)
                        tiers = c / "requirements/tiers"
                        (tiers / "spare").mkdir(exist_ok=True)
                        MAKE[kind](tiers / "alias", tiers / target)
                        before = snapshot(c)
                        r = cli(ver, args_of(name, c / "requirements"), c, side)
                        a = snapshot(c)
                        changed = sorted(k for k in before.keys() | a.keys() if before.get(k) != a.get(k))
                        got[side] = (*r, tuple(changed))
                    same = got["base"] == got["head"]
                    check(same, f"C8 {ver} {kind} alias->{target} {name}: {got}")
                    rc, out, err, changed = got["head"]
                    say(f"  {kind} alias->{target} {name}: base exit={got['base'][0]} head exit={rc} identical stdout+stderr+changes={same} changed={list(changed)} head-output={(out + err).split()[:8]}")

        say(f"\n## C9 py={ver}: bundle root or tiers/ reached through a junction")
        for linked in ("requirements", "requirements/tiers"):
            res = []
            for name in [*CMDS, *EXTRA]:
                c = fresh(t)
                shutil.move(c / linked, c / "moved")
                junction(c / linked, c / "moved")
                rc, out, err = cli(ver, args_of(name, c / "requirements"), c)
                check(rc == 0, f"C9 {ver} {linked} [{name}] exit {rc} {out}{err}")
                check("outside the bundle" not in out + err, f"C9 {ver} {linked} [{name}] refusal")
                res.append(f"{name}={rc}")
            say(f"  junction at {linked}: " + ", ".join(res))

    say(f"\nFAILS: {len(FAILS)}")
    for f in FAILS:
        say(" -", f)


sys.stdout.reconfigure(encoding="utf-8")
main()
