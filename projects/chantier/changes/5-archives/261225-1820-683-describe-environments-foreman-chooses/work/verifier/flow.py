"""Verifier's real CLI flow for CR-683, on scratch planning surfaces under `work/scratch`.

`setup <tree>` builds the template surface; `login <tree> <link>` registers the machines on a board
serving it; `remote <tree>` runs C10 through that board; `cases <head> <base>` copies the pristine
template once per case and runs C1 to C9. Every command and its output goes to `flow-<part>.log`."""

from __future__ import annotations

import json
import os
import re
import shutil
import stat
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRATCH = HERE.parent / "scratch"
T = SCRATCH / "t"  # the template, served by the board
P = SCRATCH / "p"  # its pristine copy
RESULTS: list[tuple[str, bool, str]] = []
LOG: list[str] = []


def log(text: str) -> None:
    LOG.append(text)


def check(name: str, ok: bool, detail: str = "") -> None:
    RESULTS.append((name, bool(ok), detail))
    log(f"{'PASS' if ok else 'FAIL'} {name}" + ("" if ok else f" :: {detail[:1500]}"))
    print(f"{'PASS' if ok else 'FAIL'} {name}" + ("" if ok else f" :: {detail[:600]}"))


def env_for(tree: Path, root: Path, config: str = "config", session: str = "uuid-v") -> dict:
    drop = ("CLAUDE", "T3CODE", "CHANTIER", "COPILOT", "CODEX", "VIRTUAL_ENV", "PYTHON")
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith(drop)}
    env.update(
        PYTHONPATH=str(tree / "skills" / "chantier" / "scripts" / "cli" / "src"),
        CHANTIER_SKILL_DIR=str(tree / "skills" / "chantier"),
        CHANTIER_HOST="claude",
        CLAUDE_CODE_SESSION_ID=session,
        CHANTIER_CONFIG_HOME=str(root / config),
        CHANTIER_CLAUDE_PROJECTS=str(root / "cp"),
        CHANTIER_API_TEST_TIMES="1:6:5:5",
        CHANTIER_PLANSYNC_TEST_TIMES="30:3600:3600:3600:7200",
        PYTHONDONTWRITEBYTECODE="1",
        PYTHONUTF8="1",
    )
    return env


def run(args: list, cwd: Path, env: dict, label: str = "") -> tuple[int, list[str], str]:
    p = subprocess.run(
        [sys.executable, "-m", "chantier", *map(str, args)], cwd=cwd, env=env,
        capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    shown = " ".join(re.sub(r"\?k=\S+", "?k=<key>", str(a)) for a in args)
    log(f"$ [{label}] chantier {shown}  -> exit {p.returncode}")
    for line in p.stdout.splitlines():
        log(f"    {line}")
    for line in p.stderr.splitlines():
        log(f"  ! {line}")
    return p.returncode, p.stdout.splitlines(), p.stderr


def sh(cwd: Path, *args: object) -> str:
    return subprocess.run([*map(str, args)], cwd=cwd, capture_output=True, text=True,
                          encoding="utf-8", check=True).stdout.strip()


def rmtree(path: Path) -> None:
    def onexc(func, p, _):
        os.chmod(p, stat.S_IWRITE)
        func(p)

    if path.exists():
        shutil.rmtree(path, onexc=onexc)


# ------------------------------------------------------------------ setup

def repo_init(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)
    sh(path, "git", "init", "-q", "-b", "main", ".")
    sh(path, "git", "config", "user.name", "verifier")
    sh(path, "git", "config", "user.email", "verifier@example.com")


def setup(tree: Path) -> None:
    rmtree(T)
    rmtree(P)
    repo_init(T)  # the scratch folder's own repository first
    surface = T / "surface"
    for suffix in ("", "2"):
        origin = T / f"o{suffix}.git"
        sh(T, "git", "init", "-q", "--bare", "-b", "main", origin)
        sh(T, "git", "clone", "-q", origin, T / f"code{suffix}")
        code = T / f"code{suffix}"
        sh(code, "git", "config", "user.name", "verifier")
        sh(code, "git", "config", "user.email", "verifier@example.com")
        (code / "README.md").write_text("probe\n", encoding="utf-8")
        sh(code, "git", "add", ".")
        sh(code, "git", "commit", "-qm", "init")
        sh(code, "git", "push", "-q", "origin", "HEAD:main")
        sh(code, "git", "remote", "set-head", "origin", "main")
    repo_init(surface)
    (surface / "AGENTS.md").write_text("# Surface rules\n\nPlan on main.\n", encoding="utf-8")
    for name, suffix in (("demo", ""), ("other", "2")):
        folder = surface / "projects" / name
        folder.mkdir(parents=True)
        (folder / "checkout.yml").write_text(
            f"repo: ../../../code{suffix}\nworktrees: ../../../wt{suffix}\n", encoding="utf-8")
        (folder / "project.md").write_text(
            f"# {name}\n\n- Remote: {T / f'o{suffix}.git'}\n", encoding="utf-8")
    sh(surface, "git", "add", ".")
    sh(surface, "git", "commit", "-qm", "init")
    origin = T / "so.git"
    sh(T, "git", "init", "-q", "--bare", "-b", "main", origin)
    sh(surface, "git", "remote", "add", "origin", origin)
    sh(surface, "git", "push", "-q", "-u", "origin", "main")
    sh(surface, "git", "remote", "set-head", "origin", "main")
    env = env_for(tree, T)
    for project, titles in (("demo", "abcdefg"), ("other", "xy")):
        head = ["--project", surface / "projects" / project]
        run([*head, "init"], surface, env, "setup")
        for t in titles:
            code, out, err = run([*head, "file", t.upper(), "--unpublished"], surface, env, "setup")
            assert code == 0, err
            inbox = surface / out[0].removeprefix("filed ").split(";", 1)[0]
            (inbox / "01-intent.md").write_text(f"# {t.upper()}\n\nIntent.\n", encoding="utf-8")
            (inbox / "02-answers.md").write_text("# Decisions\n\nNone.\n", encoding="utf-8")
            (inbox / "03-change-spec.md").write_text(f"# {t.upper()}\n\nDo {t}.\n", encoding="utf-8")
            code, _, err = run([*head, "triage", inbox, "--priority", "P1", "--unpublished"],
                               surface, env, "setup")
            assert code == 0, err
    print("template built")


def login(tree: Path, link: str) -> None:
    for machine, project, suffix in (("Mac", "demo", ""), ("Box", "demo", ""), ("Old", "demo", ""),
                                     ("Mac", "other", "2")):
        clone = T / "m" / f"{machine}{suffix}"
        sh(T, "git", "clone", "-q", T / f"o{suffix}.git", clone)
        env = env_for(tree, T, f"m/{machine}{suffix}-config", f"uuid-{machine}")
        code, out, err = run(["login", link, "--environment", machine, "--project", project],
                             clone, env, "login")
        check(f"login {machine} for {project}", code == 0, err + str(out))
    shutil.copytree(T, P)
    for f in (P / "surface" / ".git" / "chantier").glob("board*"):
        f.unlink()
    print("pristine copy kept")


# ------------------------------------------------------------------ a case

EXAMPLE = """environments:
  - name: Battle Station
    main: yes
    tags: [windows]
    slots: 2
  - name: Mac
    tags: [mac, gpu]
    slots: 1
    about: my laptop, often closed in the evening, no CUDA
"""


def envs(pc: int = 2, box: int = 2, mac: int = 1, mac_tags: str = "mac, gpu") -> str:
    return (f"environments:\n  - name: PC\n    main: yes\n    tags: [windows]\n    slots: {pc}\n"
            f"  - name: Box\n    slots: {box}\n"
            f"  - name: Mac\n    tags: [{mac_tags}]\n    slots: {mac}\n"
            "    about: my laptop, often closed in the evening, no CUDA\n")


def writer_up(surface: Path) -> None:
    """Stand for the planning sync in a copy that no board serves (as scenario/run_scenario.py's
    SurfaceWorld.writer_up does): a live `plansync` entry of board.json for this process."""
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    entry = {"pid": os.getpid(), "version": "0", "started": now, "state": "synced", "reason": "",
             "text": "", "since": now, "last_cycle": now, "pending": 0, "pending_since": None,
             "ahead": 0, "unpushed_since": None, "last_commit": None, "last_push": None,
             "last_fetch": None, "conflict": None, "failure": None}
    file = surface / ".git" / "chantier" / "board.json"
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(json.dumps({"plansync": entry}), encoding="utf-8")


class Case:
    def __init__(self, name: str, tree: Path, yaml: str = "", limit: int | None = None,
                 folder: str | None = None):
        self.name, self.tree = name, tree
        self.root = SCRATCH / (folder or name)
        rmtree(self.root)
        shutil.copytree(P if folder != "t" else T, self.root)
        self.surface = self.root / "surface"
        self.env = env_for(tree, self.root)
        self.leases: dict[str, str] = {}
        self.ids: dict[str, list[str]] = {}
        self.describe(yaml, limit)
        if folder != "t":
            writer_up(self.surface)

    def describe(self, yaml: str, limit: int | None = None) -> None:
        cap = f"surface:\n  slots: {limit}\n" if limit is not None else ""
        path = self.surface / "chantier.yaml"
        if yaml or cap:
            path.write_text(yaml + cap, encoding="utf-8")
        elif path.exists():
            path.unlink()

    def cli(self, *args: object, project: str = "demo"):
        head = ["--project", self.surface / "projects" / project]
        code, out, err = run([*head, *args], self.surface, self.env, self.name)
        if code == 0 and args[0] == "take" and "--later" not in args:
            m = re.search(r"lease (\d+)", out[0] if out else "")
            if m:
                self.leases[str(args[1])] = m[1]
        return code, out, err

    def open(self, titles: str, project: str = "demo", slots: int = 8, spec: dict | None = None):
        backlog = self.surface / "projects" / project / "changes" / "2-backlog" / "P1"
        folders = []
        for t in titles:
            folder = next(f for f in backlog.iterdir() if f.name == t or f.name.endswith(f"-{t}"))
            if spec and t in spec:
                (folder / "03-change-spec.md").write_text(spec[t], encoding="utf-8")
            folders.append(folder)
        code, _, err = self.cli("open", *folders, "--default-branch", "main", "--slots", slots,
                                project=project)
        assert code == 0, err
        record = self.record(project)
        self.ids[project] = [c["id"] for c in record["crs"]]
        code, _, err = self.cli("foreman", "set", "local_foreman_v", "--epoch", 1, project=project)
        assert code == 0, err
        return self.ids[project]

    def record(self, project: str = "demo") -> dict:
        path = self.surface / "projects" / project / "changes" / "4-batch" / "batch.json"
        return json.loads(path.read_text("utf-8"))

    def cr(self, cid: str, project: str = "demo") -> dict:
        return next(c for c in self.record(project)["crs"] if c["id"] == cid)

    def take(self, cid: str, *args: object, project: str = "demo"):
        return self.cli("take", cid, "--epoch", 1, *args, project=project)

    def away(self, cid: str, machine: str, *args: object, project: str = "demo"):
        return self.take(cid, "--environment", machine, "--why", "needs Xcode", *args,
                         project=project)

    def due(self, project: str = "demo") -> list[str]:
        code, out, err = self.cli("next", "--epoch", 1, project=project)
        assert code == 0, err
        return out


def refused(case: Case, result, needle: str, name: str, project: str = "demo") -> None:
    code, out, err = result
    check(name, code == 2 and needle in err, f"exit {code}: {err} {out[:3]}")


# ------------------------------------------------------------------ cases

def c1(head: Path) -> None:
    case = Case("c1", head, EXAMPLE)
    code, out, err = case.cli("environments")
    want = ["Battle Station [windows]: 0 of 2 held, 2 free; the main machine",
            "Mac [mac, gpu]: 0 of 1 held, 1 free; logged in; "
            "my laptop, often closed in the evening, no CUDA"]
    check("C1 the specification's example is read as written", code == 0 and out == want,
          f"{code} {out} {err}")
    bad = [
        ("no name", "  - slots: 1\n", 2, 'an entry has no "name"'),
        ("names equal but for case", "  - name: Mac\n    slots: 1\n  - name: mAC\n    slots: 1\n",
         4, "described twice"),
        ("no slots", "  - name: Mac\n", 2, 'has no "slots"'),
        ("slots not a number", "  - name: Mac\n    slots: many\n", 3, '"slots" is a whole number'),
        ("slots negative", "  - name: Mac\n    slots: -1\n", 3, '"slots" is a whole number'),
        ("two main", "  - name: A\n    main: yes\n    slots: 1\n  - name: B\n    main: yes\n"
                     "    slots: 1\n", 6, "one entry at most"),
        ("unknown key", "  - name: Mac\n    slots: 1\n    load: 3\n", 4, 'unknown key "load"'),
        ("tags not a list", "  - name: Mac\n    slots: 1\n    tags: gpu\n", 4, "list of words"),
        ("main not yes", "  - name: Mac\n    slots: 1\n    main: maybe\n", 4, '"main" is yes'),
    ]
    for label, body, line, said in bad:
        case.describe("environments:\n" + body)
        code, out, err = case.cli("environments")
        check(f"C1 wrong form refused with file and line: {label} (line {line})",
              code != 0 and f"chantier.yaml:{line}: " in err and said in err, f"{code} {err} {out}")
    case.describe("environments:\n  - name: Mac\n    slots: many\n")
    case.describe("")
    ids = case.open("ab")
    case.describe("environments:\n  - name: Mac\n    slots: many\n")
    code, out, err = case.take(ids[0])
    check("C1 a `take` under a malformed key is refused and records nothing",
          code != 0 and "chantier.yaml:3: " in err and case.cr(ids[0])["status"] == "queued",
          f"{code} {err}")
    case.describe("")
    proj = case.surface / "projects" / "demo" / "chantier.yaml"
    proj.write_text(EXAMPLE, encoding="utf-8")
    code, out, err = case.cli("environments")
    check("C1 in a project's file on a surface the key is refused",
          code != 0 and "chantier.yaml:1: environments: set in the planning surface's root" in err,
          f"{code} {err} {out}")
    proj.unlink()
    case.describe(EXAMPLE, 4)
    code, out, err = case.cli("playbook")
    check("C1 `playbook` accepts the key beside `surface`", code == 0, err)
    before = (case.surface / "chantier.yaml").read_text("utf-8")
    code, out, err = case.cli("models", "set", "coder", "claude-sonnet-5", "--surface",
                              "--host", "claude")
    after = (case.surface / "chantier.yaml").read_text("utf-8")
    check("C1 `models set --surface` keeps the hand-written `environments` block",
          code == 0 and before.split("surface:")[0] in after, f"{code} {err} {after}")

    solo = SCRATCH / "solo"
    rmtree(solo)
    repo_init(solo)
    env = env_for(head, solo)
    env["CHANTIER_CONFIG_HOME"] = str(solo / ".cfg")
    (solo / "chantier.yaml").write_text(EXAMPLE, encoding="utf-8")
    (solo / "AGENTS.md").write_text("# rules\n", encoding="utf-8")
    run(["init"], solo, env, "solo")
    code, out, err = run(["environments"], solo, env, "solo")
    check("C1 in a repository that plans for itself the key works",
          code == 0 and len(out) == 2 and out[0].startswith("Battle Station [windows]: 0 of 2"),
          f"{code} {out} {err}")
    (solo / "chantier.yaml").unlink()
    code, out, err = run(["environments"], solo, env, "solo")
    check("C1/C5 with nothing described `environments` says so and names the key",
          code == 0 and len(out) == 1 and "add the key environments to" in out[0],
          f"{code} {out} {err}")


def normalise(lines: list[str], case: Case) -> list[str]:
    out = []
    for line in lines:
        for a, b in ((str(case.root).replace("\\", "\\\\"), "<case>"), (str(case.root), "<case>"), (case.root.as_posix(), "<case>"),
                     (str(case.tree), "<tree>"), (case.tree.as_posix(), "<tree>"),
                     (str(P), "<p>"), (P.as_posix(), "<p>"), (str(T), "<t>"), (T.as_posix(), "<t>")):
            line = line.replace(a, b)
        line = re.sub(r"\d{4}-\d\d-\d\d[T ]\d\d:\d\d(:\d\d(\.\d+)?)?(Z|\+\d\d:\d\d)?", "<time>", line)
        line = re.sub(r"\b\d\d:\d\d(:\d\d)?\b", "<hm>", line)
        line = re.sub(r"\b\d{6}-\d{4}\b", "<stamp>", line)
        line = re.sub(r"\b[0-9a-f]{7,40}\b", "<sha>", line)
        line = re.sub(r"\b\d+ ?(s|min) ago\b", "<ago>", line)
        out.append(line)
    return out


def nothing_flow(build: str, tree: Path, limit: int | None) -> list[str]:
    n = f"n{build}{limit or 0}"
    case = Case(n, tree, "", limit)
    ids = case.open("abc", slots=4)
    seen: list[str] = []
    steps = [("take", ids[0], "--epoch", 1, "--environment", "Mac"), ("take", ids[1], "--epoch", 1),
             ("take", ids[2], "--epoch", 1, "--environment", "Nope"), ("next", "--epoch", 1),
             ("status",)]
    for step in steps:
        code, out, err = case.cli(*step)
        seen += [f"$ {' '.join(map(str, step))} -> {code}", *out, *err.splitlines()]
    seen += json.dumps(case.record(), indent=1, sort_keys=True).splitlines()
    return normalise(seen, case)


def c2(head: Path, base: Path) -> None:
    for limit in (None, 4):
        before = nothing_flow("b", base, limit)
        after = nothing_flow("h", head, limit)
        # the one wording the specification changes (section 5): the take line gains the wait
        wording = ("a hold, a park or a wait for an environment keeps", "a hold or a park keeps")
        changed = sum(wording[0] in x for x in after)
        diff = [f"{a!r} != {b!r}" for a, b in zip(before, after) if a != b.replace(*wording)]
        log(f"    [c2 {limit}] lines carrying the specification's new take wording at the head: {changed}")
        label = f"C2 none described, surface.slots {limit or 'not set'}"
        check(f"{label}: take, refusal, next, status and record as at the base",
              len(before) == len(after) and not diff,
              f"{len(before)} vs {len(after)} lines: {diff[:8]}")
        (HERE / "evidence" / f"nothing-described-{limit or 'nolimit'}-base.txt").write_text(
            "\n".join(before) + "\n", encoding="utf-8")
        (HERE / "evidence" / f"nothing-described-{limit or 'nolimit'}-head.txt").write_text(
            "\n".join(after) + "\n", encoding="utf-8")

    case = Case("c2a", head, envs())
    a, b, c, d, e, f, g = case.open("abcdefg")
    check("C2 2+2+1: two on the main machine", case.take(a)[0] == 0 and case.take(b)[0] == 0)
    refused(case, case.take(c), f"no slot on PC for {c}: 2 of 2 (demo 2); other environments: "
            "Box 2 of 2 free, Mac 1 of 1 free [mac, gpu]", "C2 full main machine refuses, naming the others")
    check("C2 the others take (Box twice, Mac once)",
          case.away(c, "Box")[0] == 0 and case.away(d, "Box")[0] == 0 and case.away(e, "mac")[0] == 0)
    check("C2 a name typed in another case records the described name",
          case.cr(e).get("environment") == "Mac", str(case.cr(e).get("environment")))
    before = case.record()
    refused(case, case.away(f, "Mac"), f"no slot on Mac for {f}: 1 of 1 (demo 1); other environments: "
            "PC 0 of 2 free [windows], Box 0 of 2 free", "C2 full Mac refuses")
    refused(case, case.away(f, "Box"), f"no slot on Box for {f}: 2 of 2", "C2 full Box refuses")
    check("C2 the refusals recorded nothing", case.record() == before)
    code, out, _ = case.cli("environments")
    check("C2 `environments` counts 2, 2 and 1 held", code == 0
          and [re.search(r"(\d+ of \d+) held", x)[1] for x in out] == ["2 of 2", "2 of 2", "1 of 1"], str(out))

    case = Case("c2b", head, envs(), 4)
    a, b, c, d, e = case.open("abcde")
    check("C2 2+2+1 with surface.slots 4: four Drivers",
          case.take(a)[0] == 0 and case.take(b)[0] == 0 and case.away(c, "Box")[0] == 0
          and case.away(d, "Box")[0] == 0)
    before = case.record()
    refused(case, case.away(e, "Mac"), "no surface slot for",
            "C2 the fifth is refused by the surface, though the Mac is free")
    check("C2 and nothing is recorded", case.record() == before)

    case = Case("c2c", head, envs(mac=0))
    a, b = case.open("ab")
    refused(case, case.away(a, "Mac"), f"no slot on Mac for {a}: 0 of 0", "C2 a machine at 0 slots takes no one")
    check("C2 the CR stays queued", case.cr(a)["status"] == "queued")


def c3(head: Path) -> None:
    yaml = envs(mac=1)
    base = Case("c3", head, yaml)
    mine = base.open("a")
    theirs = base.open("x", project="other")
    # keep the opened state, then race it several times
    snap = SCRATCH / "c3s"
    rmtree(snap)
    shutil.copytree(base.root, snap)
    wins: list[str] = []
    bad: list[str] = []
    for n in range(10):
        rmtree(base.root)
        shutil.copytree(snap, base.root)
        procs = []
        for project, cid in (("demo", mine[0]), ("other", theirs[0])):
            args = [sys.executable, "-m", "chantier", "--project", base.surface / "projects" / project,
                    "take", cid, "--epoch", "1", "--environment", "Mac", "--why", "needs Xcode"]
            procs.append((project, cid, subprocess.Popen(
                [str(a) for a in args], cwd=base.surface, env=base.env, stdout=subprocess.PIPE,
                stderr=subprocess.PIPE, text=True, encoding="utf-8")))
        got = []
        for project, cid, p in procs:
            out, err = p.communicate(timeout=180)
            got.append((project, cid, p.returncode, out, err))
            log(f"$ [c3 round {n}] {project} take {cid} --environment Mac -> exit {p.returncode}: "
                f"{(out.splitlines() or err.splitlines() or [''])[0]}")
        ok = [g for g in got if g[2] == 0]
        no = [g for g in got if g[2] == 2 and "no slot on Mac for" in g[4] and "1 of 1" in g[4]]
        working = [p for p, c, *_ in got if base.cr(c, p)["status"] == "working"]
        if len(ok) == 1 and len(no) == 1 and working == [ok[0][0]]:
            wins.append(ok[0][0])
        else:
            bad.append(str([(g[0], g[2], g[4][-200:]) for g in got]) + str(working))
    check(f"C3 two projects at once for the Mac's last slot: exactly one gets it, 10 rounds "
          f"(demo {wins.count('demo')}, other {wins.count('other')})", len(wins) == 10, str(bad[:3]))

    case = Case("c3q", head, envs(pc=1))
    a, b = case.open("ab")
    (x,) = case.open("x", project="other")
    code, _, err = case.cli("order", "qa", "--note", "test it", project="other")
    check("C3 a QA order opens while the main machine has a slot", code == 0, err)
    refused(case, case.take(a), f"no slot on PC for {a}: 1 of 1 (other 1)",
            "C3 the open QA order of another project counts on the main machine")
    code, out, _ = case.cli("environments")
    check("C3 `environments` shows it held", code == 0 and out[0].startswith("PC [windows]: 1 of 1 held"), str(out))
    refused(case, case.cli("order", "qa", "--note", "mine"), "no slot on PC for a QA driver",
            "C3 `order qa` is refused when the main machine is full")
    code, _, err = case.away(a, "Mac")
    check("C3 the QA order holds no slot elsewhere", code == 0, err)


def c4(head: Path) -> None:
    case = Case("c4", head, envs() + "  - name: Ghost\n    slots: 1\n")
    (a,) = case.open("a")
    before = case.record()
    where = (case.surface / "chantier.yaml").name
    code, _, err = case.away(a, "Old")
    check("C4 a logged-in name that is not described is refused, with the key to add",
          code == 2 and "Old is not described: add it under environments in " in err and where in err
          and "(name, slots)" in err, f"{code} {err}")
    code, _, err = case.away(a, "Ghost")
    check("C4 a described name that never logged in keeps the first CR's refusal",
          code == 2 and "Ghost has not logged in for demo (logged in: Box, Mac, Old): on it, in its clone, run "
          "chantier login <link> --environment Ghost --project demo" in err, f"{code} {err}")
    code, _, err = case.away(a, "Nope", "--later")
    check("C4 `--later` refuses a name not described too", code == 2 and "Nope is not described" in err, err)
    check("C4 nothing recorded", case.record() == before)


def c5(head: Path) -> None:
    spec = {"b": "# B\n\nmachine: gpu\n\nDo b.\n",
            "a": "# A\n\n```\nmachine: quoted\n```\n\n## Later\n\nmachine: later\n"}
    outs = []
    for name, tags in (("c5", "mac, gpu"), ("c5n", "mac")):
        case = Case(name, head, envs(mac_tags=tags))
        a, b = case.open("ab", spec=spec)
        out = case.due()
        outs.append(normalise(out, case))
        if name == "c5":
            code, listed, _ = case.cli("environments")
            lines = ["PC [windows]: 0 of 2 held, 2 free; the main machine",
                     "Box: 0 of 2 held, 2 free; logged in",
                     "Mac [mac, gpu]: 0 of 1 held, 1 free; logged in; "
                     "my laptop, often closed in the evening, no CUDA"]
            check("C5 `environments` shows tags, sentence, slots held and free, and the login", listed == lines,
                  str(listed))
            check("C5 `next --epoch` ends with the `machine:` line and the same lines",
                  out[-5:] == [f"{b} machine: gpu", "environments:", *lines], str(out[-6:]))
            check("C5 a `machine:` quoted in a code block or in a later section is not a need",
                  not any(x.startswith(f"{a} machine:") for x in out), str(out))
            words = re.compile(r"recommend|suggest|prefer|best|should (use|take|run)", re.I)
            check("C5 no text recommends a machine",
                  not [x for x in [*out, *listed] if words.search(x)], str(out))
            case.describe(envs(mac=0, box=0, pc=2))
    a_lines = [x.replace(", gpu]", "]") for x in outs[0]]
    check("C5 a tag and a need of one word change neither the order nor the result", a_lines == outs[1],
          str([p for p in zip(a_lines, outs[1]) if p[0] != p[1]]))


def c6(head: Path) -> None:
    case = Case("c6", head, envs(pc=3))
    a, b, c, d = case.open("abcd")
    for label, args in (("no --why", ()), ("a blank --why", ("--why", "   "))):
        code, _, err = case.take(a, "--environment", "Mac", *args)
        check(f"C6 elsewhere with {label} is a usage error that gives the form",
              code == 1 and 'a take elsewhere gives its reason: `take <cr> --environment <name> '
              '--why "<reason>" --epoch <n>`' in err and case.cr(a)["status"] == "queued", f"{code} {err}")
    code, out, err = case.take(a)
    check("C6 on the main machine with no name: no reason asked, no line", code == 0
          and not any(x.startswith("started ") for x in out), err)
    code, out, err = case.take(b, "--environment", "pc", "--why", "because")
    check("C6 on the main machine by its name: no line, recorded as the main machine",
          code == 0 and not any(x.startswith("started ") for x in out)
          and case.cr(b).get("environment") is None, f"{err} {out[:3]}")
    code, out, err = case.take(c, "--environment", "Mac", "--why", "needs\nthe   GPU")
    check("C6 elsewhere prints the ask line, the reason on one line",
          code == 0 and out[1] == f"started {c} -> Mac: needs the GPU", f"{err} {out[:4]}")
    code, _, err = case.take("stack", "--environment", "Mac", "--why", "x")
    check("C6 `take stack --environment` is still refused", code == 2 and "only a CR Driver goes elsewhere" in err, err)
    code, _, err = case.take(d, "--later", "--environment", "Mac")
    check("C6 `--later` without `--why` is a usage error with its form",
          code == 1 and "--later goes with a CR, its machine and why" in err, f"{code} {err}")
    code, _, err = case.take(d, "--later", "--why", "x")
    check("C6 `--later` without `--environment` is a usage error", code == 1, f"{code} {err}")


def c7(head: Path) -> None:
    case = Case("c7", head, envs())
    one, two, three, four, five = case.open("abcde")
    check("C7 the Mac's slot is taken", case.away(one, "Mac")[0] == 0)
    held = lambda: sum(c["status"] == "working" for c in case.record()["crs"])  # noqa: E731
    for cid, machine in ((two, "Mac"), (three, "Box")):
        code, out, err = case.away(cid, machine, "--later")
        check(f"C7 `--later` on {machine} prints the ask", code == 0 and out == [f"{cid} waits for {machine}: needs Xcode"],
              f"{code} {out} {err}")
    check("C7 `--later` takes no slot and keeps the status",
          held() == 1 and case.cr(two)["status"] == "queued" and case.cr(three)["status"] == "queued")
    code, listed, _ = case.cli("environments")
    check("C7 `environments` shows no slot held by a wait",
          [re.search(r"(\d+) of", x)[1] for x in listed] == ["0", "0", "1"], str(listed))
    out = case.due()
    take = next((x for x in out if x.startswith("due: a free slot")), "")
    check("C7 `next` goes on with the following CRs, not the waiting ones",
          four in take and five in take and two not in take and three not in take, take)
    check("C7 it shows the wait on the full machine with its reason", f"{two} waits for Mac: needs Xcode" in out, str(out))
    check("C7 it asks to check the machine that was not full",
          any(x.startswith(f"due: {three} waits for Box: needs Xcode. Check that machine by the host's means")
              and f'take {three} --environment Box --why "<reason>"' in x for x in out), str(out))
    check("C7 and again at the next heartbeat", any(x.startswith(f"due: {three} waits for Box") for x in case.due()))
    code, status, _ = case.cli("status")
    check("C7 `status` shows the wait", any(f"waits for Mac: needs Xcode" in x for x in status)
          and any("waits for Box: needs Xcode" in x for x in status), "\n".join(status))
    code, _, err = case.away(one, "Mac", "--later")
    check("C7 `--later` on a working CR is refused", code == 2 and "only a queued or blocked CR waits" in err, err)
    code, _, err = case.cli("handback", one, "blocked", "stopped", "--lease", case.leases[one])
    if code:  # the Driver is elsewhere: hand back from its machine needs the Board
        log("    (handback from the main machine refused for a CR elsewhere; see the remote part)")
    check("C7 handback from the main machine of a CR elsewhere is refused (CR-681)", code != 0, err)
    check("C7 `take --later` on a CR waiting is repeatable", case.away(two, "Mac", "--later")[0] == 0)
    for cid in (two, three):
        code, _, err = case.take(cid)
        check(f"C7 a later `take` of {cid} (main machine) ends its wait",
              code == 0 and not case.cr(cid).get("environment_wait"), err)

    # a slot frees on the main machine
    case = Case("c7b", head, envs(pc=1))
    one, two, three = case.open("abc")
    assert case.take(one)[0] == 0
    code, out, err = case.take(two, "--environment", "PC", "--later", "--why", "needs the windows box")
    check("C7 a CR may wait for the main machine", code == 0 and out == [f"{two} waits for PC: needs the windows box"], err)
    code, _, err = case.cli("handback", one, "blocked", "stopped", "--lease", case.leases[one])
    assert code == 0, err
    out = case.due()
    take = next((x for x in out if x.startswith("due: a free slot")), "")
    check("C7 `next` names it again when a slot frees there",
          f"{two} (a slot freed on PC)" in take and f'take {two} --environment PC --why "<reason>"' in take, str(out))
    case.describe("")
    code, _, err = case.take(three, "--environment", "Mac", "--later", "--why", "x")
    check("C7 `--later` with nothing described is refused, naming the key",
          code == 2 and "--later: no environment is described: add the key environments to" in err, err)


def c8(head: Path) -> None:
    for name, waits in (("c8", True), ("c8c", False)):
        case = Case(name, head, envs(), 1)
        a, b = case.open("ab")
        assert case.take(a)[0] == 0
        time.sleep(2)  # so demo's last take is older than the other batch: demo ranks first
        (x,) = case.open("x", project="other")
        if waits:
            code, _, err = case.away(b, "Mac", "--later")
            assert code == 0, err
        code, _, err = case.cli("handback", a, "blocked", "stopped", "--lease", case.leases[a])
        assert code == 0, err
        store = case.root / "surface" / ".git" / "chantier" / "surface-slots.json"
        kept = store.read_text("utf-8") if store.exists() else ""
        log(f"    [{name}] surface-slots.json: {kept}")
        journal = case.surface / "projects" / "other" / "changes" / "forge-journal.jsonl"
        told = journal.read_text("utf-8") if journal.exists() else ""
        if waits:
            check("C8 a waiting CR gets no reservation of the freed slot: it goes to the other project",
                  '"demo"' not in kept and "surface-slot@1" in told, f"{kept} {told}")
            code, out, err = case.take(x, project="other")
            check("C8 and the other project takes it", code == 0, err)
        else:
            check("C8 control, no `--later`: demo ranks first, the freed slot stays demo's and the "
                  "other project is told nothing", '"demo"' in kept and "surface-slot@1" not in told,
                  f"{kept} {told}")
            code, _, err = case.take(x, project="other")
            check("C8 control: and the other project is refused it", code == 2 and "reserved for demo" in err, err)


def c9(head: Path) -> None:
    case = Case("c9", head, envs())
    a, b, c = case.open("abc")
    assert case.take(a)[0] == 0 and case.take(b)[0] == 0
    case.describe("environments:\n  - name: PC\n    main: yes\n    slots: 1\n")
    refused(case, case.take(c), "2 of 1 (demo 2)", "C9 slots lowered under the running number refuse the next take")
    out = case.due()
    check("C9 both Drivers keep working", [case.cr(x)["status"] for x in (a, b, c)] == ["working", "working", "queued"])
    check("C9 no `take` is due, and `next` says why",
          not any(x.startswith("due: a free slot") for x in out)
          and any("no environment has a free slot (PC 0 of 1 free)" in x for x in out), str(out))
    code, _, err = case.take(a, "--note", "resume: stuck", "--reclaim")
    check("C9 a new Driver for a CR already working there passes", code == 0, err)


def before_new(head: Path, base: Path) -> None:
    case = Case("bb", base, "")
    (a,) = case.open("a")
    code, _, err = case.cli("environments")
    check("before: no `environments` command at the base", code != 0 and "invalid choice" in err, f"{code} {err}")
    for flag in (("--why", "x"), ("--later",)):
        code, _, err = case.take(a, "--environment", "Mac", *flag)
        check(f"before: `take {flag[0]}` unknown at the base", code != 0 and "unrecognized arguments" in err, f"{code} {err}")
    case.describe(envs(mac=0))
    code, out, err = case.take(a, "--environment", "Mac")
    check("before: the base does not limit a machine described at 0 slots", code == 0
          or "environments" in err, f"{code} {err} {out[:2]}")


def cases(head: Path, base: Path) -> None:
    (HERE / "evidence").mkdir(exist_ok=True)
    for fn in (c1, c3, c4, c5, c6, c7, c8, c9):
        try:
            fn(head)
        except Exception as e:  # noqa: BLE001 - a case that breaks is a failure to read
            check(f"{fn.__name__} ran", False, repr(e))
    for fn in (c2, before_new):
        try:
            fn(head, base)
        except Exception as e:  # noqa: BLE001
            check(f"{fn.__name__} ran", False, repr(e))


# ------------------------------------------------------------------ the configuration readers

def config_views(head: Path) -> None:
    """`models`, `models set` and the data of the board's Configuration page (`config.get` returns
    `edit.config_view`) with and without environments described."""
    for label, yaml in (("nothing described", ""), ("environments described", EXAMPLE)):
        case = Case("cfg", head, yaml)
        code, out, err = case.cli("models", "coder", "--host", "claude")
        check(f"`models`, {label}", code == 0, f"exit {code}: {err.strip().splitlines()[-1:]}")
        proj = case.surface / "projects" / "demo" / "chantier.yaml"
        code, out, err = case.cli("models", "set", "coder", "claude-sonnet-5", "--host", "claude")
        check(f"`models set` (the project's file), {label}", code == 0,
              f"exit {code}: {err.strip().splitlines()[-1:]}; the project's file written anyway: {proj.exists()}")
        before = (case.surface / "chantier.yaml").read_text("utf-8") if yaml else ""
        code, out, err = case.cli("models", "set", "coder", "claude-sonnet-5", "--surface",
                                  "--host", "claude")
        root = case.surface / "chantier.yaml"
        after = root.read_text("utf-8") if root.exists() else ""
        log(f"    surface root chantier.yaml after `models set --surface`:")
        for line in after.splitlines():
            log(f"      {line}")
        check(f"`models set --surface`, {label}", code == 0,
              f"exit {code}: {err.strip().splitlines()[-1:]}; the block kept: {before in after}; written: {after != before}")

    solo = SCRATCH / "solo"
    rmtree(solo)
    repo_init(solo)
    env = env_for(head, solo)
    env["CHANTIER_CONFIG_HOME"] = str(solo / ".cfg")
    (solo / "AGENTS.md").write_text("# rules\n", encoding="utf-8")
    run(["init"], solo, env, "solo")
    for label, yaml in (("nothing described", ""), ("environments described", EXAMPLE)):
        if yaml:
            (solo / "chantier.yaml").write_text(yaml, encoding="utf-8")
        code, out, err = run(["models", "coder", "--host", "claude"], solo, env, "solo")
        check(f"`models` in a repository that plans for itself, {label}", code == 0,
              f"exit {code}: {err.strip().splitlines()[-1:]}")


# ------------------------------------------------------------------ C10, through the board

def remote(head: Path) -> None:
    surface = T / "surface"
    case = Case.__new__(Case)
    case.name, case.tree, case.root, case.surface = "c10", head, T, surface
    case.env, case.leases, case.ids = env_for(head, T), {}, {}
    case.describe("environments:\n  - name: PC\n    main: yes\n    slots: 2\n"
                  "  - name: Mac\n    tags: [mac]\n    slots: 1\n")
    spec = {t: f"# {t.upper()}\n\nmachine: needs Xcode\n\nDo {t}.\n" for t in "ab"}
    first, second, third = case.open("abc", spec=spec)
    mac = env_for(head, T, "m/Mac-config", "uuid-Mac")
    code, out, err = case.away(first, "Mac")
    check("C10 a first CR runs on the Mac", code == 0 and out[1] == f"started {first} -> Mac: needs Xcode", err)
    refused(case, case.away(second, "Mac"), f"no slot on Mac for {second}: 1 of 1", "C10 the second is refused there")
    code, out, err = case.away(second, "Mac", "--later")
    said = case.due()
    take = next((x for x in said if x.startswith("due: a free slot")), "")
    check("C10 the second waits with `--later`; `next` names the third",
          code == 0 and third in take and second not in take and f"{second} waits for Mac: needs Xcode" in said, str(said))
    code, _, err = case.take(third)
    check("C10 the third runs on the main machine", code == 0, err)
    code, out, err = run(["handback", first, "blocked", "stopped here", "--lease", case.leases[first]],
                         T / "m" / "Mac", mac, "c10 on the Mac's clone")
    check("C10 the first hands back from the Mac, through the Board", code == 0, f"{err} {out}")
    said = case.due()
    check("C10 the second is named again",
          any(x.startswith("due: a free slot") and f"{second} (a slot freed on Mac)" in x for x in said)
          and f"{second} machine: needs Xcode" in said, str(said))
    code, out, err = case.away(second, "Mac")
    check("C10 and taken there, which ends the wait",
          code == 0 and case.cr(second)["status"] == "working" and not case.cr(second).get("environment_wait"), err)


def main() -> None:
    part, args = sys.argv[1], sys.argv[2:]
    (HERE / "evidence").mkdir(exist_ok=True)
    try:
        if part == "setup":
            setup(Path(args[0]))
        elif part == "login":
            login(Path(args[0]), args[1])
        elif part == "config":
            config_views(Path(args[0]))
        elif part == "remote":
            remote(Path(args[0]))
        else:
            cases(Path(args[0]), Path(args[1]))
    finally:
        (HERE / f"flow-{part}.log").write_text("\n".join(LOG) + "\n", encoding="utf-8")
        if RESULTS:
            print(f"{sum(ok for _, ok, _ in RESULTS)}/{len(RESULTS)} passed")


if __name__ == "__main__":
    main()
