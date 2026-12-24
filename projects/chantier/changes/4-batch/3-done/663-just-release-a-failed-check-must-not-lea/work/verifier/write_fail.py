"""Throwaway clone only: make one version file read-only, run commit-release, check the undo."""
import hashlib, os, stat, subprocess, sys
from pathlib import Path

repo = Path(__file__).resolve().parent / "wr"

def run(*a):
    r = subprocess.run(a, cwd=repo, capture_output=True, encoding="utf-8", errors="replace")
    return r.returncode, (r.stdout + r.stderr).strip()

def hashes():
    files = run("git", "ls-files")[1].splitlines()
    return {f: hashlib.sha1((repo / f).read_bytes()).hexdigest() for f in files}

new = run("uv", "run", "--script", "scripts/version.py", "next")[1].splitlines()[-1]
(repo / "evals" / "results" / f"claims-v{new}.md").write_text("claims\n", encoding="utf-8")
target = repo / ".claude-plugin" / "plugin.json"
os.chmod(target, stat.S_IREAD)
before, head = hashes(), run("git", "rev-parse", "HEAD")[1]
code, out = run("uv", "run", "--script", "scripts/version.py", "commit-release")
os.chmod(target, stat.S_IWRITE | stat.S_IREAD)
print("next", new, "exit", code)
print(out.replace(str(repo), "<clone>"))
print("changed files:", [f for f, h in hashes().items() if before.get(f) != h])
print("head unchanged:", run("git", "rev-parse", "HEAD")[1] == head)
print("status:", run("git", "status", "--porcelain")[1])
