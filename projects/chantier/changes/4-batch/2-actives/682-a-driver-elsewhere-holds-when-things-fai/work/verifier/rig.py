"""CR-682 Verifier rig: a scratch project, its Board and a second clone logged in under a name.

    python rig.py <head|base> build
    python rig.py <head|base> serve [port] [ttl]        (a host background task)
    python rig.py <head|base> stopboard
    python rig.py <head|base> <main|mac> <chantier args...>

`base` runs the detached base worktree's package (scratch/b) with the same interpreter. Outputs
are printed with the scratch and home folders replaced."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORK = HERE.parent
SCRATCH = WORK / "scratch"
HEAD_TREE = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-682")
PY = str(HEAD_TREE / ".venv" / "Scripts" / "python.exe")
BASE_SRC = SCRATCH / "b" / "skills" / "chantier" / "scripts" / "cli" / "src"

GATE = """import pathlib, sys, time
root = pathlib.Path(sys.argv[1])
name = pathlib.Path.cwd().name


def note(word):
    with open(root / "runs.log", "a", encoding="utf-8") as f:
        f.write(f"{word} {name} {time.strftime('%H:%M:%S')}\\n")


note("start")
end = time.monotonic() + 120
while (root / f"hold-{name}").exists() and time.monotonic() < end:
    time.sleep(0.1)
note("end")
"""


class Rig:
    def __init__(self, side: str) -> None:
        self.side = side
        self.root = SCRATCH / {"head": "h", "base": "o"}[side]
        self.main = self.root / "p"
        self.mac = self.root / "mac" / "c"
        self.runs = self.root / "runs.log"
        self.log = HERE / "evidence" / f"{side}-transcript.txt"

    # -- text

    def clean(self, text: str) -> str:
        for path, word in ((self.root, "<scratch>"), (SCRATCH, "<scratch0>"), (Path.home(), "<home>")):
            for form in (path.as_posix(), str(path), str(path).replace("\\", "\\\\")):
                text = text.replace(form, word)
        return text

    def say(self, text: str = "") -> None:
        text = self.clean(text)
        print(text, flush=True)
        self.log.parent.mkdir(parents=True, exist_ok=True)
        with open(self.log, "a", encoding="utf-8") as f:
            f.write(text + "\n")

    # -- processes

    def env(self, who: str, extra: dict | None = None) -> dict:
        drop = ("CHANTIER_", "CLAUDE", "COPILOT", "T3", "AI_AGENT", "PYTHONPATH", "VIRTUAL_ENV")
        env = {k: v for k, v in os.environ.items() if not k.upper().startswith(drop)}
        env.update(
            CHANTIER_HOST="claude",
            CLAUDE_CODE_ENTRYPOINT="claude-desktop",
            CHANTIER_BATCH="batch-01",
            CHANTIER_T3CODE_DATA=str(self.root / "t3"),
            CHANTIER_CONFIG_HOME=str(self.root / ("config-main" if who == "main" else "mac/config")),
            CLAUDE_CODE_SESSION_ID="local_foreman_t" if who == "main" else "uuid-mac",
            PYTHONDONTWRITEBYTECODE="1",
            PYTHONUTF8="1",
            GIT_AUTHOR_NAME="t",
            GIT_AUTHOR_EMAIL="t@example.com",
            GIT_COMMITTER_NAME="t",
            GIT_COMMITTER_EMAIL="t@example.com",
        )
        if self.side == "base":
            env["PYTHONPATH"] = str(BASE_SRC)
        env.update(extra or {})
        return env

    def cwd(self, who: str) -> Path:
        return self.main if who == "main" else self.mac

    def popen(self, who: str, *args, extra=None, prelude: str | None = None) -> subprocess.Popen:
        cmd = [PY, "-m", "chantier"] if prelude is None else [PY, "-c", prelude]
        return subprocess.Popen(
            [*cmd, *map(str, args)],
            cwd=self.cwd(who),
            env=self.env(who, extra),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
        )

    def finish(self, p: subprocess.Popen, label: str, timeout: float = 150) -> tuple[int, str, str]:
        out, err = p.communicate(timeout=timeout)
        self.say(f"[{label}] exit {p.returncode}")
        for line in out.splitlines():
            self.say(f"  out| {line}")
        for line in err.splitlines():
            self.say(f"  err| {line}")
        return p.returncode, out, err

    def run(self, who: str, *args, extra=None, prelude=None, quiet=False) -> tuple[int, str, str]:
        p = self.popen(who, *args, extra=extra, prelude=prelude)
        if quiet:
            out, err = p.communicate(timeout=150)
            return p.returncode, out, err
        self.say(f"$ [{who}] chantier {' '.join(map(str, args))}")
        return self.finish(p, who)

    def git(self, cwd: Path, *args: str) -> str:
        return subprocess.run(
            ["git", *args], cwd=cwd, env=self.env("main"), check=True, capture_output=True,
            text=True, encoding="utf-8",
        ).stdout.strip()

    # -- the record

    def changes(self) -> Path:
        return self.main / ".agents" / "changes"

    def record(self) -> dict:
        return json.loads((self.changes() / "4-batch" / "batch.json").read_text("utf-8"))

    def entry(self, cr: str) -> dict:
        return next(c for c in self.record()["crs"] if c["id"] == cr)

    def lease(self, cr: str) -> int:
        return int(self.entry(cr)["lease"]["n"])

    def events(self, cr: str) -> list[dict]:
        path = self.changes() / "4-batch" / "events.jsonl"
        lines = path.read_text("utf-8").splitlines()
        return [e for e in map(json.loads, lines) if e.get("cr") == cr]

    def journal(self, kind: str) -> list[dict]:
        path = self.changes() / "forge-journal.jsonl"
        if not path.is_file():
            return []
        lines = path.read_text("utf-8").splitlines()
        return [e for e in map(json.loads, lines) if e.get("kind") == kind]

    def gates(self, *crs: str) -> None:
        for cr in crs:
            found = [
                f"{e['result']} run={e.get('run')} head={str(e.get('head'))[:7]}"
                for e in self.events(cr)
                if e["kind"] == "gate"
            ]
            self.say(f"  record| {cr} gate events: {found}")

    def runlines(self) -> list[str]:
        return self.runs.read_text("utf-8").splitlines() if self.runs.exists() else []

    def show_runs(self) -> None:
        self.say(f"  runs.log| {self.runlines()}")

    def worktree(self, cr: str) -> Path:
        """The CR's worktree on the Mac clone, with one commit."""
        c = self.entry(cr)
        path = Path(c["places"]["Mac"]["worktree"])
        if not path.is_dir():
            self.git(self.mac, "worktree", "add", "--quiet", "-b", c["branch"], str(path), "origin/main")
            (path / f"{cr}.txt").write_text("x\n", encoding="utf-8")
            self.git(path, "add", f"{cr}.txt")
            self.git(path, "commit", "--quiet", "-m", f"feat: {cr}")
        return path

    def hold(self, name: str) -> Path:
        return self.root / f"hold-{name}"

    def until(self, found, limit: float = 40.0) -> bool:
        end = time.monotonic() + limit
        while not found() and time.monotonic() < end:
            time.sleep(0.3)
        return bool(found())

    # -- the Board

    def port(self) -> int:
        return int((self.root / "port").read_text("utf-8"))

    def key(self) -> str:
        path = self.main / ".git" / "chantier" / "board.json"
        return json.loads(path.read_text("utf-8"))["key"]

    def stopboard(self) -> None:
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port()}/api/v1/call/board.stop",
            data=b"{}",
            headers={"X-Chantier-Board-Key": self.key(), "Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=20) as r:
            self.say(f"$ POST /api/v1/call/board.stop (key <key>) -> {r.status}")
        self.until(lambda: not self.answers(), 30)
        entry = json.loads((self.main / ".git" / "chantier" / "board.json").read_text("utf-8"))
        self.say(f"  board| address answers: {self.answers()}; board entry left: {'board' in entry}")

    def answers(self) -> bool:
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{self.port()}/", timeout=2).close()
        except OSError:
            return False
        return True

    def serve(self, port: int, ttl: str | None) -> None:
        extra = {"CHANTIER_LEASE_TEST_TTL": ttl} if ttl else None
        cmd = [PY, "-m", "chantier", "board", "--host", "127.0.0.1", "--port", str(port), "--stop-idle"]
        p = subprocess.Popen(
            cmd, cwd=self.main, env=self.env("main", extra), stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, text=True, encoding="utf-8",
        )
        for line in p.stdout:
            if "http://127.0.0.1:" in line:
                found = line.split("http://127.0.0.1:")[1].split("/")[0]
                (self.root / "port").write_text(found, encoding="utf-8")
            if "k=" not in line:
                print(self.clean(line.rstrip()), flush=True)
        print(f"board ended, exit {p.wait()}", flush=True)

    def watch(self, after: int) -> None:
        """The main session's watcher (a host background task), its lines kept apart."""
        p = subprocess.Popen(
            [PY, "-u", "-m", "chantier", "watch", "--stream", "--after", str(after)], cwd=self.main,
            env=self.env("main"), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
            encoding="utf-8",
        )
        out = HERE / "evidence" / f"{self.side}-watch.txt"
        out.write_text("", encoding="utf-8")
        for line in p.stdout:
            if "k=" not in line:
                text = self.clean(line.rstrip())
                print(text, flush=True)
                with open(out, "a", encoding="utf-8") as f:
                    f.write(f"{time.strftime('%H:%M:%S')} {text}\n")
        print(f"watch ended, exit {p.wait()}", flush=True)

    # -- the project

    def build(self) -> None:
        if self.root.exists():
            shutil.rmtree(self.root, ignore_errors=False, onexc=_writable)
        self.root.mkdir(parents=True)
        self.log.parent.mkdir(parents=True, exist_ok=True)
        self.log.write_text("", encoding="utf-8")
        sha = self.git(SCRATCH / "b" if self.side == "base" else HEAD_TREE, "rev-parse", "HEAD")
        self.say(f"side {self.side}: chantier package at {sha}")
        code, out, _ = self._probe()
        self.say(f"  package| {out.strip()}")
        (self.root / "gate.py").write_text(GATE, encoding="utf-8", newline="\n")
        self.main.mkdir()
        self.git(self.main, "init", "--quiet", "-b", "main")
        (self.main / "README.md").write_text("demo\n", encoding="utf-8")
        (self.main / "AGENTS.md").write_text("# Project instructions\n\nRun `just check`.\n", encoding="utf-8")
        self.config(1)
        self.git(self.main, "add", ".")
        self.git(self.main, "commit", "--quiet", "-m", "init")
        origin = self.root / "r.git"
        self.git(self.root, "init", "--quiet", "--bare", "-b", "main", str(origin))
        self.git(self.main, "remote", "add", "origin", str(origin))
        self.git(self.main, "push", "--quiet", "-u", "origin", "main")
        folders = []
        for title in ("On the Mac", "Also there", "On the main machine", "Fourth"):
            code, out, err = self.run("main", "file", title, quiet=True)
            assert code == 0, err
            folder = self.main / out.splitlines()[0].removeprefix("filed ").split(";")[0]
            (folder / "03-change-spec.md").write_text(f"# {title}\n\nDo it.\n", encoding="utf-8")
            folders.append(folder)
        code, out, err = self.run("main", "open", *folders, "--mode", "parallel", "--default-branch", "main", quiet=True)
        assert code == 0, err
        code, out, err = self.run("main", "foreman", "set", "local_foreman_t", "--epoch", 1, quiet=True)
        assert code == 0, err
        self.say(f"  crs| {[c['id'] for c in self.record()['crs']]}")
        self.git(self.root, "clone", "--quiet", str(origin), str(self.mac))

    def config(self, parallel: int) -> None:
        gate = f'"{PY}" "{self.root / "gate.py"}" "{self.root}"'.replace("\\", "/")
        text = (
            f"long_gate:\n  parallel: {parallel}\n  commands:\n"
            f"    held: '{gate}'\n    ok: 'python -c pass'\n"
        )
        (self.main / "chantier.yaml").write_text(text, encoding="utf-8")

    def _probe(self):
        p = subprocess.run(
            [PY, "-c", "import chantier; print(chantier.__file__)"], env=self.env("main"),
            capture_output=True, text=True, encoding="utf-8", cwd=self.root,
        )
        return p.returncode, p.stdout, p.stderr

    def login(self) -> None:
        link = f"http://127.0.0.1:{self.port()}/?k={self.key()}"
        p = self.popen("mac", "login", link, "--environment", "Mac", "--project", "p")
        self.say("$ [mac] chantier login <link> --environment Mac --project p")
        out, err = p.communicate(timeout=60)
        for line in (out + err).splitlines():
            self.say(f"  | {line.replace(self.key(), '<key>')}")
        self.say(f"  exit {p.returncode}")


def _writable(func, path, _exc) -> None:
    os.chmod(path, 0o700)
    func(path)


def main() -> None:
    side, what, *rest = sys.argv[1:]
    rig = Rig(side)
    if what == "build":
        rig.build()
    elif what == "serve":
        rig.serve(int(rest[0]) if rest else 0, rest[1] if len(rest) > 1 else None)
    elif what == "watch":
        rig.watch(int(rest[0]))
    elif what == "stopboard":
        rig.stopboard()
    elif what == "login":
        rig.login()
    else:
        rig.run(what, *rest)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
