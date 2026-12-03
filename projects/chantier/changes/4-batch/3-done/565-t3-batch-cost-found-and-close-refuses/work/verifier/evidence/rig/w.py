"""Verifier's rig: made-up batches driven by the real CLI of the head or of the base."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import sqlite3
import stat
import subprocess
import sys
from pathlib import Path

V = Path(__file__).resolve().parent
HEAD = Path(os.environ["CR_HEAD"])
BASE = V / "vb"
PY = HEAD / ".venv" / "Scripts" / "python.exe"
SIDES = {"base": BASE, "head": HEAD}

sys.path.insert(0, str(HEAD / "skills/chantier/scripts/cli/src"))
from chantier.costs.t3code import (  # noqa: E402 - table and column names only
    NATIVE_REF,
    STORE_FILE,
    TASK_COLUMNS,
    TASKS,
    THREAD_COLUMNS,
    THREADS,
)

TID = "11111111-aaaa-4bbb-8ccc-222222222222"  # made-up steering id, bare form
CHIEF = "mcp:chief-made-up-0001"


def msg(mid, out=300, model="claude-sonnet-5-5", ended=False, ts=None):
    usage = {
        "input_tokens": 10,
        "output_tokens": out,
        "cache_read_input_tokens": 20_000,
        "cache_creation": {"ephemeral_1h_input_tokens": 2_000},
    }
    m = {"id": mid, "model": model, "usage": usage}
    if ended:
        m |= {"role": "assistant", "stop_reason": "end_turn", "content": [{"type": "text"}]}
    d = {"type": "assistant", "message": m}
    if ts:
        d["timestamp"] = ts
    return json.dumps(d) + "\n"


def rmtree(p):
    def fix(fn, path, _):
        os.chmod(path, stat.S_IWRITE)
        fn(path)

    if p.exists():
        shutil.rmtree(p, onerror=fix)


class World:
    def __init__(self, side, name, host="claude"):
        self.side, self.host = side, host
        self.root = V / "w" / f"{name}-{side}"
        rmtree(self.root)
        self.repo = self.root / "r"
        self.cp = self.root / "cp"
        self.t3 = self.root / "t3"
        for d in (self.repo, self.cp / "p", self.t3, self.root / "h", self.root / "c"):
            d.mkdir(parents=True)
        skill = SIDES[side] / "skills" / "chantier"
        env = {
            k: v
            for k, v in os.environ.items()
            if not k.upper().startswith(
                ("CHANTIER_", "CLAUDE", "T3CODE", "COPILOT", "AI_AGENT", "GIT_", "PYTHON")
            )
        }
        env |= {
            "HOME": str(self.root / "h"),
            "USERPROFILE": str(self.root / "h"),
            "CHANTIER_CONFIG_HOME": str(self.root / "c"),
            "CHANTIER_CLAUDE_PROJECTS": str(self.cp),
            "CHANTIER_T3CODE_DATA": str(self.t3),
            "CHANTIER_SKILL_DIR": str(skill),
            "CHANTIER_PLUGIN_ROOT": str(SIDES[side]),
            "CHANTIER_HOST": host,
            "CLAUDE_CODE_ENTRYPOINT": "claude-desktop",
            "PYTHONUTF8": "1",
        }
        if side == "base":
            env["PYTHONPATH"] = str(skill / "scripts" / "cli" / "src")
        self.env = env
        self.git("init", "--quiet", "-b", "main")
        (self.repo / "README.md").write_text("demo\n")
        (self.repo / "AGENTS.md").write_text("# Project instructions\n\nRun `just check`.\n")
        self.git("add", ".")
        self.git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "init")
        self.git("remote", "add", "origin", "git@gitlab.example.com:acme/demo.git")

    def git(self, *a):
        subprocess.run(["git", *a], cwd=self.repo, env=self.env, check=True, capture_output=True)

    def __call__(self, *args, **env):
        p = subprocess.run(
            [str(PY), "-m", "chantier", *map(str, args)],
            cwd=self.repo,
            env=self.env | env,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        return p.returncode, p.stdout.rstrip(), p.stderr.rstrip()

    def ok(self, *args, **env):
        code, out, err = self(*args, **env)
        assert code == 0, (args, code, self.clean(out), self.clean(err))
        return out

    # --- record
    @property
    def changes(self):
        return self.repo / ".agents" / "changes"

    def record(self):
        return json.loads((self.changes / "4-batch" / "batch.json").read_text("utf-8"))

    def write(self, **fields):
        d = self.record() | fields
        (self.changes / "4-batch" / "batch.json").write_text(json.dumps(d), encoding="utf-8")

    def open(self, *titles, extra=(), seat=True, steer="uuid-steer", take=True, **env):
        folders = []
        for t in titles:
            out = self.ok("file", t)
            f = self.repo / out.splitlines()[0].removeprefix("filed ").split(";")[0]
            (f / "03-change-spec.md").write_text(f"# {t}\n\nDo it.\n", encoding="utf-8")
            folders.append(f)
        self.ok("open", *folders, "--default-branch", "main", *extra, **env)
        self.env["CHANTIER_BATCH"] = self.record()["id"]
        self.ids = [c["id"] for c in self.record()["crs"]]
        if seat:
            self.ok("foreman", "set", "local_foreman_t", "--epoch", 1)
            if steer:
                self.ok("foreman", "transcript", steer, "--epoch", 1)
            if take:
                for cr in self.ids:
                    self.ok("take", cr, "--epoch", 1)

    def drop_all(self):
        """The real way to a paused batch with nothing held: drop, cancel, order done, pause."""
        for i, cr in enumerate(self.ids, 1):
            self.ok("order", "drop", cr, "--note", "trash")
            self.ok("cancel", cr, "--epoch", 1)
            self.ok("order", "done", f"O-{i}", "--epoch", 1)
        return self("pause", "--epoch", 1)

    def merged(self, figures=None):
        """Every CR merged in `3-done` (record edited by hand: no forge here), batch paused."""
        d = self.record()
        done = self.changes / "4-batch" / "3-done"
        done.mkdir(exist_ok=True)
        figures = figures or [None] * len(d["crs"])
        for entry, usd in zip(d["crs"], figures):
            folder = self.changes / entry["path"]
            if folder.parent != done:
                folder.rename(done / folder.name)
            entry.update(status="merged", path=f"4-batch/3-done/{folder.name}")
            if usd != "keep":
                entry["cost_usd"] = usd
        self.write(crs=d["crs"], status="paused", stack_agent=None)

    # --- Claude transcripts and T3 store
    def transcript(self, session, calls, model="claude-sonnet-5-5", ended=True, raw=None):
        text = raw if raw is not None else "".join(
            msg(f"{session}-{i}", model=model, ended=ended) for i in range(calls)
        )
        (self.cp / "p" / f"{session}.jsonl").write_text(text, encoding="utf-8")

    def store(self, threads, tasks=(), drop=None):
        path = self.t3 / STORE_FILE
        path.unlink(missing_ok=True)
        db = sqlite3.connect(path)
        cols = [c for c in THREAD_COLUMNS if c != drop]
        db.execute(f"CREATE TABLE {THREADS} ({', '.join(cols)})")
        db.execute(f"CREATE TABLE {TASKS} ({', '.join(TASK_COLUMNS)})")
        for thread, provider, native in threads:
            values = {
                "thread_id": thread,
                "provider": provider,
                "payload_json": json.dumps({NATIVE_REF[0]: {NATIVE_REF[1]: native}}),
            }
            row = [values[c] for c in cols]
            db.execute(f"INSERT INTO {THREADS} VALUES ({', '.join('?' * len(cols))})", row)
        for agent, parent, child, title in tasks:
            db.execute(
                f"INSERT INTO {TASKS} VALUES (?, ?, ?, ?, ?, ?)",
                (agent, parent, child, "app_owned", "2999-01-01T00:00:00Z",
                 json.dumps({"title": title})),
            )
        db.commit()
        db.close()

    # --- observing
    def snapshot(self):
        return {
            p.relative_to(self.changes).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in self.changes.rglob("*")
            if p.is_file()
        }

    def dirs(self):
        return sorted(p.relative_to(self.changes).as_posix() for p in self.changes.rglob("*") if p.is_dir())

    def archived(self, batch="batch-01"):
        base = self.changes / "5-archives" / "batches"
        if not (base / f"{batch}.md").exists():
            return None, None
        return (
            json.loads((base / f"{batch}.json").read_text("utf-8")),
            (base / f"{batch}.md").read_text("utf-8"),
        )

    def pages(self):
        out = {}
        for f in sorted((self.changes / "5-archives").glob("*/STATUS.json")):
            out[f.parent.name] = (
                (f.parent / "STATUS.md").read_text("utf-8"),
                json.loads(f.read_text("utf-8")),
            )
        return out

    def clean(self, text):
        """No home folder, user name or machine path in what is kept."""
        text = str(text)
        for raw, to in ((str(self.root), "<world>"), (str(V), "<scratch>"), (str(HEAD), "<head>")):
            for form in (raw, raw.replace("\\", "/"), raw.replace("\\", "\\\\")):
                text = text.replace(form, to)
            slug = "".join(c if c.isalnum() else "-" for c in raw)
            text = text.replace(slug, to + "-slug")
        return text.replace(Path.home().name, "<user>")


def show(w, *args, head=None, **env):
    code, out, err = w(*args, **env)
    print(f"$ [{w.side}] chantier {' '.join(map(str, args))}  -> exit {code}")
    for label, text in (("out", out), ("err", err)):
        if text:
            lines = w.clean(text).splitlines()
            if head and len(lines) > head:
                lines = lines[:head] + [f"... ({len(lines) - head} more lines)"]
            print("\n".join(f"  {label}| {x}" for x in lines))
    return code, out, err
