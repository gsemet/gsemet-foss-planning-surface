"""Which cached chantier builds equal the source tree of a commit (CRLF-insensitive). Read-only."""
import hashlib, pathlib, subprocess, sys, datetime
repo, cache, rev = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3]
prefix = "skills/chantier/scripts/cli/src/chantier/"
def git(*a): return subprocess.run(["git", "-C", repo, *a], capture_output=True, check=True).stdout
def norm(b): return hashlib.sha1(b.replace(b"\r\n", b"\n")).hexdigest()
tree = {}
for p in git("ls-tree", "-r", "--name-only", rev, prefix).decode().splitlines():
    if p.endswith(".py"):
        tree[p[len(prefix):]] = norm(git("show", f"{rev}:{p}"))
hits = []
for pkg in cache.glob("archive-v0/*/Lib/site-packages/chantier"):
    have = {f.relative_to(pkg).as_posix(): f for f in pkg.rglob("*.py")}
    if set(have) == set(tree) and all(norm(have[k].read_bytes()) == v for k, v in tree.items()):
        hits.append(pkg.parents[2].name)
print(f"{rev}: {len(tree)} .py files; cached builds equal to it: {hits}")
