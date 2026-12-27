"""Verifier probes of the restacked head: C13 to C17, on the real files of the worktree."""

import re
import shutil
import subprocess

from lib import *
import lib

lib.EVIDENCE = lib.HERE / "evidence" / "f43781d"
BASE = "dbe32e4e840a88552e5d190ceb85eaa09663af1f"
HEAD = "f43781df7d439d09a7711730cc3307172621a829"
OLD = "c4f26d460801fffe7947118e0439be62caef26c7"
NEW_ID = "SwRS-OKFSCHEMA-OKFREQ-024"


def cmd(cwd, *args, show=True):
    res = subprocess.run([str(a) for a in args], cwd=cwd, capture_output=True,
                         encoding="utf-8", errors="replace")
    out = res.stdout + res.stderr
    log = say if show else quiet
    log("$ " + " ".join(str(a) for a in args))
    log(out.rstrip())
    log(f"[exit {res.returncode}]")
    return res.returncode, out


def fresh(name):
    folder = SCRATCH / name
    if folder.exists():
        shutil.rmtree(folder, onexc=lambda f, p, e: (Path(p).chmod(0o700), f(p)))
    folder.mkdir(parents=True)
    return folder


# ---------------- C13
code, out = run(TREE, "validate", "requirements")
check("C13 bundle of the repository clean",
      code == 0 and re.search(r"\b0 errors, 0 warnings", out), out)
config = (TREE / "requirements" / "config.yml").read_text(encoding="utf-8")
block = re.search(r"(?m)^wording:\n((?:[ ]+.*\n?)+)", config).group(0)
say(block.rstrip())
check("C13 exactly the four rules, each warning",
      sorted(re.findall(r"(?m)^  (\w+): \{level: warning\}$", block))
      == sorted(["implementation_detail", "title_length", "sections", "use_case_diagram"])
      and len(re.findall(r"(?m)^  \w+:", block)) == 4, block)
copy = fresh("q")
shutil.copytree(TREE / "requirements", copy / "requirements")
cmd(copy, "git", "init", "-q", show=False)
target = next((copy / "requirements" / "tiers").rglob(f"{NEW_ID}.md"))
text = target.read_text(encoding="utf-8")
long_title = "okfreq checks requirement wording, one level for each rule that the bundle turns on"
target.write_text(text.replace("title: okfreq checks requirement wording, one level per rule",
                               "title: " + long_title), encoding="utf-8", newline="\n")
code, out = run(copy, "validate", "requirements", show=False)
found = [line for line in out.splitlines() if "wording rule" in line]
say(*found)
check("C13 copy with a long title gives W007 title_length",
      len(found) == 1 and f"{NEW_ID} breaks wording rule title_length: 83 characters, at most 70"
      in found[0], out)
save("C13")

# ---------------- C14
code, out = cmd(TREE, "git", "diff", "--name-status", BASE, HEAD, "--", "requirements/tiers")
check("C14 only the new SwRS, log.md, the StRS and the index",
      sorted(out.split()[1::2]) == sorted([
          "requirements/tiers/log.md",
          "requirements/tiers/strs/okfreq/StRS-OKFSCHEMA-OKFREQ-001.md",
          f"requirements/tiers/swrs/okfreq/{NEW_ID}.md",
          "requirements/tiers/swrs/okfreq/index.md"]), out)
cmd(TREE, "git", "diff", "-U0", BASE, HEAD, "--",
    "requirements/tiers/strs/okfreq/StRS-OKFSCHEMA-OKFREQ-001.md",
    "requirements/tiers/swrs/okfreq/index.md")


def show_file(rev, path):
    return subprocess.run(["git", "show", f"{rev}:{path}"], cwd=TREE, capture_output=True,
                          encoding="utf-8", check=True).stdout


before = show_file(OLD, "requirements/tiers/swrs/okfreq/SwRS-OKFSCHEMA-OKFREQ-021.md")
after = show_file(HEAD, f"requirements/tiers/swrs/okfreq/{NEW_ID}.md")
renamed = before.replace("SwRS-OKFSCHEMA-OKFREQ-021", NEW_ID)
import difflib

delta = [line for line in difflib.unified_diff(renamed.splitlines(), after.splitlines(),
                                               lineterm="", n=0)]
say(f"## {NEW_ID} at the head against the old 021 at c4f26d4, ID substituted")
say(*delta, sep="") if False else [say(line) for line in delta]
check("renumbered SwRS keeps its uuid",
      re.search(r"uuid: \S+", before).group(0) == re.search(r"uuid: \S+", after).group(0))
code, out = cmd(TREE, "git", "grep", "-nE", "OKFREQ-021", HEAD, "--", "src/okf_schema/okfreq/wording.py",
                "tests/test_okfreq_wording.py", "tests/test_project_contract.py")
check("no marker of the wording work names 021", code == 1, out)
code, out = cmd(TREE, "git", "grep", "-c", NEW_ID, HEAD)
check("024 is named by code, tests, requirement and coverage map",
      all(p in out for p in ("wording.py", "test_okfreq_wording.py", "test_project_contract.py",
                             "project-feature-coverage.md", "log.md")), out)
code, out = cmd(TREE, "git", "grep", "-nE", "^(<<<<<<<|>>>>>>>|=======)$", HEAD)
check("no conflict marker", code == 1, out)
save("C14")

# ---------------- C15
guide = (TREE / "src/okf_schema/data/requirements/guidelines/requirements.guidelines.md").read_text(
    encoding="utf-8")
check("C15 guideline names wording and the four kinds",
      all(w in guide for w in ("`wording`", "`nominal`", "`boundary`", "`refusal`", "`failure`"))
      and "studio" not in guide.casefold())
kit = fresh("k")
code, out = run(kit, "install-skills", "./sk")
files = sorted((kit / "sk").rglob("*.md"))
say(*[p.relative_to(kit).as_posix() for p in files])
hits = [f"{p.relative_to(kit).as_posix()}: {n}" for p in files
        if (n := p.read_text(encoding="utf-8").count("W007"))]
say("W007 occurrences:", hits)
linked = [p.name for p in files if re.search(
    r"\]\([^)]*(docs|src)/|(^|[ `(])(\.\./)*(docs/source|docs/spec|src/okf_schema)",
    p.read_text(encoding="utf-8"), re.M)]
check("C15 installed skills explain W007, no link to docs or src",
      code == 0 and len(hits) >= 3 and not linked, str(hits) + str(linked))
save("C15")

# ---------------- C16
repo = fresh("r")
subprocess.run(["git", "archive", "-o", str(SCRATCH / "head.tar"), HEAD], cwd=TREE, check=True)
shutil.unpack_archive(SCRATCH / "head.tar", repo, filter="data")
(SCRATCH / "head.tar").unlink()
cmd(repo, "git", "init", "-q", show=False)
cmd(repo, "git", "config", "core.longpaths", "true", show=False)
cmd(repo, "git", "-c", "core.longpaths=true", "-c", "core.autocrlf=false", "add", "-A", show=False)
code, out = cmd(repo, "git", "ls-files", show=False)
check("C16 scratch copy is indexed", code == 0 and "examples/okfreq-examples/dist/requirements-report.json" in out, out[:500])
uv_run = f"uv run --no-sync --frozen --project {TREE.as_posix()} --"
for number in (1, 2):
    code, out = cmd(repo, "just", "--set", "uv_run", uv_run, "refresh-okfreq-examples", show=False)
    say(f"refresh-okfreq-examples run {number}: exit {code}")
    check(f"C16 run {number} exit 0", code == 0, out[-3000:])
cmd(repo, "git", "-c", "core.longpaths=true", "status", "--short")
cmd(repo, "git", "diff", "--stat", "--ignore-space-at-eol")
code, out = cmd(repo, "git", "diff", "--ignore-space-at-eol", "--name-only", show=False)
changed = [line for line in out.splitlines() if not line.startswith("warning:")]
say("files changed by the two runs, line endings apart:", changed)
check("C16 result equals the checked-in example, the Linux-only SVG apart",
      all(line.endswith("requirements-use-case-diagram.svg") for line in changed), changed)
code, out = run(TREE, "validate", "examples/okfreq-examples/requirements")
check("C16 example bundle gives no W007", code == 0 and "W007" not in out
      and re.search(r"\b0 errors, 0 warnings", out), out)
show = cmd(repo, *uv_run.split(), "python", "-c",
           "import runpy,tempfile,pathlib;"
           "n=runpy.run_path('examples/okfreq-examples/showcase.py');"
           "o=n['run_showcase'](pathlib.Path(tempfile.mkdtemp(dir='.'))/'p');"
           "print(len(o));print('wording_rules:',o['wording_rules']);"
           "print('trace_compare' in o, 'known_deviations' in o)")
check("C16 showcase runs with wording_rules", show[0] == 0 and "wording_rules: W007" in show[1], show[1])
save("C16")

# ---------------- C17
proj = init("c17")
requirement(proj, "StRS")
requirement(proj, "SwRS")
page = (TREE / "docs/source/reference/okfreq-configuration.md").read_text(encoding="utf-8")
pasted = re.findall(r"```yaml\n(wording:\n.*?)```", page, re.S)[0]
set_wording(proj, pasted)
say(pasted.rstrip())
code, out = run(proj, "validate", "requirements")
check("C17 pasted docs block accepted", code == 0 and "0 errors, 0 warnings" in out, out)
ten = ("one_shall description_length implementation_detail title_length title_imperative subject "
       "actors sections scenario_kind use_case_diagram").split()
for doc in ("docs/source/reference/okfreq-configuration.md", "docs/spec/okf-rec.md"):
    body = (TREE / doc).read_text(encoding="utf-8")
    check(f"C17 {doc} names key, ten rules, W007",
          all(w in body for w in [*ten, "wording", "W007"]))
spec = (TREE / "docs/source/specifications/okf-rec.md").read_text(encoding="utf-8")
check("C17 specifications page names wording, W007, links the reference",
      all(w in spec for w in ("wording", "W007", "okfreq-configuration")))
cli = (TREE / "docs/source/reference/okfreq-cli.md").read_text(encoding="utf-8")
for name in ("validate [PATH]", "lint [PATH]"):
    rows = [line for line in cli.splitlines() if line.startswith(f"| `okfreq {name}")]
    say(f"rows for {name}: {len(rows)}; codes:", sorted(set(re.findall(r"W00\d", "".join(rows)))))
    check(f"C17 one merged row for {name}, with W007 and W008",
          len(rows) == 1 and "W007" in rows[0] + "" and "W008" in rows[0]
          if name.startswith("lint") else len(rows) == 1 and "W007" in rows[0] and "W008" in rows[0],
          rows)
save("C17")
