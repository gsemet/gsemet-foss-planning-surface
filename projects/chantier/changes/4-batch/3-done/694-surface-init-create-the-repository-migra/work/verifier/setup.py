"""C1, C2 and the setup of the real run: bare remotes, a surface, a clone that plans in its own
folder."""

from h import ROOT, ch, git, write

ROOT.mkdir(parents=True)
write(
    ROOT,
    {
        "gitconfig": "[user]\n\tname = t\n\temail = t@example.com\n[init]\n\tdefaultBranch = main\n",
        "cfg/.keep": "",
    },
)
for bare in ("code.git", "s.git"):
    git("init", "--bare", "-q", bare, cwd=ROOT)
for bare, at in (("code.git", "demo"), ("s.git", "s")):
    git("clone", "-q", ROOT / bare, at, cwd=ROOT, quiet=True)
    write(ROOT / at, {"README.md": f"# {at}\n", "AGENTS.md": "# AGENTS.md\n"})
    git("add", "-A", cwd=ROOT / at)
    git("commit", "-qm", "start", cwd=ROOT / at)
    git("push", "-q", "-u", "origin", "main", cwd=ROOT / at)
    git("remote", "set-head", "origin", "main", cwd=ROOT / at)

s = ROOT / "s"
print("### C1: no remote and nothing at checkout.yml's path")
(s / "projects").mkdir()
ch("--project", s / "projects" / "fresh", "init", cwd=s)
print("### C1: fresh exists on disk:", (ROOT / "fresh").exists())

print("### C2: a repository at that path with no origin")
git("init", "-q", "fresh", cwd=ROOT)
ch("--project", s / "projects" / "fresh", "init", cwd=s)

print("### the surface's project of the real run")
ch("--project", s / "projects" / "demo", "init", "--remote", ROOT / "code.git", cwd=s)
git("add", "-A", cwd=s)
git("commit", "-qm", "projects", cwd=s, check=False)
git("push", "-q", cwd=s)
print((s / "projects" / "demo" / "checkout.yml").read_text(encoding="utf-8"))
