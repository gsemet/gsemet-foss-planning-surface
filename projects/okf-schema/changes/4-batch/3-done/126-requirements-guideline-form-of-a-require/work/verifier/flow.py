"""Verifier flows for CR-126: C2, C5, C6, C8, C11, run from the built wheels.

Usage: python -I flow.py <work folder> <worktree>
Builds needed first: scratch/verify/{dist,distb}/*.whl and scratch/verify/{h,b} (git archive).
"""

from __future__ import annotations

import hashlib
import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

WORK = Path(sys.argv[1]).resolve()
TREE = Path(sys.argv[2]).resolve()
V = WORK / "scratch" / "verify"
LOG = WORK / "verifier"
HEAD = "de93a04a0551191caa001067c5f4bd84eb8bf3bb"
GUIDE = "src/okf_schema/data/requirements/guidelines/requirements.guidelines.md"
ENV = dict(os.environ, NO_COLOR="1", COLUMNS="100", PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
HOME = str(Path.home())

head_whl = next((V / "dist").glob("*.whl"))
base_whl = next((V / "distb").glob("*.whl"))


def clean(text: str) -> str:
    for form in (str(V), V.as_posix()):
        text = text.replace(form, "<scratch>")
    for form in (str(TREE), TREE.as_posix()):
        text = text.replace(form, "<worktree>")
    for form in (HOME, Path(HOME).as_posix()):
        text = text.replace(form, "<home>")
    return text


out: list[str] = []


def say(*parts: object) -> None:
    out.append(clean(" ".join(str(p) for p in parts)))


def run(spec: str, args: list[str], cwd: Path, show: bool = True, label: str = "") -> tuple[int, str]:
    done = subprocess.run(
        ["uvx", "--quiet", "--python", "3.12", "--from", spec, *args],
        cwd=cwd,
        env=ENV,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    text = done.stdout + done.stderr
    if show:
        say(f"$ [{label}] {shlex.join(args)}")
        say(text.rstrip())
        say(f"exit {done.returncode}")
    return done.returncode, text


def flush(name: str) -> None:
    (LOG / f"{name}.log").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"===== {name} =====")
    print("\n".join(out))
    out.clear()


def fresh(name: str) -> Path:
    folder = V / name
    if folder.exists():
        shutil.rmtree(folder, onexc=lambda f, p, e: (os.chmod(p, 0o700), f(p)))
    folder.mkdir(parents=True)
    return folder


def git(cwd: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(cwd), *args], capture_output=True, text=True, encoding="utf-8"
    ).stdout


def hashes(root: Path) -> dict[str, str]:
    return {
        p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(root.rglob("*"))
        if p.is_file() and ".git" not in p.relative_to(root).parts
    }


def headings(path: Path) -> list[str]:
    return re.findall(r"(?m)^## (.+?)\s*$", path.read_text(encoding="utf-8"))


head = str(head_whl)
base = str(base_whl)

# --- C2: the new test with the head guideline, then with the 5bfe42a guideline --------------
say("C2: test_packaged_guideline_teaches_scopes_form_and_standards in a copy of the head")
copy = V / "h"
old_guide = subprocess.run(
    ["git", "-C", str(TREE), "show", f"5bfe42a:{GUIDE}"], capture_output=True, check=True
).stdout
new_guide = (copy / GUIDE).read_bytes()
for label, content in (("head guideline", new_guide), ("5bfe42a guideline", old_guide)):
    (copy / GUIDE).write_bytes(content)
    done = subprocess.run(
        [
            "uv", "run", "--quiet", "--no-project", "--python", "3.12",
            "--with", str(head_whl), "--with", "pytest", "--with", "pytest-parametrization",
            "--with", "ruamel.yaml", "--with", "jsonschema", "--with", "click",
            "--with", "pyjson5", "--with", "pygments",
            "python", "-m", "pytest", "-q", "-o", "addopts=", "-p", "no:cacheprovider",
            "--rootdir", ".",
            "tests/test_skill_resources.py::test_packaged_guideline_teaches_scopes_form_and_standards",
        ],
        cwd=copy,
        env=dict(ENV, PYTHONPATH=os.pathsep.join([str(copy / "src"), str(copy)])),
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    lines = (done.stdout + done.stderr).splitlines()
    keep = [ln for ln in lines if re.search(r"^E |passed|failed|Error", ln)]
    say(f"-- with the {label}: exit {done.returncode}")
    say("\n".join(keep[:8] + (["..."] + keep[-2:] if len(keep) > 10 else keep[8:])))
(copy / GUIDE).write_bytes(new_guide)
where = subprocess.run(
    ["uv", "run", "--quiet", "--no-project", "--python", "3.12", "--with", str(head_whl),
     "python", "-c", "import okf_schema; print(okf_schema.__file__)"],
    cwd=copy, env=dict(ENV, PYTHONPATH=str(copy / "src")), capture_output=True, text=True,
)
say("package the test read:", where.stdout.strip())
flush("c2")

# --- C5: okfreq init in an empty folder, from the head ---------------------------------------
empty = fresh("e")
say("C5: files in the empty folder before:", sorted(p.name for p in empty.iterdir()))
run(head, ["okfreq", "init"], empty, label="head wheel, empty folder")
guides = sorted(empty.rglob("requirements.guidelines.md"))
say("guidelines installed:", [g.relative_to(empty).as_posix() for g in guides])
bundle = guides[0].parent.parent
say("headings:", " | ".join(headings(guides[0])))
schema = (bundle / "tiers" / "_schema" / "base.schema.yaml").read_text(encoding="utf-8")
say("base.schema.yaml title block:")
say(re.search(r"(?m)^  title:\n(?:    .*\n|      .*\n)+", schema).group(0).rstrip())
say("guideline holds the @implements_req marker:", "@implements_req" in guides[0].read_text(encoding="utf-8"))
# `okfreq new` writes the description under "### Normative behavior" on both tiers (table row).
run(head, ["okfreq", "new", "strs", "A reader exports the selected rows", "--description",
    "When a reader requests an export, the service SHALL provide the selected rows.",
    "--user-need", "Readers review rows offline.", "--project", "demo"], empty, label="head")
run(head, ["okfreq", "new", "swrs", "The export writes the selected rows as CSV", "--description",
    "When a reader requests an export, the service SHALL write the selected rows as UTF-8 CSV.",
    "--project", "demo", "--derives-from", "StRS-default-001"], empty, label="head")
for doc in sorted(bundle.glob("tiers/*rs/*.md")) + sorted(bundle.glob("tiers/*rs/*/*.md")):
    if doc.name == "index.md":
        continue
    body = doc.read_text(encoding="utf-8")
    say(doc.name, "sections:", re.findall(r"(?m)^##+ .+$", body))
    say("  statement under Normative behavior:",
        re.search(r"### Normative behavior\n\n(.+)", body).group(1))
flush("c5")

# --- C6: a project created with 0.21.0, then head `okfreq init --force` ----------------------
old = "okf-schema==0.21.0"
project = fresh("o")
subprocess.run(["git", "init", "-q", str(project)], check=True)
git(project, "config", "core.autocrlf", "false")
run(old, ["okf-schema", "--version"], project, label="0.21.0 from the index")
run(old, ["okfreq", "init", "requirements"], project, label="0.21.0")
run(old, ["okfreq", "new", "strs", "Export report", "--description",
    "When report export is requested, the reporting capability SHALL make a portable report available.",
    "--user-need", "Users need a portable report for offline review.", "--project", "demo"],
    project, label="0.21.0")
run(old, ["okfreq", "new", "swrs", "Write CSV", "--description",
    "When export is requested, the service SHALL write the selected rows as UTF-8 CSV.",
    "--project", "demo", "--derives-from", "StRS-default-001"], project, label="0.21.0")
git(project, "add", "-A")
git(project, "-c", "user.name=v", "-c", "user.email=v@example.invalid", "commit", "-qm", "0.21.0")
before = hashes(project)
old_guide_path = project / "requirements" / "guidelines" / "requirements.guidelines.md"
say("guideline headings before:", " | ".join(headings(old_guide_path)))
v_old = run(old, ["okfreq", "validate", "requirements"], project, label="0.21.0, before")
v_head_before = run(head, ["okfreq", "validate", "requirements"], project, label="head, before init")
run(head, ["okfreq", "init", "requirements", "--force"], project, label="head")
after = hashes(project)
v_head_after = run(head, ["okfreq", "validate", "requirements"], project, label="head, after init")
say("files:", len(before), "before,", len(after), "after")
say("added:", sorted(set(after) - set(before)))
say("removed:", sorted(set(before) - set(after)))
say("changed bytes:", sorted(k for k in before if k in after and before[k] != after[k]))
say("unchanged bytes:", sorted(k for k in before if before.get(k) == after.get(k)))
say("git status --porcelain:", git(project, "status", "--porcelain").strip())
say("guideline headings after:", " | ".join(headings(old_guide_path)))
say("validate identical (0.21.0 before = head after):", v_old == v_head_after)
say("validate identical (head before = head after):", v_head_before == v_head_after)
flush("c6")

# --- C8: the installed skill family -----------------------------------------------------------
skills = fresh("s")
run(head, ["okfreq", "install-skills", str(skills / "k")], skills, label="head")
skill = (skills / "k" / "okfreq-setup" / "SKILL.md").read_text(encoding="utf-8")
say("installed okfreq-setup, lines naming scopes or test groups/suites:")
for number, line in enumerate(skill.splitlines(), 1):
    if re.search(r"\| Scopes \||test groups?|test suites?", line, re.I):
        say(f"{number}: {line}")
say("old wording present:", "test groups or suites if they exist" in skill)
for path in sorted((skills / "k").rglob("*.md")):
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if re.search(r"test (groups?|suites?)|imperative", line, re.I):
            say("any installed okfreq skill:", path.relative_to(skills / "k").as_posix(), number, line)
flush("c8")

# --- C11: help of okfreq new, and the nine documented commands --------------------------------
for level in ("strs", "swrs"):
    _, text = run(head, ["okfreq", "new", level, "--help"], V, show=False)
    say(f"$ okfreq new {level} --help (head), example lines:")
    say("\n".join(ln for ln in text.splitlines() if re.search(r"okfreq new|Export|report|coverage|description", ln)))
flush("c11-help")

SOURCES = [
    "README.md",
    "docs/source/how-to/okfreq-build-requirement-base.md",
    "docs/source/tutorials/okfreq-traceability.md",
    "skills/okfreq/references/operations.md",
]
total = 0
for source in SOURCES:
    text = (TREE / source).read_text(encoding="utf-8")
    joined = re.sub(r"\\\n\s*", " ", text)
    commands = re.findall(r"(?:uv run )?(okfreq new (?:strs|swrs) \"[^`\n]*)", joined)
    place = fresh("c")
    run(head, ["okfreq", "init", "requirements" if "tutorial" in source else "."], place, show=False)
    say(f"== {source}: {len(commands)} command(s)")
    for command in commands:
        args = shlex.split(command)
        title = args[3]
        total += 1
        line = next(i for i, ln in enumerate(text.splitlines(), 1) if f'"{title}"' in ln)
        code, output = run(head, args, place, show=False)
        docs = [p for p in place.rglob("*rS-*.md")]
        made = next(
            (p for p in docs if f"\n## {title}\n" in p.read_text(encoding="utf-8")), None
        )
        say(f"  line {line}: {args[2]} {title!r}: exit {code}; heading '## {title}' written: {made is not None};"
            f" final period: {title.endswith('.')}")
        if code:
            say(output)
    if "tutorial" in source:
        bodies = re.findall(r":caption: (\S+) — body\n\n## (.+)", text)
        say("  tutorial body headings:", bodies)
        titles = [shlex.split(c)[3] for c in commands]
        say("  headings equal the command titles, in order:", [h for _, h in bodies] == titles)
say("documented commands run:", total, "+ the help example = ", total + 1)
for source in SOURCES + ["src/okf_schema/okfreq/cli.py"]:
    text = (TREE / source).read_text(encoding="utf-8")
    for old_title in ("Export report\"", "Write CSV\"", "Export reports\"", "Readable reports\"",
                      "Export portable reports\"", "Serialize selected rows", "Export an empty selection\""):
        if old_title in text:
            say("old title left:", source, old_title)
say("old-title scan over the five files done")
flush("c11-commands")

# --- before / after (base d9831ec wheel against head wheel) -----------------------------------
for label, spec in (("base d9831ec", base), ("head de93a04", head)):
    place = fresh("p")
    run(spec, ["okfreq", "init", "."], place, show=False)
    guide = next(place.rglob("requirements.guidelines.md"))
    schema = next(place.rglob("base.schema.yaml")).read_text(encoding="utf-8")
    _, text = run(spec, ["okfreq", "new", "strs", "--help"], place, show=False)
    say(f"== {label}")
    say("guideline headings:", " | ".join(headings(guide)))
    say("schema title:", " ".join(re.search(r"(?m)^  title:\n((?:    .*\n|      .*\n)+)", schema).group(1).split()))
    say("help example:", next(ln.strip() for ln in text.splitlines() if "okfreq new strs \"" in ln))
flush("before-after")
