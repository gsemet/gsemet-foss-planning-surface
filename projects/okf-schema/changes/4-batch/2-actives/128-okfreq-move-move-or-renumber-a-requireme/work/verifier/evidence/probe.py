"""Verifier probe of `okfreq move` through the real CLI, on disposable projects."""

import difflib
import json
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

V = Path(__file__).resolve().parent
W = Path("<worktree>")
EXE = str(W / ".venv/Scripts/okfreq.exe")
PY = str(W / ".venv/Scripts/python.exe")
TMP = V / "tmp"
ENV = dict(os.environ, TEMP=str(TMP), TMP=str(TMP), PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")


def clean(text):
    for form in (str(V), V.as_posix(), str(V).replace("\\", "\\\\")):
        text = text.replace(form, "<scratch>")
    for form in (str(W), W.as_posix()):
        text = text.replace(form, "<worktree>")
    for form in (str(Path.home()), Path.home().as_posix()):
        text = text.replace(form, "<home>")
    return text


def say(text=""):
    print(clean(str(text)))


def run(cwd, *args, show=True, exe=EXE):
    done = subprocess.run([exe, *args], cwd=cwd, env=ENV, capture_output=True)
    out = done.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
    err = done.stderr.decode("utf-8", "replace").replace("\r\n", "\n")
    if show:
        say(f"$ okfreq {' '.join(args)}   -> exit {done.returncode}")
        if out:
            say(out.rstrip("\n"))
        if err:
            say("[stderr] " + err.rstrip("\n").replace("\n", "\n[stderr] "))
    return done.returncode, out, err


def snap(project):
    return {
        p.relative_to(project).as_posix(): (p.read_bytes() if p.is_file() else None)
        for p in sorted(project.rglob("*"))
        if ".git" not in p.relative_to(project).parts
    }


def changed(before, after):
    return sorted(n for n in {*before, *after} if before.get(n, b"-absent-") != after.get(n, b"-absent-"))


def leftovers():
    return sorted(p.name for p in TMP.glob("okfreq-move-*"))


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def sub(path, old, new, count=1):
    data = path.read_bytes()
    assert old.encode() in data, (path.name, old)
    path.write_bytes(data.replace(old.encode(), new.encode(), count))


CORE, EXPORT = "SwRS-DEMO-CORE", "SwRS-DEMO-EXPORT"
STRS = "StRS-DEMO-CORE-001"
CONFIG_SCOPES = """scopes:
  core: # the first scope
    folder: core
    id_token: DEMO-CORE
    owner_email: alice@example.org
    source_dirs: [src]
    test_dirs: [tests]
  export:
    folder: export
    id_token: DEMO-EXPORT
    owner_email: bob@example.org
    source_dirs: [src]
    test_dirs: [tests]
"""


def build(project):
    req = project / "requirements"
    cfg = req / "config.yml"
    text = cfg.read_text(encoding="utf-8")
    text = text[: text.index("scopes:\n")] + CONFIG_SCOPES
    text = text.replace("approval_lock: false", "approval_lock: true")
    text = text.replace("retired_ids: []", "# Retired IDs are never reused.\nretired_ids: []")
    write(cfg, text)

    def new(tier, title, scope, *extra):
        args = ["new", tier, title, "--description", f"The tool SHALL {title.lower()}.",
                "--project", "DEMO", "--scope", scope, "--path", "requirements", *extra]
        code, out, err = run(project, *args, show=False)
        assert code == 0, (out, err)

    new("strs", "Export data", "core", "--user-need", "Rows leave the tool.")
    new("swrs", "Export rows", "core", "--derives-from", STRS)
    new("swrs", "Count rows", "core", "--derives-from", STRS)
    new("swrs", "Old way", "core", "--derives-from", STRS)
    new("swrs", "Send rows", "export", "--derives-from", STRS)
    files = {p.stem: p for p in (req / "tiers").rglob("*.md") if p.stem.startswith(("SwRS", "StRS"))}
    approval = "req_lifecycle: approved\napproved_by: alice@example.org\napproved_at: '2026-01-02T09:00:00+01:00'"
    for name in (f"{CORE}-001", f"{CORE}-002"):
        sub(files[name], "req_lifecycle: draft", approval)
        sub(files[name], "status: draft", "status: stable")
    one, two, three = files[f"{CORE}-001"], files[f"{CORE}-002"], files[f"{CORE}-003"]
    sub(one, "req_lifecycle: approved", "x-team: blue # the team\nreq_lifecycle: approved")
    one.write_bytes(one.read_bytes() + (
        f"\nSee [me]({CORE}-001.md), [count]({CORE}-002.md) and `{CORE}-001#S2`.\n"
        f"Longer {CORE}-0010, web https://example.org/{CORE}-001.\n"
    ).encode())
    two.write_bytes(two.read_bytes() + (
        f"\nIt counts the rows of {CORE}-001, see [it](/swrs/core/{CORE}-001.md).\n"
    ).encode())
    sub(three, "req_lifecycle: draft", f"superseded_by: {CORE}-002.md\nreq_lifecycle: superseded")
    sub(three, "status: draft", "status: stable")
    write(project / "src/export.py",
          f'"""Docstring naming {CORE}-001."""\r\n# @implements_req {CORE}-001\r\ndef export():\r\n    pass\r\n')
    write(project / "tests/test_export.py",
          f"# @tests_req {CORE}-001\n# @tests_req {CORE}-001#S1\n# @tests_req {CORE}-001#S1\n"
          f"# @accepts_req {CORE}-001#S2\n# @tests_req {CORE}-002, {CORE}-001\n")
    write(project / "docs/export.md", f"# Export\n\nSee {CORE}-001.\n")
    write(project / "tool.sh", f"echo {CORE}-001\n")
    write(project / ".gitignore", "ignored/\n")
    write(project / "ignored/note.md", f"{CORE}-001\n")
    log = req / "tiers/log.md"
    log.write_bytes(log.read_bytes() + f"\n## 2026-01-01\n\n- Added [{CORE}-001](swrs/core/{CORE}-001.md).\n".encode())
    for args in (["update-coverage", "requirements"], ["lint", "requirements"]):
        code, out, err = run(project, *args, show=False)
        assert code == 0, (args, out, err)


def commit(project):
    for args in (["add", "-A"], ["-c", "user.name=v", "-c", "user.email=v@example.org", "commit", "-qm", "x"]):
        subprocess.run(["git", "-C", str(project), "-c", "core.autocrlf=false", *args], check=True, capture_output=True)


def git(project, *args):
    return subprocess.run(["git", "-C", str(project), *args], capture_output=True, check=True).stdout.decode("utf-8", "replace")


demo = V / "demo"
build(demo)
commit(demo)
req = demo / "requirements"
OLD = req / f"tiers/swrs/core/{CORE}-001.md"

say("=== C1 preview")
before = snap(demo)
run(demo, "move", f"{CORE}-001", "--scope", "export", "--path", "requirements")
say(f"project changed by the preview: {changed(before, snap(demo))}; git status: {git(demo, 'status', '--porcelain')!r}; temp: {leftovers()}")

say("=== baseline checks")
run(demo, "validate", "requirements")
_, trace_before, _ = run(demo, "trace", "requirements", "--json", show=False)
write(V / "trace-before.json", trace_before)
old_text = OLD.read_text(encoding="utf-8")
log_before = (req / "tiers/log.md").read_bytes()
cfg_before = (req / "config.yml").read_text(encoding="utf-8")

say("=== C2 C3 C9 C10 apply")
run(demo, "move", f"{CORE}-001", "--scope", "export", "--path", "requirements", "--yes")
say(f"temp after success: {leftovers()}")
say(git(demo, "status", "--porcelain", "--untracked-files=all"))
NEW = req / f"tiers/swrs/export/{EXPORT}-002.md"
say(f"old file exists: {OLD.exists()}; new file exists: {NEW.exists()}")
say("--- moved file, old -> new")
say("\n".join(difflib.unified_diff(old_text.splitlines(), NEW.read_text(encoding="utf-8").splitlines(), "old", "new", n=1, lineterm="")))
say("--- other diffs")
say(git(demo, "diff", "--no-color", "-U1", "--", "requirements/config.yml", f"requirements/tiers/swrs/core/{CORE}-002.md",
        f"requirements/tiers/swrs/core/{CORE}-003.md", "requirements/tiers/strs", "src", "tests"))
log_after = (req / "tiers/log.md").read_bytes()
it = iter(log_after.splitlines(keepends=True))
say(f"C10 every former log line kept in order, byte for byte: {all(line in it for line in log_before.splitlines(keepends=True))}")
say(log_after.decode())
mapping = sorted((req / "mappings").iterdir())
say(f"mappings: {[p.name for p in mapping]}; content: {mapping[0].read_text(encoding='utf-8')!r}")
say(f"source keeps CRLF: {(demo / 'src/export.py').read_bytes()!r}")
say(f"cfg comments kept: {'# Retired IDs are never reused.' in (req / 'config.yml').read_text()} and {'core: # the first scope' in (req / 'config.yml').read_text()}")

say("=== C6 trace before/after under the written mapping")
_, trace_after, _ = run(demo, "trace", "requirements", "--json", show=False)
write(V / "trace-after.json", trace_after)
run(demo, "trace-compare", str(V / "trace-before.json"), str(V / "trace-after.json"), "--mapping", str(mapping[0]))

say("=== C16 checks after the move")
run(demo, "validate", "requirements")
run(demo, "update-coverage", "requirements")
run(demo, "lint", "requirements")
run(demo, "validate", "requirements")
run(demo, "update-coverage", "requirements", "--check")
run(demo, "lint", "requirements", "--check")
commit(demo)

say("=== C9 second move of the day, then --mapping")
run(demo, "move", f"{CORE}-002", "--scope", "export", "--path", "requirements", "--yes")
say(f"mappings: {[p.name for p in sorted((req / 'mappings').iterdir())]}")
out_json = V / "elsewhere/map.json"
run(demo, "move", f"{EXPORT}-001", "--scope", "core", "--path", "requirements", "--mapping", str(out_json), "--yes")
say(f"--mapping file: {out_json.read_text(encoding='utf-8')!r}; mappings/: {[p.name for p in sorted((req / 'mappings').iterdir())]}")
before = snap(demo)
run(demo, "move", f"{EXPORT}-002", "--scope", "core", "--path", "requirements", "--mapping", str(out_json), "--yes")
say(f"changed by the refused --mapping: {changed(before, snap(demo))}; mapping still: {out_json.read_text(encoding='utf-8')!r}")

say("=== C8 the old number is not reused by new")
# CORE now holds the highest core number moved away: move it and create again.
core_ids = sorted(p.stem for p in (req / "tiers/swrs/core").glob("SwRS*.md"))
say(f"core before: {core_ids}")
top = core_ids[-1]
run(demo, "move", top, "--scope", "export", "--path", "requirements", "--yes", show=False)
say(f"moved the highest core ID {top} away")
run(demo, "new", "swrs", "Read rows", "--description", "The tool SHALL read rows.", "--project", "DEMO",
    "--scope", "core", "--derives-from", STRS, "--path", "requirements")
say([l for l in (req / "config.yml").read_text().splitlines() if "retired" in l.lower() or l.startswith("- ")])
commit(demo)

say("=== C7 bulk")
core_ids = sorted(p.stem for p in (req / "tiers/swrs/core").glob("SwRS*.md"))
exp_ids = sorted(p.stem for p in (req / "tiers/swrs/export").glob("SwRS*.md"))
say(f"core: {core_ids}; export: {exp_ids}")
# make two of them cite one another, across the two scopes
a, b = core_ids[0], exp_ids[0]
fa = req / f"tiers/swrs/core/{a}.md"
fb = req / f"tiers/swrs/export/{b}.md"
fa.write_bytes(fa.read_bytes() + f"\nNeeds {b}.\n".encode())
fb.write_bytes(fb.read_bytes() + f"\nNeeds {a}.\n".encode())
moves = V / "moves.yml"
write(moves, f"{b}: CORE\n{a}: export\nSwRS-NONE-001: export\n{exp_ids[1]}: nowhere\n")
before = snap(demo)
run(demo, "move", "--from", str(moves), "--path", "requirements", "--yes")
say(f"changed by the refused bulk: {changed(before, snap(demo))}")
write(moves, f"{b}: CORE\n{a}: export\n")
run(demo, "move", "--from", str(moves), "--path", "requirements", "--yes")
last = max((req / "mappings").iterdir(), key=lambda p: p.stat().st_mtime_ns)
mp = dict(l.split(": ") for l in last.read_text().splitlines())
say(f"{last.name}: {mp}")
for old, new in mp.items():
    f = next((req / "tiers/swrs").rglob(f"{new}.md"))
    say(f"{new}: {[l for l in f.read_text(encoding='utf-8').splitlines() if l.startswith('Needs')]}")
run(demo, "validate", "requirements")

say("=== usage errors")
before = snap(demo)
for args in ([], [mp[a]], ["--scope", "export"], [mp[a], "--from", str(moves)], ["--from", "none.yml"]):
    code, out, err = run(demo, "move", *args, "--path", "requirements", "--yes", show=False)
    say(f"{clean(' '.join(args))!r}: exit {code}, stdout {out!r}, last error: {err.strip().splitlines()[-1]}")
say(f"changed: {changed(before, snap(demo))}")

say("=== C12 refusals (fresh project)")
ref = V / "ref"
ref.mkdir()
subprocess.run(["git", "init", "-q", str(ref)], check=True)
run(ref, "init", "requirements", show=False)
build(ref)
rcfg = ref / "requirements/config.yml"
original = rcfg.read_bytes()


def refuse(label, args, setup=None, undo=None):
    if setup:
        setup()
    before = snap(ref)
    say(f"--- {label}")
    for extra in ([], ["--yes"]):
        code, out, err = run(ref, "move", *args, "--path", "requirements", *extra, show=False)
        say(f"{'--yes ' if extra else 'preview '}exit {code}, stdout {out!r}, stderr {err!r}, changed {changed(before, snap(ref))}")
    if undo:
        undo()


restore_cfg = lambda: rcfg.write_bytes(original)
one = [f"{CORE}-001", "--scope", "export"]
refuse("unknown ID", ["SwRS-NONE-001", "--scope", "export"])
refuse("unknown scope", [f"{CORE}-001", "--scope", "ui"])
refuse("already there", [f"{CORE}-001", "--scope", "Core"])
refuse("not lockable", one, lambda: sub(rcfg, "id_token: DEMO-EXPORT\n", "id_token: DEMO-EXPORT\n    tiers: {SwRS: {approval_lock: false}}\n"), restore_cfg)
refuse("id pattern", one, lambda: sub(rcfg, "'[A-Za-z][A-Za-z0-9_-]*'", "'[A-Za-z]+-DEMO-CORE-[0-9]+'"), restore_cfg)
refuse("marker names new ID", one, lambda: write(ref / "src/a.py", f"# @implements_req {EXPORT}-002\n"), (ref / "src/a.py").unlink)
extra_file = ref / f"requirements/tiers/swrs/export/{EXPORT}-002.md"
refuse("target file exists", one, lambda: shutil.copy(ref / f"requirements/tiers/swrs/export/{EXPORT}-001.md", extra_file) and None, None)
extra_file.unlink()
existing = V / "exists.yml"
write(existing, "{}\n")
refuse("mapping exists", [*one, "--mapping", str(existing)])
empty = V / "empty.yml"
for content in ("", "{}\n"):
    write(empty, content)
    refuse(f"empty --from {content!r}", ["--from", str(empty)])
outside = V / "shared_outside.py"
write(outside, f"# @implements_req {CORE}-001\n")
os.symlink(outside, ref / "src/shared.py")
refuse("leaves the project", one)
(ref / "src/shared.py").unlink()

say("=== C26 unusable --from")
ID = f"{CORE}-001"
cases = [
    ("m.json", b"{"), ("m.yml", b"a: ["), ("m.json", b"\xff\xfe\x00"), ("m.yml", b"a: \xff"),
    ("m.json", b"[1]"), ("m.yml", b"- a\n"), ("m.json", b'"a"'), ("m.yml", b"a\n"), ("m.json", b"null"),
    ("m.yml", b"a: b\n---\nc: d\n"),
    ("m.json", f'{{"{ID}": null}}'.encode()), ("m.yml", f"{ID}:\n".encode()), ("m.json", f'{{"{ID}": 1}}'.encode()),
    ("m.yml", f"{ID}: [export]\n".encode()), ("m.yml", f"{ID}: 1\n".encode()),
    ("m.yml", b"1: export\n"),
    ("m.json", f'{{"{ID}": "export", "{ID}": "export"}}'.encode()), ("m.yml", f"{ID}: export\n{ID}: core\n".encode()),
]
before = snap(ref)
for name, data in cases:
    (V / name).write_bytes(data)
    for extra in ([], ["--yes"]):
        code, out, err = run(ref, "move", "--from", str(V / name), "--path", "requirements", *extra, show=False)
        ok = code == 2 and out == "" and len(err.splitlines()) == 1 and "Traceback" not in err
        say(f"{name} {data!r} {extra}: exit {code}, stdout {out!r}, {len(err.splitlines())} line: {err.strip()}" + ("" if ok else "   <-- BAD"))
say(f"changed: {changed(before, snap(ref))}")

say("=== real failures and Ctrl-C (C13, spec section 5)")
commit(ref)
targets = {
    "a removal refused (old file held open)": ("hold", ref / f"requirements/tiers/swrs/core/{CORE}-001.md"),
    "read-only marked source file": ("ro", ref / "src/export.py"),
    "read-only config.yml": ("ro", rcfg),
    "read-only moved requirement": ("ro", ref / f"requirements/tiers/swrs/core/{CORE}-001.md"),
}
for label, (kind, path) in targets.items():
    say(f"--- {label}")
    for p in TMP.glob("okfreq-move-*"):
        for f in p.iterdir():
            os.chmod(f, stat.S_IWRITE)
        shutil.rmtree(p)
    before = snap(ref)
    if kind == "ro":
        os.chmod(path, stat.S_IREAD)
        run(ref, "move", *one, "--path", "requirements", "--yes")
        os.chmod(path, stat.S_IWRITE)
    else:
        with open(path, "rb"):
            run(ref, "move", *one, "--path", "requirements", "--yes")
    say(f"changed: {changed(before, snap(ref))}")
    left = leftovers()
    say(f"temp folders left: {left}" + "".join(f"; {n} holds {sorted(f.name for f in (TMP / n).iterdir())}" for n in left))
    for n in changed(before, snap(ref)):  # put the scratch project back
        f = ref / n
        if n not in before and f.is_file():
            os.chmod(f, stat.S_IWRITE)
            f.unlink()

for p in TMP.glob("okfreq-move-*"):
    for f in p.iterdir():
        os.chmod(f, stat.S_IWRITE)
    shutil.rmtree(p)
write(V / "ctrlc.py", """import signal, sys
from okf_schema.okfreq import move
from okf_schema.okfreq.cli import okfreq
step, name = sys.argv.pop(1), sys.argv.pop(1)
original = getattr(move, name)
def patched(*args):
    original(*args)
    if step == "-" or args[0] == step:
        signal.raise_signal(signal.SIGINT)
setattr(move, name, patched)
okfreq()
""")
for step, name in (("settings", "_write"), ("new", "_create"), ("source", "_write"), ("-", "_remove"), ("mapping", "_create")):
    before = snap(ref)
    done = subprocess.run([PY, str(V / "ctrlc.py"), step, name, "move", *one, "--path", "requirements", "--yes"], cwd=ref, env=ENV, capture_output=True)
    say(f"Ctrl-C (real SIGINT) after {name} {step}: exit {done.returncode}, stdout {done.stdout!r}, stderr {done.stderr!r}, changed {changed(before, snap(ref))}, temp {leftovers()}")
