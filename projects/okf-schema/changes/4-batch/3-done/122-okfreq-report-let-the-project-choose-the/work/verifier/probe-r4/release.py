"""Delta pass: CI job graph, release tooling and notes at the head. Pushes and tags nothing.

Usage: python -I release.py <worktree> <scratch>
"""

import contextlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import tomllib
from pathlib import Path

from ruamel.yaml import YAML

tree = Path(sys.argv[1]).resolve()
scratch = Path(sys.argv[2]).resolve()
scratch.mkdir(parents=True, exist_ok=True)
os.chdir(tree)
HEAD = "b89722857240cbc5447e2b3b7f9da33c593c3ba6"
OLD = "0b9e655d5e3c904da11ea36803965c9ebe0a1ca7"
BASE = "24c205b9e52242213954ec4bc4e2ccc026de2f4a"


def run(*command: str) -> subprocess.CompletedProcess:
    return subprocess.run(command, capture_output=True, text=True, encoding="utf-8")


def workflow(revision: str) -> dict:
    return YAML(typ="safe").load(run("git", "show", f"{revision}:.github/workflows/ci.yml").stdout)


print("== HEAD", run("git", "rev-parse", "HEAD").stdout.strip())

print("== ci.yml parsed")
new, old = workflow(HEAD)["jobs"], workflow(OLD)["jobs"]
for name, job in new.items():
    matrix = job.get("strategy", {}).get("matrix")
    print(
        f"{name}: runs-on={job.get('runs-on')} matrix={matrix} needs={job.get('needs')}"
        f" continue-on-error={job.get('continue-on-error')} if={job.get('if')}"
    )
print("macos steps == old cross-platform steps:", new["macos"]["steps"] == old["cross-platform"]["steps"])
print("cross-platform steps unchanged:", new["cross-platform"]["steps"] == old["cross-platform"]["steps"])
print("preflight, tag-release, site jobs unchanged:", all(new[n] == old[n] for n in ("preflight", "tag-release", "publish-requirements-site")))


def upstream(name: str) -> set:
    needs = new[name].get("needs") or []
    needs = [needs] if isinstance(needs, str) else needs
    return set(needs).union(*(upstream(n) for n in needs))


for name in new:
    print(f"all jobs {name} waits for: {sorted(upstream(name))}")

print("== versions")
project = tomllib.loads(Path("pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]
lock = tomllib.loads(Path("uv.lock").read_text(encoding="utf-8"))
locked = [p["version"] for p in lock["package"] if p["name"] == "okf-schema"]
print("pyproject", project, "uv.lock", locked)
checked = run("uv", "lock", "--check")
print("uv lock --check exit", checked.returncode, checked.stderr.strip())
for spec in ("okf-schema", "okf-kb", "okf-rec"):
    text = Path(f"docs/spec/{spec}.md").read_text(encoding="utf-8")
    print(f"docs/spec/{spec}.md", re.findall(r"^\| \*\*Tool version\*\* .*$", text, re.M))

print("== release_notes.py")
python = sys.executable
for arguments in (
    ["--check"],
    ["--prepare", f"v{project}", "--output", str(scratch / "release-body.md")],
    ["--prepare", "v0.22.0", "--output", str(scratch / "none.md")],
):
    result = run(python, "-I", "scripts/release_notes.py", *arguments)
    shown = [a if str(scratch) not in a else "<scratch>/" + Path(a).name for a in arguments]
    print(shown, "exit", result.returncode, (result.stdout + result.stderr).strip())
folders = sorted(Path("docs/releases-notes").glob("*-v0.21.0"))
print("folders for 0.21.0:", [f.as_posix() for f in folders])
notes = (folders[0] / "release-notes.md").read_text(encoding="utf-8").replace("\r\n", "\n").strip()
print("release body == notes file:", (scratch / "release-body.md").read_text(encoding="utf-8").strip() == notes)

print("== PR description")
view = run("gh", "pr", "view", "99", "--repo", "gsemet/okf-schema", "--json", "body,headRefOid")
data = json.loads(view.stdout)
body = data["body"].replace("\r\n", "\n")
print("PR head", data["headRefOid"])
print("notes file found verbatim in the description:", notes in body, "| times:", body.count(notes))
start = body.index("## New Features")
end = body.index("## Type of Change")
print("description block from '## New Features' to '## Type of Change' == notes file:", body[start:end].strip() == notes)

print("== links of the notes (the tag does not exist yet: checked at the head)")
for url in re.findall(r"\]\((https://[^)]+)\)", notes):
    match = re.fullmatch(r"https://github\.com/gsemet/okf-schema/blob/v0\.21\.0/([^#]+)(?:#(.+))?", url)
    path, anchor = match.group(1), match.group(2)
    page = run("gh", "api", f"repos/gsemet/okf-schema/contents/{path}?ref={HEAD}", "-H", "Accept: application/vnd.github.html")
    line = f"{path}: on GitHub at head exit {page.returncode}, {len(page.stdout)} chars"
    if anchor:
        line += f"; anchor #{anchor} in the rendered page: {f'user-content-{anchor}' in page.stdout or f'#{anchor}' in page.stdout}"
    print(line)

print("== tag step, real script, the push intercepted")
spec = importlib.util.spec_from_file_location("version_script", tree / "scripts/version.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
real_git = module.git


def guarded(*arguments: str) -> str:
    if arguments[0] == "push":
        print("INTERCEPTED, not run: git", " ".join(arguments))
        return ""
    if arguments[0] not in ("show", "ls-remote", "tag"):
        raise SystemExit(f"unexpected git call: {arguments}")
    return real_git(*arguments)


module.git = guarded
for label, before in (("push of this PR onto main", BASE), ("a later push, version unchanged", HEAD)):
    print(f"-- {label}: --tag-before {before[:7]}")
    with contextlib.redirect_stderr(sys.stdout):
        print("returned", module.tag_release(before))
print("remote v0.21.0 after:", repr(run("git", "ls-remote", "origin", "refs/tags/v0.21.0").stdout))
print("local v0.21.0 after:", repr(run("git", "tag", "--list", "v0.21.0").stdout))
print("remote main:", run("git", "ls-remote", "origin", "refs/heads/main").stdout.split()[0][:7])

print("== publish.yml 'Verify release tag', its version tests replayed")
print("tag v0.21.0 == v<pyproject>:", f"v{project}" == "v0.21.0", "| lock agrees:", locked == [project])

print("== feature code untouched by the delta")
diff = run("git", "diff", "--stat", OLD, HEAD, "--", "src", "tests", "docs/source", "skills", "examples", "requirements", "justfile", "scripts", "CHANGELOG.md")
print("git diff --stat over src tests docs/source skills examples requirements justfile scripts CHANGELOG.md:", repr(diff.stdout))
print("status:", repr(run("git", "status", "--porcelain").stdout))
