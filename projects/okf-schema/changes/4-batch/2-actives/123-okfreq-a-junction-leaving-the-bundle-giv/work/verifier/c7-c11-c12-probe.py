"""Verifier probe of CR-123 at c3f2234: C7, C11, C12 and the claims of the PR body.

Run: uv run --no-project --python 3.12 python -I <this file>
The package probed is the export of the head in ../scratch/verifier-src.
"""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import uuid
from pathlib import Path

WORK = Path(__file__).resolve().parent.parent
SRC = WORK / "scratch" / "verifier-src"
S = WORK / "scratch" / "verifier-probe"
WT = r"C:\Users\gaeta\Projets\okf-schema.worktrees\batch-03-CR-123"
HEAD = "c3f2234d94c20c545a8cb41a676c1ed05e808a7a"
PYS = ["3.12", "3.13"]
HIDDEN = "SwRS-default-099"
ENV = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "VIRTUAL_ENV")}
ENV["PYTHONUTF8"] = "1"
EXE = {}
PY = {}
FAILS = []


def say(*a):
    line = " ".join(str(x) for x in a)
    for root, tag in ((str(S), "<S>"), (str(Path.home()), "<home>")):
        for p in (root, root.replace("\\", "/"), root.replace("\\", "\\\\")):
            line = line.replace(p, tag)
    print(line, flush=True)


def check(cond, what):
    if not cond:
        FAILS.append(what)
        say("  FAIL:", what)
    return bool(cond)


def run(args, cwd):
    p = subprocess.run(args, cwd=str(cwd), env=ENV, capture_output=True, timeout=300)
    norm = lambda b: b.decode("utf-8", "replace").replace("\r\n", "\n")
    return p.returncode, norm(p.stdout), norm(p.stderr)


def provision(ver):
    code = (
        "import shutil,sys,okf_schema,hashlib,pathlib;"
        "d=pathlib.Path(okf_schema.__file__).parent;"
        "print(sys.version.split()[0]);print(shutil.which('okfreq'));print(sys.executable);"
        "[print(hashlib.sha256((d/n).read_bytes().replace(b'\\r\\n',b'\\n')).hexdigest()) "
        "for n in ('okfreq/core.py','okfreq/cli.py','_internal/utils.py')]"
    )
    rc, out, err = run(
        ["uvx", "--quiet", "--python", ver, "--from", str(SRC), "python", "-I", "-c", code], S
    )
    assert rc == 0, err
    pyv, exe, py, *hashes = out.splitlines()
    want = []
    for n in ("okfreq/core.py", "okfreq/cli.py", "_internal/utils.py"):
        blob = subprocess.run(
            ["git", "-C", WT, "show", f"{HEAD}:src/okf_schema/{n}"], capture_output=True, check=True
        ).stdout
        want.append(hashlib.sha256(blob.replace(b"\r\n", b"\n")).hexdigest())
    say(f"provision py={ver} interpreter={pyv} installed core/cli/utils == blobs of {HEAD[:7]}: {hashes == want}")
    check(hashes == want and pyv.startswith(ver + "."), f"provision {ver}")
    EXE[ver], PY[ver] = exe, py


def cli(ver, args, cwd):
    return run([EXE[ver], *args], cwd)


def junction(link, target):
    p = subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)], capture_output=True)
    assert p.returncode == 0, p.stderr
    assert os.path.isjunction(link)


def dirlink(link, target):
    os.symlink(target, link, target_is_directory=True)
    assert os.path.islink(link)


MAKE = {"junction": junction, "symlink": dirlink}


def unlink(link):
    if os.path.isjunction(link):
        os.rmdir(link)
    else:
        os.unlink(link)


def _rw(p):
    os.chmod(p, 0o700)


def wipe(path):
    """Remove a tree without ever following a link."""
    if not path.exists():
        return
    for e in os.scandir(path):
        p = Path(e.path)
        if os.path.islink(p) or os.path.isjunction(p):
            unlink(p)
        elif e.is_dir(follow_symlinks=False):
            wipe(p)
        else:
            _rw(p)
            p.unlink()
    path.rmdir()


def snapshot(root):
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
    t.mkdir()
    common = ["--project", "demo", "--path", "requirements"]
    for s in (
        ["init", "requirements"],
        ["new", "strs", "Export", "--description", "The tool SHALL export.", "--user-need", "Export.", *common],
        ["new", "swrs", "First", "--description", "The tool SHALL first.", "--derives-from", "StRS-default-001", "--lifecycle", "proposed", *common],
        ["new", "swrs", "Draft", "--description", "The tool SHALL draft.", "--derives-from", "StRS-default-001", *common],
        ["update-coverage", "requirements"],
        ["lint", "requirements"],
    ):
        rc, out, err = cli(ver, s, t)
        say(f"setup py={ver}: okfreq {' '.join(s[:3])} -> {rc}")
        assert rc == 0, out + err
    return t


def fresh(template):
    c = S / "c"
    wipe(c)
    shutil.copytree(template, c, symlinks=True)
    return c


def req_file(root, identifier):
    return next(
        p
        for p in (root / "tiers/swrs").rglob("*.md")
        if p.name not in ("index.md", "log.md") and f"id: {identifier}\n" in p.read_text(encoding="utf-8")
    )


def hidden_requirement(folder, root):
    text = req_file(root, "SwRS-default-002").read_text(encoding="utf-8").replace("SwRS-default-002", HIDDEN)
    lines = [f"uuid: {uuid.uuid4()}" if l.startswith("uuid:") else l for l in text.split("\n")]
    target = folder / f"{HIDDEN}.md"
    target.write_text("\n".join(lines), encoding="utf-8")
    return target


def message(root, path):
    tiers = str(root.resolve() / "tiers")
    return f"{tiers}: Concept path is outside the bundle: {path} (bundle: {tiers}). Copy the content into the bundle, or remove the link."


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


def args_of(argv, root):
    return [a.replace("{r}", str(root)) for a in argv]


def c7(ver, t):
    say(f"\n## C7 py={ver}: link leaving tiers/ and a requirement with no id")
    variants = {
        "validate": ["validate", "{r}"],
        "validate --json": ["validate", "{r}", "--json"],
        "lint": ["lint", "{r}"],
        "lint --check": ["lint", "{r}", "--check"],
        "lint --diff": ["lint", "{r}", "--diff"],
    }
    for kind, make in MAKE.items():
        for name, argv in variants.items():
            c = fresh(t)
            root = c / "requirements"
            f = req_file(root, "SwRS-default-002")
            text = f.read_text(encoding="utf-8")
            assert text.count("id: SwRS-default-002\n") >= 1
            f.write_text("".join(l for l in text.splitlines(True) if l != "id: SwRS-default-002\n"), encoding="utf-8")
            outside = c / "elsewhere"
            outside.mkdir()
            (outside / "notes.md").write_text("# Notes\n", encoding="utf-8")
            link = root / "tiers/swrs/ext"
            make(link, outside)
            msg = message(root, "swrs/ext")
            before = snapshot(c)
            rc, out, err = cli(ver, args_of(argv, root), c)
            with_ok = rc == 2 and err == f"Error: {msg}\n" and "requirement ID" not in out + err and before == snapshot(c)
            if name == "validate --json":
                with_ok = with_ok and json.loads(out) == {"errors": [msg], "warnings": [], "infos": [], "requirements": 0}
            else:
                with_ok = with_ok and out == ""
            check(with_ok, f"C7 {ver} {kind} {name} with link: {rc} {out!r} {err!r}")
            say(f"  {kind} [{name}] with link: exit={rc} refusal-alone={with_ok}")
            if name in ("validate", "lint"):
                say("    stderr:", err.strip())
            unlink(link)
            rc, out, err = cli(ver, args_of(argv, root), c)
            gone = rc == 1 and "missing or invalid requirement ID" in out + err and "outside the bundle" not in out + err
            check(gone, f"C7 {ver} {kind} {name} link removed: {rc} {out!r} {err!r}")
            say(f"  {kind} [{name}] link removed: exit={rc} says-missing-ID={gone}")
            if name in ("validate", "lint"):
                say("    output:", (out + err).strip()[:400])


def c11(ver, t):
    say(f"\n## C11 py={ver}: symbolic link to a file outside the bundle")
    variants = {**CMDS, "validate --json": ["validate", "{r}", "--json"]}
    for target_kind in ("valid requirement", "not UTF-8"):
        for name, argv in variants.items():
            c = fresh(t)
            root = c / "requirements"
            outside = c / "elsewhere"
            outside.mkdir()
            if target_kind == "not UTF-8":
                target = outside / f"{HIDDEN}.md"
                target.write_bytes(b"\xff\xfe\x00 not UTF-8")
            else:
                target = hidden_requirement(outside, root)
            link = root / "tiers/swrs" / f"{HIDDEN}.md"
            os.symlink(target, link)
            assert os.path.islink(link) and not link.is_dir()
            msg = message(root, f"swrs/{HIDDEN}.md")
            before = snapshot(c)
            rc, out, err = cli(ver, args_of(argv, root), c)
            ok = rc == 2 and err == f"Error: {msg}\n" and "Traceback" not in out + err and before == snapshot(c) and not list(S.rglob("dist"))
            if name == "validate --json":
                ok = ok and json.loads(out) == {"errors": [msg], "warnings": [], "infos": [], "requirements": 0}
            else:
                ok = ok and out == ""
            check(ok, f"C11 {ver} {target_kind} {name}: {rc} {out!r} {err!r}")
            say(f"  target={target_kind!r} [{name}]: exit={rc} exact-refusal-alone-nothing-written={ok}")
            if name in ("validate", "trace", "index"):
                say("    stderr:", err.strip())


API = r"""
import sys
from pathlib import Path
import okf_schema
from okf_schema._internal.utils import BundleBoundaryError
from okf_schema.okfreq.core import RequirementError, load_requirements, validate_requirements
root = Path(sys.argv[1])
print("is RequirementError subclass:", issubclass(BundleBoundaryError, RequirementError),
      "| is FileNotFoundError subclass:", issubclass(BundleBoundaryError, FileNotFoundError))
for fn in (load_requirements, validate_requirements):
    try:
        got = fn(root)
    except BundleBoundaryError as exc:
        print(fn.__name__, "raised", type(exc).__name__, str(exc).split(" (bundle:")[0])
    except BaseException as exc:
        print(fn.__name__, "RAISED OTHER", type(exc).__name__, exc)
    else:
        print(fn.__name__, "RETURNED", type(got).__name__, len(got))
"""


def c12(ver, t):
    say(f"\n## C12 py={ver}: the API with a directory link leaving tiers/")
    for kind in (None, "junction", "symlink"):
        c = fresh(t)
        root = c / "requirements"
        outside = c / "elsewhere"
        outside.mkdir()
        (outside / "notes.md").write_text("# Notes\n", encoding="utf-8")
        if kind:
            MAKE[kind](root / "tiers/swrs/ext", outside)
        rc, out, err = run([PY[ver], "-I", "-c", API, str(root)], c)
        say(f"  link={kind}: exit={rc}")
        for line in (out + err).strip().splitlines():
            say("    " + line)
        if kind:
            for fn in ("load_requirements", "validate_requirements"):
                check(
                    f"{fn} raised BundleBoundaryError Concept path is outside the bundle: swrs/ext" in out,
                    f"C12 {ver} {kind} {fn}: {out}{err}",
                )
        else:
            check("load_requirements RETURNED dict 3" in out and "validate_requirements RETURNED" in out, f"C12 control {ver}: {out}{err}")


def pr_claims(ver, t):
    say(f"\n## PR body claims py={ver}")
    c = fresh(t)
    root = c / "requirements"
    check(not (c / "dist").exists(), "dist/ exists before generate-report")
    rc, out, err = cli(ver, ["generate-report", str(root)], c)
    made = sorted(p.name for p in (c / "dist").glob("*")) if (c / "dist").exists() else []
    check(rc == 0 and len(made) == 3, f"generate-report creates dist/ on success {ver}: {rc} {made} {err}")
    say(f"  generate-report, no link, no dist/ before: exit={rc} dist/={made}")

    for where in ("swrs/.ext", ".hidden/ext"):
        c = fresh(t)
        root = c / "requirements"
        outside = c / "elsewhere"
        outside.mkdir()
        (outside / "notes.md").write_text("# Notes\n", encoding="utf-8")
        link = root / "tiers" / where
        link.parent.mkdir(exist_ok=True)
        junction(link, outside)
        rc, out, err = cli(ver, ["validate", str(root)], c)
        say(f"  dot-name junction tiers/{where} validate: exit={rc} refusal={'outside the bundle' in out + err} frontmatter-error={'mapping frontmatter' in out + err}")
        check("outside the bundle" not in out + err, f"dot limit {ver} {where}")

    c = fresh(t)
    root = c / "requirements"
    outside = c / "elsewhere"
    outside.mkdir()
    junction(root / "tiers/swrs/ext", outside)
    for name, argv in (
        ("lint --check --diff", ["lint", str(root), "--check", "--diff"]),
        ("archive without --yes", ["archive", "SwRS-default-001", "--path", str(root)]),
        ("retire without --yes", ["retire", "SwRS-default-002", "--path", str(root)]),
        ("supersede without --yes", ["supersede", "SwRS-default-001", "SwRS-default-002", "--path", str(root)]),
    ):
        rc, out, err = cli(ver, argv, c)
        say(f"  with junction, {name}: exit={rc} refusal={'outside the bundle' in out + err} last-line={(out + err).strip().splitlines()[-1]!r}")
        check("outside the bundle" not in out + err and rc != 0, f"command line error {ver} {name}")


def main():
    wipe(S)
    S.mkdir(parents=True)
    assert subprocess.run(["git", "init", "-q", str(S)]).returncode == 0
    for ver in PYS:
        provision(ver)
        t = build_template(ver)
        c7(ver, t)
        c11(ver, t)
        c12(ver, t)
        pr_claims(ver, t)
    wipe(S)
    say(f"\nFAILS: {len(FAILS)}")
    for f in FAILS:
        say(" -", f)


sys.stdout.reconfigure(encoding="utf-8")
main()
