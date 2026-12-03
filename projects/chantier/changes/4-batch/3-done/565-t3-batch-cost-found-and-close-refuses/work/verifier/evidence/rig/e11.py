"""After the CLI's own pause on an unpriceable batch: of the files holding the transcript's path,
which would git publish (not ignored by the planning folder's own .gitignore)?"""
import subprocess

from e9 import holders, world

w = world("head", "k-ignored")
code, out, err = w.drop_all()
for rel in holders(w):
    ignored = subprocess.run(["git", "check-ignore", "-q", f".agents/changes/{rel}"], cwd=w.repo, env=w.env).returncode == 0
    print(f"[head] {rel}: git-ignored={ignored}")
