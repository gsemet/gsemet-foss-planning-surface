from pathlib import Path

p = Path(__file__).with_name("world.py")
s = p.read_text("utf-8")
s = s.replace(
    '''        self.git("remote", "add", "origin", "git@gitlab.example.invalid:acme/demo.git")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
''',
    '''        bare = SCRATCH / f"{name}.git"
        remove(bare)
        subprocess.run(["git", "init", "--quiet", "--bare", "-b", "main", str(bare)], env=env(), check=True)
        self.git("remote", "add", "origin", str(bare))
        self.git("push", "--quiet", "origin", "main")
''',
)
s = s.replace(
    '''        """The CR's Driver ships and hands back ready, with the real commands."""
''',
    '''        """The CR's Driver pushes, records the verdict, ships and hands back ready."""
        c = self.cr(cid)
        wt = Path(c["worktree"])
        (wt / f"{cid}.txt").write_text("work\\n", encoding="utf-8")
        self.git("add", ".", cwd=wt)
        self.git("commit", "--quiet", "-m", cid, cwd=wt)
        self.ok("push", cid, "--lease", lease)
        head = self.git("rev-parse", "HEAD", cwd=wt)
        folder = next((self.changes / "4-batch").rglob("*-" + cid.split("-")[1] + "*"), None)
        out = self.ok("handoff", cid)
        work = next(ln for ln in out.splitlines() if ln.startswith("work: "))
        work = Path(work.removeprefix("work: ").strip())
        work.mkdir(parents=True, exist_ok=True)
        (work / "verify.md").write_text(f"Head: {head}\\n\\nVERIFIED\\n", encoding="utf-8")
        self.ok_in(wt, "verdict", cid, "VERIFIED")
''',
)
s = s.replace(
    '''    def ok(self, *args, extra=None):''',
    '''    def ok_in(self, cwd, *args):
        p = subprocess.run(
            ["uv", "run", "--no-sync", "--project", str(WT), "chantier", *map(str, args)],
            cwd=cwd, env=env(), capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        if p.returncode != 0:
            sys.exit(f"setup failed: {args}: exit {p.returncode}\\n{p.stdout}\\n{p.stderr}")
        return p.stdout

    def ok(self, *args, extra=None):''',
)
p.write_text(s, encoding="utf-8")
