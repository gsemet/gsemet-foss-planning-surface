"""Facts of the posted description that verify.md does not prove: base fde135f against the head."""

import json
import re
import shutil
import subprocess
import tarfile

from common import *  # noqa: F403

base = SCRATCH / "base-fde135f"
if not (base / "src").exists():
    base.mkdir(parents=True, exist_ok=True)
    tar = SCRATCH / "base-fde135f.tar"
    subprocess.run(
        ["git", "-C", str(WORKTREE), "archive", "-o", str(tar), "fde135f", "src"], check=True
    )
    with tarfile.open(tar) as archive:
        archive.extractall(base, filter="data")
    tar.unlink()
probe = subprocess.run(
    [str(PYTHON), "-c", "import okf_schema; print(okf_schema.__file__)"],
    capture_output=True,
    text=True,
    env=dict(os.environ, PYTHONPATH=str(base / "src")),
    cwd=str(HERE),
).stdout.strip()
say("base import:", probe)

BOTH = (("base", base), ("head", None))


def brief(args, tree):
    """Exit code and the last line that tells what happened."""
    code, out = run(args, quiet=True, base=tree)
    lines = [line for line in out.strip().splitlines() if line.strip()]
    keep = lines[-1] if lines else "(no output)"
    if "Traceback" in out:
        keep = "Traceback: " + keep
    say(f"   exit {code}: {keep[:230]}")


def pair(name):
    root = project(name)
    strs = new(root, "strs", "Keep notes")
    swrs = new(root, "swrs", "Keep a note", "--derives-from", strs)
    return root, strs, swrs


def scopes(root, sources, tests):
    text, count = re.subn(
        r"(?ms)^scopes:.*?(?=^\S|\Z)",
        f"scopes:\n  default:\n    source_dirs: ['{sources}']\n    test_dirs: ['{tests}']\n",
        config(root).read_text(encoding="utf-8"),
    )
    assert count == 1
    config(root).write_text(text, encoding="utf-8", newline="\n")


say("## 1. absolute scope folder outside the project")
outside = SCRATCH / "p7-outside"
for label, content in (("marked file", None), ("file without marker", "x = 1\n")):
    root, _, swrs = pair("p7-out")
    write(outside / "a.py", content or marker("implements", swrs) + marker("tests", swrs))
    scopes(root, outside.as_posix(), outside.as_posix())
    for who, tree in BOTH:
        for command in (["trace", root / "requirements"], ["update-coverage", root / "requirements"]):
            say(f" {label} | {who} | {command[0]}")
            brief(command, tree)

say("## 2. the other fixes of the bullet, on the base")


def empty_derives(root):
    text, count = re.subn(r"derives_from: \[\]", "derives_from: ", config(root).read_text("utf-8"))
    assert count >= 1
    config(root).write_text(text, encoding="utf-8", newline="\n")


def id_pattern(value):
    def apply(root):
        text, count = re.subn(
            r"(?m)^(\s*)id_pattern:.*$",
            lambda m: f"{m[1]}id_pattern: '{value}'",
            config(root).read_text("utf-8"),
        )
        assert count == 1
        config(root).write_text(text, encoding="utf-8", newline="\n")

    return apply


def list_scopes(root):
    text, count = re.subn(
        r"(?ms)^scopes:.*?(?=^\S|\Z)",
        "scopes:\n  - default\n",
        config(root).read_text("utf-8"),
    )
    assert count == 1
    config(root).write_text(text, encoding="utf-8", newline="\n")


for label, apply in (
    ("empty derives_from", empty_derives),
    ("(?i) id_pattern", id_pattern("(?i)^[a-z][a-z0-9_-]*$")),
    ("unusable id_pattern", id_pattern("(?P<identifier>[A-Za-z][A-Za-z0-9_-]*)")),
    ("scopes is a list", list_scopes),
):
    root, _, _ = pair("p7-fix")
    apply(root)
    for who, tree in BOTH:
        for command in ("validate", "trace"):
            say(f" {label} | {who} | {command}")
            brief([command, root / "requirements"], tree)

say("## 3. the reports list drafts and retired requirements as missing markers")
root, strs, swrs = pair("p7-report")
draft = new(root, "swrs", "Drop a note", "--derives-from", strs, lifecycle="draft")
old = new(root, "swrs", "Print a note", "--derives-from", strs)
found = re.findall(r"(?m)^([a-z_]+): proposed$", doc(root, old).read_text(encoding="utf-8"))
say("   lifecycle key:", found)
edit(doc(root, old), f"{found[0]}: proposed", f"{found[0]}: deprecated")
out_json = SCRATCH / "p7-report.json"
code, out = run(["generate-report", root / "requirements", "--output-json", out_json], quiet=True)
assert code == 0, out
data = json.loads(out_json.read_text(encoding="utf-8"))
out_json.unlink()


def find(node, key, path=""):
    if isinstance(node, dict):
        for k, v in node.items():
            if k == key:
                say(f"   {path}/{k}: {json.dumps(v)[:200]}")
            find(v, key, f"{path}/{k}")
    elif isinstance(node, list):
        for i, v in enumerate(node):
            find(v, key, f"{path}[{i}]")


say("   in force:", swrs, "| draft:", draft, "| deprecated:", old)
find(data, "missing_implementation")
find(data, "missing_tests")
code, out = run(["validate", root / "requirements"], quiet=True)
say("   validate W006:", [re.search(r"(SwRS\S+) has", line)[1] for line in w006(out)])

say("## 4. --html-single with a (?i) id_pattern and StRS main paths")
for label, apply in (("plain pattern", None), ("(?i) pattern", id_pattern("(?i)^[a-z][a-z0-9_-]*$"))):
    root, strs, swrs = pair("p7-html")
    say("   StRS has main paths:", "### Main paths" in doc(root, strs).read_text(encoding="utf-8"))
    if apply:
        apply(root)
    for who, tree in BOTH:
        html = SCRATCH / "p7.html"
        say(f" {label} | {who} | generate-report --html-single")
        brief(["generate-report", root / "requirements", "--html-single", html], tree)
        html.unlink(missing_ok=True)
