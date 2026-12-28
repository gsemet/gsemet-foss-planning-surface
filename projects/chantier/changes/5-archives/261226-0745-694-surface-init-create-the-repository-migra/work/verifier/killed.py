"""The way out after a migrate stopped while copying: the target holds part of the source's plan,
one file cut short. Follow the refusal's words, then look at what the sync publishes."""

import shutil

from fixtures import make, refused
from h import ROOT, ch, git, write

s = ROOT / "s"
make("x", crs=("Alpha", "Beta"))
changes, target = ROOT / "x" / ".agents" / "changes", s / "projects" / "x" / "changes"
write(
    changes / "1-inbox" / "alpha",
    {
        "work/run.log": "a log\n",
        "work/scratch/kept.txt": "scratch\n",
        "work/gates/g.log": "gate\n",
        "STATUS.json": "{}\n",
    },
)
write(target / "1-inbox" / "alpha", {"STATUS.json": "{}\n"})
request = (changes / "1-inbox" / "alpha" / "intake" / "request.md").read_bytes()
(target / "1-inbox" / "alpha" / "intake").mkdir()
(target / "1-inbox" / "alpha" / "intake" / "request.md").write_bytes(request[:3])

print("### C10: the target holds only a killed run's copies")
refused("its refusal", "x")

print("### the way out, as worded: remove the target's changes/, then run migrate again")
shutil.rmtree(target)
ch("--project", s / "projects" / "x", "migrate", "--yes", cwd=s)
print("target .gitignore:", (target / ".gitignore").is_file())
ch("--project", s / "projects" / "x", "sync", "now", cwd=s)
published = git("ls-tree", "-r", "--name-only", "main", cwd=ROOT / "s.git", quiet=True).split()
print("published under projects/x/changes/:")
print("\n".join("  " + p for p in published if p.startswith("projects/x/changes/")))
git("status", "--porcelain", "--ignored", "projects/x", cwd=s)
git("check-ignore", "-v", "projects/x/changes/1-inbox/alpha/work/scratch/kept.txt", cwd=s, check=False)
