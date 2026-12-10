"""Scratch stack batches for CR-609, built and driven with the worktree's real CLI only."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

WT = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-35-CR-609")
HERE = Path(__file__).resolve().parent
SCRATCH = HERE.parent / "scratch"
PR = "https://example.invalid/pr/1"

DROP = ("CHANTIER", "T3CODE", "CLAUDE", "COPILOT", "AI_AGENT")


def env(extra=None):
    e = {k: v for k, v in os.environ.items() if not k.upper().startswith(DROP)}
    e.pop("VIRTUAL_ENV", None)
    e["CHANTIER_HOST"] = "claude"
    e["CHANTIER_CONFIG_HOME"] = str(SCRATCH / "cfg")
    e["PYTHONUTF8"] = "1"
    for k, v in (("NAME", "probe"), ("EMAIL", "probe@example.invalid")):
        e[f"GIT_AUTHOR_{k}"] = e[f"GIT_COMMITTER_{k}"] = v
    e.update(extra or {})
    return e


def _writable(func, path, _exc):
    os.chmod(path, stat.S_IWRITE)
    func(path)


def remove(path: Path):
    if path.exists():
        shutil.rmtree(path, onexc=_writable)


class World:
    def __init__(self, name: str):
        self.name = name
        self.repo = SCRATCH / name
        remove(self.repo)
        remove(SCRATCH / f"{name}.worktrees")
        self.repo.mkdir(parents=True)
        self.git("init", "--quiet", "-b", "main")
        (self.repo / "README.md").write_text("scratch\n", encoding="utf-8")
        (self.repo / "AGENTS.md").write_text("# P\n\nRun `true`.\n", encoding="utf-8")
        self.git("add", ".")
        self.git("commit", "--quiet", "-m", "init")
        bare = SCRATCH / f"{name}.git"
        remove(bare)
        subprocess.run(["git", "init", "--quiet", "--bare", "-b", "main", str(bare)], env=env(), check=True)
        self.git("remote", "add", "origin", str(bare))
        self.git("push", "--quiet", "origin", "main")

    def git(self, *args, cwd=None):
        return subprocess.run(
            ["git", *args], cwd=cwd or self.repo, env=env(), check=True,
            capture_output=True, text=True, encoding="utf-8",
        ).stdout.strip()

    # --- the CLI
    def cli(self, *args, extra=None):
        p = subprocess.run(
            ["uv", "run", "--no-sync", "--project", str(WT), "chantier", *map(str, args)],
            cwd=self.repo, env=env(extra), capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=300,
        )
        return p.returncode, p.stdout.rstrip(), p.stderr.rstrip()

    def run(self, *args, extra=None, quiet=False, lines=None):
        """Run, print the command, its exit code and its output."""
        code, out, err = self.cli(*args, extra=extra)
        shown = " ".join(f'"{a}"' if " " in str(a) else str(a) for a in args)
        print(f"$ chantier {shown}\n  exit {code}")
        if not quiet:
            kept = out.splitlines()
            if lines:
                kept = [ln for ln in kept if any(w in ln for w in lines)]
            for ln in kept:
                print(f"  | {ln}")
            for ln in err.splitlines():
                print(f"  ! {ln}")
        return code, out, err

    def ok_in(self, cwd, *args):
        p = subprocess.run(
            ["uv", "run", "--no-sync", "--project", str(WT), "chantier", *map(str, args)],
            cwd=cwd, env=env(), capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        if p.returncode != 0:
            sys.exit(f"setup failed: {args}: exit {p.returncode}\n{p.stdout}\n{p.stderr}")
        return p.stdout

    def ok(self, *args, extra=None):
        code, out, err = self.cli(*args, extra=extra)
        if code != 0:
            sys.exit(f"setup failed: {args}: exit {code}\n{out}\n{err}")
        return out

    # --- the record
    @property
    def changes(self):
        return self.repo / ".agents" / "changes"

    def record(self):
        return json.loads((self.changes / "4-batch" / "batch.json").read_text("utf-8"))

    def events(self):
        p = self.changes / "4-batch" / "events.jsonl"
        return [json.loads(x) for x in p.read_text("utf-8").splitlines()]

    def cr(self, cid):
        return next(c for c in self.record()["crs"] if c["id"] == cid)

    def state(self):
        """What a refusal must leave alone: events, stack lease, and the whole planning folder."""
        h = hashlib.sha256()
        for p in sorted(self.changes.rglob("*")):
            if p.is_file() and not p.name.endswith(".lock"):
                h.update(p.relative_to(self.changes).as_posix().encode())
                h.update(p.read_bytes())
        s = self.record().get("stack_lease") or {}
        return (len(self.events()), s.get("n"), s.get("renewed"), s.get("expires"), h.hexdigest()[:12])

    def show_state(self, label):
        n, num, renewed, expires, digest = self.state()
        print(f"[{label}] events={n} stack_lease n={num} renewed={renewed} expires={expires} planning-sha={digest}")

    def leases(self):
        d = self.record()
        pick = lambda x: None if x is None else {k: x[k] for k in ("n", "renewed", "expires", "ended")}
        for c in d["crs"]:
            print(f"  record: {c['id']} status={c['status']} lease={pick(c.get('lease'))}")
        print(f"  record: stack_lease={pick(d.get('stack_lease'))} stack_agent={d.get('stack_agent')}")

    # --- setup
    def open_stack(self, take=1, gate=True):
        folders = []
        for title in ("Aa", "Bb"):
            out = self.ok("file", title)
            folder = self.repo / out.splitlines()[0].removeprefix("filed ").split(";")[0]
            (folder / "03-change-spec.md").write_text(f"# {title}\n\nDo it.\n", encoding="utf-8")
            folders.append(folder)
        self.ok("open", *folders, "--mode", "stack", "--default-branch", "main")
        os_ids = [c["id"] for c in self.record()["crs"]]
        self.batch = self.record()["id"]
        self.ok("foreman", "set", "local_foreman_t", "--epoch", 1)
        for cid in os_ids[:take]:
            self.ok("take", cid, "--epoch", 1)
            c = self.cr(cid)
            self.git("worktree", "add", "-q", "-b", c["branch"], c["worktree"], "HEAD")
        if gate:
            (self.repo / "chantier.yaml").write_text(
                "long_gate:\n  commands:\n    unit: git --version\n", encoding="utf-8"
            )
        self.ids = os_ids
        return os_ids

    def hand_back(self, cid, lease):
        """The CR's Driver pushes, records the verdict, ships and hands back ready."""
        c = self.cr(cid)
        wt = Path(c["worktree"])
        (wt / f"{cid}.txt").write_text("work\n", encoding="utf-8")
        self.git("add", ".", cwd=wt)
        self.git("commit", "--quiet", "-m", cid, cwd=wt)
        self.ok("push", cid, "--lease", lease)
        head = self.git("rev-parse", "HEAD", cwd=wt)
        folder = next((self.changes / "4-batch").rglob("*-" + cid.split("-")[1] + "*"), None)
        out = self.ok("handoff", cid)
        work = next(ln for ln in out.splitlines() if ln.startswith("work: "))
        work = Path(work.removeprefix("work: ").strip())
        work.mkdir(parents=True, exist_ok=True)
        (work / "verify.md").write_text(f"Head: {head}\n\nVERIFIED\n", encoding="utf-8")
        self.ok_in(wt, "verdict", cid, "VERIFIED")
        self.ok("ship", cid, PR, "--lease", lease)
        self.ok("handback", cid, "ready", PR, "--no-gate", "scratch: no long gate", "--lease", lease)
