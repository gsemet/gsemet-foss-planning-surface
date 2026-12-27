"""C17: move SwRS-OKFSCHEMA-CORE-010 to okfreq on a disposable copy of the repository at the head."""

import io
import re
import subprocess
import sys
import tarfile
from collections import Counter

from probe_lib2 import TMP, V, W, changed, run, say, snap

OLD = "SwRS-OKFSCHEMA-CORE-010"
copy = V / "c17"
TMP.mkdir(parents=True)
copy.mkdir()
# Not copied: two folders of old results and plans whose tracked paths are too long under the scratch
# folder, and hold no marker (their count is checked below on the worktree).
skipped = [":(exclude)skills-evals/results", ":(exclude).github/changes"]


def git(where, *args):
    return subprocess.run(["git", "-C", str(where), "-c", "core.autocrlf=false", *args], check=True,
                          capture_output=True).stdout


say("head " + git(W, "rev-parse", "HEAD").decode().strip())
say(f"worktree status before: {git(W, 'status', '--porcelain')!r}")
say("markers of the old ID in the folders left out: " + repr(subprocess.run(
    ["git", "-C", str(W), "grep", "-lE", f"@(implements|tests|accepts)_req.*{OLD}", "HEAD", "--",
     "skills-evals/results", ".github/changes"], capture_output=True).stdout))
with tarfile.open(fileobj=io.BytesIO(git(W, "archive", "--format=tar", "HEAD", "--", ".", *skipped))) as tar:
    tar.extractall(copy, filter="data")
git(copy, "init", "-q")
git(copy, "add", "-A")
git(copy, "-c", "user.name=v", "-c", "user.email=v@example.org", "commit", "-qm", "head")


def markers(identifier):
    found = Counter()
    for path in git(copy, "ls-files", "-co", "--exclude-standard").decode().splitlines():
        if not path.startswith(("src/", "tests/")):
            continue
        for line in (copy / path).read_bytes().decode("utf-8", "replace").splitlines():
            for verb, rest in re.findall(r"@(implements|tests|accepts)_req\s+(.*)", line):
                for fragment in re.findall(rf"{identifier}(?![A-Za-z0-9_-])(#[A-Za-z0-9_-]+)?", rest):
                    found[(path, verb, fragment)] += 1
    return found


def summary(found):
    files = Counter()
    for (path, verb, _), number in found.items():
        files[(path, verb)] += number
    return [f"{path} @{verb}_req: {number}" for (path, verb), number in sorted(files.items())]


before_markers = markers(OLD)
say(f"old-ID markers before: {sum(before_markers.values())}")
say("\n".join(summary(before_markers)))
say("fragments: " + repr(sorted(Counter(f for (_, _, f), n in before_markers.items() for _ in range(n)).items())))

args = ["move", OLD, "--scope", "okfreq", "--path", "requirements"]
before = snap(copy)
code, out, err = run(copy, *args)
say(f"preview changed: {changed(before, snap(copy))}")
code, out, err = run(copy, *args, "--yes")
new = re.search(rf"{OLD} -> (\S+)", out).group(1)
after_old, after_new = markers(OLD), markers(new)
say(f"old-ID markers after: {sum(after_old.values())}; new-ID ({new}) markers after: {sum(after_new.values())}")
say("\n".join(summary(after_new)))
say(f"same files, verbs, fragments and numbers: {before_markers == after_new}")
say("files changed: " + "\n  ".join(["", *changed(before, snap(copy))]))
say(git(copy, "diff", "--stat").decode())
say("feature-coverage.md rows naming the old ID after the move:")
for number, line in enumerate((copy / "docs/source/explanation/project-feature-coverage.md").read_text("utf-8").splitlines(), 1):
    if OLD in line:
        say(f"  {number}: {line}")
say("--- preview on the worktree itself (writes nothing): the whole repository's citation list")
code, out, err = run(W, *args)
say(f"worktree status after: {git(W, 'status', '--porcelain')!r}")
