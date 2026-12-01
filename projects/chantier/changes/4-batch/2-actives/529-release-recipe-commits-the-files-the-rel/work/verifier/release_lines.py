"""Run the real justfile's `git add` and `git commit` lines of `release` in a throwaway repo."""
import re, shlex, subprocess, sys, tempfile, pathlib

jf = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()
i = next(n for n, l in enumerate(jf) if l.startswith("release part="))
add, commit = jf[i + 1].strip(), jf[i + 2].strip()
sub = lambda s: s.replace("$(uv run --script scripts/version.py show)", "9.9.9")
add, commit = sub(add), sub(commit)
print("add   :", add); print("commit:", commit)

def git(root, *a):
    return subprocess.run(["git", *a], cwd=root, check=True, capture_output=True, text=True).stdout

for state in ("untracked", "edited", "unchanged"):
    root = pathlib.Path(tempfile.mkdtemp(prefix="rel-"))
    git(root, "init", "-q"); git(root, "config", "user.email", "t@t"); git(root, "config", "user.name", "t")
    (root / "tracked.txt").write_text("v0\n"); (root / "evals/results").mkdir(parents=True)
    cl = root / "evals/results/claims-v9.9.9.md"
    if state != "untracked":
        cl.write_text("claims 1\n")
    git(root, "add", "-A"); git(root, "commit", "-qm", "base")
    (root / "tracked.txt").write_text("v1\n")
    if state == "untracked": cl.write_text("claims 1\n")
    if state == "edited": cl.write_text("claims 2\n")
    n = root / "docs/release-notes/2026-12-01-v9.9.9"; n.mkdir(parents=True)
    (n / "release-notes.md").write_text("notes\n")
    (root / "unrelated.txt").write_text("x\n")
    # run as argument lists, not through a shell (git commit -am "..." split by shlex)
    git(root, *shlex.split(add)[1:]); git(root, *shlex.split(commit)[1:])
    print(f"== {state}")
    print("subject:", git(root, "log", "-1", "--format=%s").strip(), "| commits:", git(root, "rev-list", "--count", "HEAD").strip())
    print("files   :", git(root, "show", "--name-status", "--format=", "HEAD").replace("\n", "; "))
    print("status  :", git(root, "status", "--short").strip())
