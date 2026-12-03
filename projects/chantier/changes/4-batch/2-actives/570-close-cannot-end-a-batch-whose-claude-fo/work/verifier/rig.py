"""Matrix probe rig for CR-570: the head's own CLI, as subprocesses, on throwaway repositories
under <CR folder>/work/scratch, with made-up transcripts and stores. Imported by probe_*.py.

Run with the worktree's python. Everything the CLI reads that could be the user's own (home,
config, Claude transcripts, T3 Code store, Copilot home) is pointed into the scratch folder."""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

WORK = Path(__file__).resolve().parents[1]
SCRATCH = WORK / "scratch"
TREE = Path(sys.prefix).parent  # the worktree, from its own .venv
SKILL = TREE / "skills" / "chantier"
CLI = TREE / ".venv" / "Scripts" / "chantier.exe"


def msg(mid: str, out: int = 300) -> str:
    usage = {
        "input_tokens": 10,
        "output_tokens": out,
        "cache_read_input_tokens": 20_000,
        "cache_creation": {"ephemeral_1h_input_tokens": 2_000},
    }
    body = {"id": mid, "model": "claude-sonnet-5-5", "usage": usage}
    return json.dumps({"type": "assistant", "message": body}) + "\n"


_END = {"role": "assistant", "stop_reason": "end_turn", "content": [{"type": "text"}]}


def ended(mid: str = "f0") -> str:
    return msg(mid) + json.dumps({"type": "assistant", "message": _END}) + "\n"


CUT = msg("c0") + '{"type": "assist'
RUNNING = msg("a0")


class Rig:
    def __init__(self, name: str, out: list[str], host: str = "claude") -> None:
        self.root = SCRATCH / name
        assert not self.root.exists(), self.root
        self.repo = self.root / "r"
        self.projects = self.root / "p"
        self.host, self.out = host, out
        for d in ("r", "p", "h", "cfg", "t3", "cop"):
            (self.root / d).mkdir(parents=True, exist_ok=True)
        self.env = {
            k: v
            for k, v in os.environ.items()
            if not re.match(r"(CHANTIER|T3CODE|CLAUDE|COPILOT|AI_AGENT)", k)
        }
        home = str(self.root / "h")
        self.env.update(
            HOME=home,
            USERPROFILE=home,
            CHANTIER_CONFIG_HOME=str(self.root / "cfg"),
            CHANTIER_CLAUDE_PROJECTS=str(self.projects),
            CHANTIER_T3CODE_DATA=str(self.root / "t3"),
            COPILOT_HOME=str(self.root / "cop"),
            CHANTIER_SKILL_DIR=str(SKILL),
            CHANTIER_PLUGIN_ROOT=str(TREE),
            CHANTIER_HOST=host,
            CLAUDE_CODE_ENTRYPOINT="claude-desktop",
            PYTHONUTF8="1",
        )
        self.git("init", "--quiet", "-b", "main")
        (self.repo / "AGENTS.md").write_text("# Project instructions\n", encoding="utf-8")
        self.git("add", ".")
        self.git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "init")
        self.git("remote", "add", "origin", "git@gitlab.example.com:acme/demo.git")

    def git(self, *a: str) -> None:
        subprocess.run(["git", *a], cwd=self.repo, env=self.env, check=True, capture_output=True)

    def clean(self, text: str) -> str:
        """No scratch, worktree or home path in anything written out."""
        slug = "".join(c if c.isalnum() else "-" for c in str(self.repo.resolve()))
        for old, new in ((slug, "<slug>"), (str(self.root), "<rig>"), (str(TREE), "<worktree>")):
            for form in (old, json.dumps(old)[1:-1], old.replace("\\", "/")):
                text = text.replace(form, new)
        home = Path.home()
        for form in (str(home), home.as_posix(), json.dumps(str(home))[1:-1]):
            text = text.replace(form, "<home>")
        return text.replace(home.name, "<user>")

    def say(self, text: str = "") -> None:
        self.out.append(self.clean(text))

    def run(self, *args: str, show: bool = True, ok: bool = False, env=None, tail=None):
        p = subprocess.run(
            [str(CLI), *args],
            cwd=self.repo,
            env={**self.env, **(env or {})},
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        if show:
            self.say(f"$ chantier {' '.join(args)}   -> exit {p.returncode}")
            for stream, body in (("out", p.stdout), ("err", p.stderr)):
                lines = body.rstrip().splitlines()
                if tail and len(lines) > tail:
                    lines = [f"... ({len(lines) - tail} lines cut)", *lines[-tail:]]
                for ln in lines:
                    self.say(f"  {stream}| {ln}")
        if ok and p.returncode:
            raise AssertionError(f"{args}: {p.returncode}\n{p.stdout}\n{p.stderr}")
        return p

    # state, built with the CLI's own commands
    @property
    def changes(self) -> Path:
        return self.repo / ".agents" / "changes"

    def record(self) -> dict:
        return json.loads((self.changes / "4-batch" / "batch.json").read_text("utf-8"))

    def open(self, *titles: str, args=(), chief: str = "uuid-chief") -> list[str]:
        folders = []
        for t in titles:
            p = self.run("file", t, show=False, ok=True)
            rel = p.stdout.splitlines()[0].removeprefix("filed ").split(";")[0]
            folder = self.repo / rel
            (folder / "03-change-spec.md").write_text(f"# {t}\n\nDo it.\n", encoding="utf-8")
            folders.append(str(folder))
        self.run(
            "open", *folders, "--default-branch", "main", *args,
            show=False, ok=True, env={"CLAUDE_CODE_SESSION_ID": chief},
        )
        self.env["CHANTIER_BATCH"] = self.record()["id"]
        self.run("foreman", "set", "local_foreman_t", "--epoch", "1", show=False, ok=True)
        return [c["id"] for c in self.record()["crs"]]

    def steer(self, session: str = "uuid-now") -> None:
        self.run("foreman", "transcript", session, "--epoch", "1", show=False, ok=True)

    def drop(self, cr: str, order: str = "O-1") -> None:
        """End a CR with no forge: drop it, cancel it, close the order."""
        self.run("order", "drop", cr, "--note", "trash", ok=True, tail=6)
        self.run("cancel", cr, "--epoch", "1", ok=True, tail=8)
        self.run("order", "done", order, "--epoch", "1", tail=8)

    def transcript(self, name: str, text: str | bytes, meta: str | None = None) -> Path:
        slug = "".join(c if c.isalnum() else "-" for c in str(self.repo.resolve()))
        path = self.projects / slug / f"{name}.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text if isinstance(text, bytes) else text.encode())
        if meta is not None:
            path.with_suffix(".meta.json").write_text(meta, encoding="utf-8")
        return path

    def where(self, name: str) -> Path:
        slug = "".join(c if c.isalnum() else "-" for c in str(self.repo.resolve()))
        return self.projects / slug / f"{name}.jsonl"

    def snapshot(self) -> dict[str, str]:
        def digest(p: Path) -> str:
            try:
                return hashlib.sha256(p.read_bytes()).hexdigest()
            except PermissionError:  # a running gate's lock file: its byte 0 is the lock
                return "locked"

        return {
            str(p.relative_to(self.changes)): digest(p)
            for p in self.changes.rglob("*")
            if p.is_file()
        }

    def unchanged(self, before: dict[str, str]) -> None:
        after = self.snapshot()
        diff = sorted(k for k in {*before, *after} if before.get(k) != after.get(k))
        self.say(f"planning files changed by the calls above: {diff or 'none'} ({len(after)} files)")

    def state(self) -> None:
        d = self.record()
        crs = [
            {k: c.get(k) for k in ("id", "status", "agent", "lease")} for c in d["crs"]
        ]
        self.say(
            f"record: status={d.get('status')} stack_agent={d.get('stack_agent')} "
            f"foreman_transcripts={d.get('foreman_transcripts')} crs={json.dumps(crs)}"
        )

    def archive(self, *sessions: str) -> tuple[dict, str]:
        """The closed record and page; reports every forbidden string found in them."""
        path = next((self.changes / "5-archives" / "batches").glob("batch-*.json"))
        kept, page = path.read_text("utf-8"), path.with_suffix(".md").read_text("utf-8")
        slug = "".join(c if c.isalnum() else "-" for c in str(self.repo.resolve()))
        secrets = {
            "scratch path": str(self.root),
            "scratch path (json)": json.dumps(str(self.root))[1:-1],
            "scratch path (posix)": self.root.as_posix(),
            "projects slug": slug,
            "user name": Path.home().name,
            "'.jsonl'": ".jsonl",
            **{f"session {s}": s for s in sessions},
        }
        for fname, body in ((path.name, kept), (path.with_suffix(".md").name, page)):
            hits = [k for k, v in secrets.items() if v in body]
            self.say(f"scan {fname} for {len(secrets)} strings (paths, slug, user, {list(sessions)}): "
                     f"found {hits or 'none'}")
        every = [f for f in self.changes.rglob("*") if f.is_file()]
        leaks = sorted(
            f"{f.relative_to(self.changes).as_posix()}: {k}"
            for f in every
            for k, v in secrets.items()
            if k != "'.jsonl'" and v in f.read_text("utf-8", "replace")
        )
        self.say(f"same scan over all {len(every)} files left in the planning folder: {leaks or 'none'}")
        data = json.loads(kept)
        keys = ("status", "stopped_agents", "closed_unpriced", "cost_usd", "cost_receipt")
        self.say(f"{path.name}: " + json.dumps({k: data[k] for k in keys if k in data}))
        self.say(f"{path.name} crs: " + json.dumps(
            data["crs"]))
        for ln in page.splitlines():
            if re.search(r"(?i)declared|unknown|at least|spent|total|\$", ln):
                self.say(f"  md| {ln}")
        return data, page

    def remove(self) -> None:
        def fix(func, p, _):
            os.chmod(p, 0o700)
            func(p)

        shutil.rmtree(self.root, onexc=fix)
