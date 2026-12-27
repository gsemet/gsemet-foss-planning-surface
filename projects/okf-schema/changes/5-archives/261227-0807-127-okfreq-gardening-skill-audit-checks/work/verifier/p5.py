"""C10, and what trace says of this repository."""

import json
import re
import shutil
import subprocess
import tarfile

from common import *  # noqa: F403

say("=== C10")
say("requirements/config.yml:", [l for l in (WORKTREE / "requirements/config.yml").read_text(encoding="utf-8").splitlines() if "missing_markers" in l])
run(["validate", "requirements"])
_, out = run(["trace", "requirements", "--json"], quiet=True)
trace = json.loads(out)
say("trace --json missing_ids:", trace["missing_ids"], "| warnings:", trace["warnings"])

copy = SCRATCH / "c10-copy"
if copy.exists():
    shutil.rmtree(copy, onexc=lambda f, p, e: (os.chmod(p, 0o700), f(p)))
copy.mkdir()
tar = SCRATCH / "c10.tar"
subprocess.run(
    ["git", "-C", str(WORKTREE), "archive", "-o", str(tar), "HEAD", "requirements", "src", "tests", "skills", "examples/okfreq-examples/showcase.py", "pyproject.toml"],
    check=True,
)
with tarfile.open(tar) as archive:
    archive.extractall(copy, filter="data")
tar.unlink()
subprocess.run(["git", "init", "-q", str(copy)], check=True)
say("-- the copy as it is")
run(["lint", "requirements", "--check"], cwd=copy)
# the first SwRS whose implementation marker is one line in one file
for ident, files in sorted(trace["implemented"].items()):
    if not ident.startswith("SwRS") or len(files) != 1:
        continue
    path = copy / files[0]
    pattern = re.compile(rf"(?m)^.*@implements_req\s+{ident}(?![0-9]).*\n")
    hits = pattern.findall(path.read_text(encoding="utf-8"))
    if len(hits) == 1:
        break
say(f"-- removed the only implementation marker of {ident}: {files[0]}: {hits[0].strip()!r}")
path.write_text(pattern.sub("", path.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
_, out = run(["trace", "requirements", "--json"], quiet=True, cwd=copy)
say("implemented files now:", json.loads(out)["implemented"].get(ident))
# the copy's own root is what the relative bundle path resolves against
run(["lint", "requirements", "--check"], cwd=copy)
