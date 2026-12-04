"""Verifier harness for CR-564: the real `chantier` command (a subprocess of `python -m chantier`)
on throwaway repositories under `work/scratch/v`, with the code of a given plugin root (the pushed
head's worktree, or the detached base). The forge is a fake `glab` first on PATH, so `ship` makes its
own real read; the gate and the verdict are the real `gate` and `verdict` commands.

Run with the worktree's .venv python: `python -I harness.py <flow|variants|matrix|cards>`."""

from __future__ import annotations

import base64
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CR_FOLDER = HERE.parents[1]
SCRATCH = CR_FOLDER / "work" / "scratch" / "v"
EVIDENCE = HERE / "evidence"
HEAD_ROOT = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-33-CR-564")
BASE_ROOT = SCRATCH / "base"
PR_B = "https://gitlab.example.com/acme/demo/-/merge_requests/7"
PR_A = "https://gitlab.example.com/acme/demo/-/merge_requests/6"
GAP = "- No Linux run: none at hand."


def body(under: str) -> str:
    return (
        f"## Summary\n\n- A change.\n\n## Known gaps\n\n{under}\n\n"
        "<details>\n<summary>Details</summary>\n\n## Test plan\n\n- [ ] CI\n\n</details>\n"
    )


def drop(folder: Path) -> None:
    def writable(func, path, _):
        os.chmod(path, stat.S_IWRITE)
        func(path)

    if folder.exists():
        shutil.rmtree(folder, onexc=writable)


def sh(*args: str, cwd: Path) -> str:
    return subprocess.run(
        args, cwd=cwd, check=True, capture_output=True, text=True, encoding="utf-8"
    ).stdout.strip()


def git(*args: str, cwd: Path) -> str:
    return sh("git", "-c", "user.name=t", "-c", "user.email=t@example.com",
              "-c", "core.longpaths=true", *args, cwd=cwd)


class World:
    def __init__(self, name: str, plugin: Path):
        self.root = SCRATCH / name
        drop(self.root)
        self.demo = self.root / "demo"
        self.plugin = plugin
        self.src = plugin / "skills" / "chantier" / "scripts" / "cli" / "src"
        self.lines: list[str] = []
        env = {
            k: v
            for k, v in os.environ.items()
            if not k.upper().startswith(
                ("CHANTIER_", "T3CODE_", "CLAUDE", "COPILOT_", "AI_AGENT", "GIT_")
            )
        }
        path_key = next(k for k in env if k.upper() == "PATH")
        env[path_key] = f"{self.root / 'bin'}{os.pathsep}{env[path_key]}"
        env |= {
            "CHANTIER_HOST": "claude",
            "CLAUDE_CODE_ENTRYPOINT": "claude-desktop",
            "CLAUDE_CODE_SESSION_ID": "uuid-verifier-scratch",
            "CHANTIER_CLAUDE_PROJECTS": str(self.root / "claude-projects"),
            "CHANTIER_SKILL_DIR": str(plugin / "skills" / "chantier"),
            "CHANTIER_PLUGIN_ROOT": str(plugin),
            "CHANTIER_CONFIG_HOME": str(self.root / "cfg"),
            "HOME": str(self.root / "home"),
            "USERPROFILE": str(self.root / "home"),
            "PYTHONPATH": str(self.src),
            "PYTHONDONTWRITEBYTECODE": "1",
            "PYTHONUTF8": "1",
        }
        for d in ("home", "bin"):
            (self.root / d).mkdir(parents=True)
        self.env = env
        self.forge_file = self.root / "forge.json"
        fake = self.root / "bin" / "glab.py"
        fake.write_text(
            "import json, sys\n"
            f"state = json.load(open({str(self.forge_file)!r}))\n"
            "if state.get('fail'):\n"
            "    print('403 Forbidden: cannot read the merge request', file=sys.stderr)\n"
            "    sys.exit(1)\n"
            "n = next((a.rsplit('/', 1)[1] for a in sys.argv if '/merge_requests/' in a), '0')\n"
            "mr = state.get(n, {'target_branch': 'main', 'draft': False})\n"
            "print(json.dumps({'iid': int(n), 'state': 'opened', 'sha': '0' * 40, **mr}))\n",
            encoding="utf-8",
        )
        (self.root / "bin" / "glab.cmd").write_text(
            f'@echo off\r\n"{sys.executable}" "{fake}" %*\r\n', encoding="utf-8"
        )
        self.forge_set()

    # forge, processes, records
    def forge_set(self, fail: bool = False, **mrs) -> None:
        state = {"fail": fail, **{k.lstrip("n"): v for k, v in mrs.items()}}
        self.forge_file.write_text(json.dumps(state), encoding="utf-8")

    def py(self, *argv: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, *argv], cwd=self.demo, env=self.env,
            capture_output=True, text=True, encoding="utf-8",
        )

    def run(self, *args: str) -> subprocess.CompletedProcess[str]:
        return self.py("-m", "chantier", *args)

    def cli(self, *args: str) -> str:
        done = self.run(*args)
        assert done.returncode == 0, (args, done.returncode, done.stdout, done.stderr)
        return done.stdout

    @property
    def planning(self) -> Path:
        return self.demo / ".agents" / "changes"

    def record(self) -> dict:
        return json.loads((self.planning / "4-batch" / "batch.json").read_text(encoding="utf-8"))

    def cr(self, cid: str) -> dict:
        return next(c for c in self.record()["crs"] if c["id"] == cid)

    def events(self, kind: str, cid: str) -> list[dict]:
        path = self.planning / "4-batch" / "events.jsonl"
        found = [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines()]
        return [e for e in found if e["kind"] == kind and e.get("cr") == cid]

    def digest(self) -> dict[str, str]:
        return {
            p.relative_to(self.planning).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(self.planning.rglob("*"))
            if p.is_file() and not p.name.endswith(".lock")
        }

    # output
    def clean(self, text: str) -> str:
        pairs = [(self.demo, "<demo>"), (self.root, "<run>"), (self.plugin, "<plugin>")]
        for path, name in pairs:
            for form in (str(path), path.as_posix()):
                text = re.sub(re.escape(form), name, text, flags=re.I)
        return text

    def say(self, text: str = "") -> None:
        self.lines.append(self.clean(text))

    # setup: a stack of two CRs, both pushed, shipped, gated and verified at their heads
    def setup(self) -> None:
        self.demo.mkdir()
        origin = self.root / "origin.git"
        sh("git", "init", "-q", "--bare", "-b", "main", str(origin), cwd=self.root)
        sh("git", "init", "-q", "-b", "main", ".", cwd=self.demo)
        sh("git", "config", "core.longpaths", "true", cwd=self.demo)
        sh("git", "config", "user.name", "t", cwd=self.demo)
        sh("git", "config", "user.email", "t@example.com", cwd=self.demo)
        loaded = self.py("-c", "import chantier; print(chantier.__file__)").stdout.strip()
        assert Path(loaded).resolve().is_relative_to(self.src.resolve()), loaded
        self.loaded = loaded
        (self.demo / "AGENTS.md").write_text("# Project instructions\n", encoding="utf-8")
        (self.demo / "chantier.yaml").write_text(
            "long_gate:\n  commands:\n    scenario: git --version\n", encoding="utf-8"
        )
        (self.demo / ".gitignore").write_text(".agents/\n", encoding="utf-8")
        git("add", "AGENTS.md", "chantier.yaml", ".gitignore", cwd=self.demo)
        git("commit", "-qm", "init", cwd=self.demo)
        sh("git", "remote", "add", "origin", str(origin), cwd=self.demo)
        git("push", "-q", "-u", "origin", "main", cwd=self.demo)
        folders = []
        for title in ("Cr a", "Cr b"):
            filed = self.cli("file", title).splitlines()[0]
            folder = self.demo / filed.removeprefix("filed ").split(";")[0]
            (folder / "03-change-spec.md").write_text(f"# {title}\n\nDo it.\n", encoding="utf-8")
            folders.append(str(folder))
        self.cli("open", *folders, "--default-branch", "main", "--mode", "stack")
        self.env["CHANTIER_BATCH"] = self.record()["id"]
        self.cli("foreman", "set", "local_foreman_v", "--epoch", "1")
        self.ids = [c["id"] for c in self.record()["crs"]]
        self.lease = {}
        for cid in self.ids:
            self.lease[cid] = re.search(r"lease (\d+)", self.cli("take", cid, "--epoch", "1"))[1]
        a, b = self.record()["crs"]
        self.branch_a, self.branch_b = a["branch"], b["branch"]
        wa, wb = Path(a["worktree"]), Path(b["worktree"])
        self.wt = {a["id"]: wa, b["id"]: wb}
        git("worktree", "add", "-q", "-b", a["branch"], str(wa), "main", cwd=self.demo)
        (wa / "a.txt").write_text("a\n", encoding="utf-8")
        git("add", "a.txt", cwd=wa)
        git("commit", "-qm", "A", cwd=wa)
        git("push", "-q", "origin", a["branch"], cwd=wa)
        git("worktree", "add", "-q", "-b", b["branch"], str(wb), a["branch"], cwd=self.demo)
        (wb / "b.txt").write_text("b\n", encoding="utf-8")
        git("add", "b.txt", cwd=wb)
        git("commit", "-qm", "B", cwd=wb)
        git("push", "-q", "origin", b["branch"], cwd=wb)
        self.forge_set(n6={"target_branch": "main", "draft": False},
                       n7={"target_branch": a["branch"], "draft": True})
        for cid, pr in zip(self.ids, (PR_A, PR_B), strict=True):
            self.cli("ship", cid, pr, "--lease", self.lease[cid])
            self.cli("gate", cid, "scenario", "--lease", self.lease[cid])
            work = self.work(cid)
            work.mkdir(parents=True, exist_ok=True)
            head = sh("git", "rev-parse", "HEAD", cwd=self.wt[cid])
            (work / "verify.md").write_text(f"Head: {head}\n\nVERIFIED\n", encoding="utf-8")
            self.cli("verdict", cid, "VERIFIED")

    def work(self, cid: str) -> Path:
        path = self.cr(cid)["path"]
        folder = Path(path)
        if not folder.is_absolute():
            folder = self.demo / path if path.startswith(".agents") else self.planning / path
        assert folder.is_dir(), folder
        return folder / "work"

    def save(self) -> None:
        self.snap = self.root / "snap"
        drop(self.snap)
        shutil.copytree(self.planning, self.snap)

    def restore(self) -> None:
        drop(self.planning)
        shutil.copytree(self.snap, self.planning)

    def set_body(self, cid: str, text: str | bytes | None) -> None:
        path = self.work(cid) / "pr-body.md"
        path.unlink(missing_ok=True)
        if text is not None:
            path.write_bytes(text if isinstance(text, bytes) else text.encode("utf-8"))

    def ship(self, cid: str, pr: str) -> str:
        return self.cli("ship", cid, pr, "--lease", self.lease[cid])

    def facts(self, cid: str) -> None:
        c = self.cr(cid)
        found = self.events("handback", cid)
        self.say(f"record: {cid} status={c['status']} lease={c.get('lease')}")
        self.say(f"handback events: {len(found)}" + "".join(f"; note: {e['note']}" for e in found))

    def handback(self, cid: str, text: str, *extra: str) -> subprocess.CompletedProcess[str]:
        more = "".join(f" {x!r}" if " " in x else f" {x}" for x in extra)
        self.say(f'$ chantier handback {cid} ready "{text}" --lease {self.lease[cid]}{more}')
        done = self.run("handback", cid, "ready", text, "--lease", self.lease[cid], *extra)
        for name, out in (("stdout", done.stdout), ("stderr", done.stderr)):
            for line in out.splitlines():
                self.say(f"{name}: {line}")
        self.say(f"exit: {done.returncode}")
        return done


def refused_lines(done: subprocess.CompletedProcess[str]) -> list[str]:
    return [x.removeprefix("error: ") for x in done.stderr.splitlines()
            if x.removeprefix("error: ").startswith("refused:")]


def causes(done: subprocess.CompletedProcess[str]) -> list[str]:
    return [
        "draft" if " is a draft on " in x
        else "gaps" if "Known gaps" in x
        else "dirty" if "uncommitted" in x
        else x
        for x in refused_lines(done)
    ]


def write_evidence(name: str, w: World, lines: list[str]) -> None:
    text = "\n".join(lines) + "\n"
    home = Path.home()
    for bad in (home.name, str(home), home.as_posix()):
        assert bad.lower() not in text.lower(), f"{name} names the user"
    EVIDENCE.mkdir(exist_ok=True)
    (EVIDENCE / name).write_text(text, encoding="utf-8", newline="\n")
    print(f"--- {name}")
    print(text)


def sha_of(root: Path) -> str:
    return git("rev-parse", "HEAD", cwd=root)


def flow() -> None:
    """Run 7's CR-104 shape, before (base) and after (head)."""
    for name, plugin, file in (("o", BASE_ROOT, "flow-before.txt"), ("n", HEAD_ROOT, "flow-after.txt")):
        w = World(name, plugin)
        w.setup()
        a, b = w.ids
        w.set_body(b, body(GAP))
        c = w.cr(b)
        w.say(f"CR-564, run 7's CR-104 shape, real `chantier` command, code at {sha_of(plugin)}")
        w.say(f"code loaded: {w.loaded}")
        w.say("setup: stack of two CRs; real ship (fake glab on PATH), gate and verdict at the head")
        w.say(f"recorded: pr={c['pr']} pr_draft={c.get('pr_draft')} pr_base={c.get('pr_base')}")
        w.say(f"default branch: main; lower CR's branch: {w.branch_a}")
        w.say(f"work/pr-body.md Known gaps: {GAP}")
        w.say()
        w.facts(b)
        before = w.digest()
        w.say()
        done = w.handback(b, PR_B)
        w.facts(b)
        after = w.digest()
        changed = sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))
        w.say(f"planning files changed by that call: {changed or 'none'} (of {len(before)} hashed)")
        if done.returncode:
            whole = f"{PR_B} draft on {w.branch_a}: waits for {a}; gaps: No Linux run: none at hand."
            w.say()
            w.handback(b, whole)
            w.facts(b)
        else:
            whole = f"{PR_B} draft on {w.branch_a}: waits for {a}; gaps: No Linux run: none at hand."
            w.say()
            w.say("the corrected text, after the accepted incomplete one:")
            w.handback(b, whole)
            w.facts(b)
        write_evidence(file, w, w.lines)
        drop(w.root)


def variants() -> None:
    """Each cause alone, the cases where nothing is refused, and the neighbours, real command."""
    for name, plugin, file in (("o", BASE_ROOT, "variants-before.txt"), ("n", HEAD_ROOT, "variants-after.txt")):
        w = World(name, plugin)
        w.setup()
        a, b = w.ids
        w.save()
        w.say(f"CR-564 variants, real `chantier` command, code at {sha_of(plugin)}")
        w.say(f"code loaded: {w.loaded}")
        w.say(f"{a}: bottom of the stack; {b}: on {w.branch_a}; default branch main")
        summary: list[str] = []

        def case(label, cid, forge=None, text=None, said=None, extra=(), then=None, before=None):
            w.restore()
            w.forge_set()
            pr = PR_A if cid == a else PR_B
            w.say()
            w.say(f"=== {label}")
            if forge is not None:
                w.forge_set(**forge)
                out = w.ship(cid, pr)
                w.say("ship: " + " | ".join(out.splitlines()))
            c = w.cr(cid)
            w.say(f"record: pr_draft={c.get('pr_draft')} pr_base={c.get('pr_base')}")
            w.set_body(cid, text)
            w.say(f"pr-body.md Known gaps: {'(no file)' if text is None else repr(text[:140])}")
            if before is not None:
                before()
            snap = w.digest()
            done = w.handback(cid, said or pr, *extra)
            got = causes(done)
            c = w.cr(cid)
            wrote = w.digest() != snap
            w.say(f"status={c['status']} handback events={len(w.events('handback', cid))} "
                  f"planning folder changed={wrote}")
            row = f"{label}: exit {done.returncode} causes {got} status {c['status']} wrote {wrote}"
            if then is not None and done.returncode:
                again = w.handback(cid, then, *extra)
                row += f" | complete text: exit {again.returncode} status {w.cr(cid)['status']}"
                w.say(f"status={w.cr(cid)['status']} handback events={len(w.events('handback', cid))}")
            summary.append(row)

        on_a = {"n7": {"target_branch": w.branch_a, "draft": True}}
        out_a = {"n7": {"target_branch": w.branch_a, "draft": False}}
        main_draft = {"n6": {"target_branch": "main", "draft": True}}
        main_ready = {"n6": {"target_branch": "main", "draft": False}}
        draft_text = f"{PR_B} draft on {w.branch_a}: waits for {a}"
        template = re.search(
            r"^```markdown\n(.*?)^```$",
            (plugin / "skills/chantier/references/pr-template.md").read_text(encoding="utf-8"),
            re.M | re.S,
        )[1]
        case("draft cause alone", b, on_a, None, then=draft_text)
        case("draft cause alone, empty <what> before gaps", b, on_a, body(GAP),
             said=f"{PR_B} draft on {w.branch_a}: waits for ; gaps: x",
             then=f"{draft_text}; gaps: x")
        case("gaps cause alone, on the default branch", a, main_ready, body(GAP),
             then=f"{PR_A} gaps: No Linux run: none at hand.")
        case("gaps cause alone, PR out of draft on another base", b, out_a, body(GAP),
             then=f"{PR_B} gaps: No Linux run: none at hand.")
        case("nothing: draft on the default branch", a, main_draft, None)
        case("nothing: pr_draft false on another base", b, out_a, None)
        case("nothing: out of draft on main, Known gaps None.", a, main_ready, body("None."))
        case("nothing: Known gaps None as a bullet", a, main_ready, body("- None."))
        case("nothing: no pr-body.md", a, main_ready, None)
        case("nothing: the shipped PR template untouched", a, main_ready, template)
        case("the shipped PR template with one gap bullet", a, main_ready,
             template.replace("\n## Known gaps\n", "\n## Known gaps\n\n- One thing left.\n"),
             then=f"{PR_A} gaps: One thing left.")
        case("nothing: ship could not read the forge (after an earlier read of a draft)", b,
             {"fail": True}, None)
        case("--no-gate changes nothing", b, on_a, body(GAP), extra=("--no-gate", "a rule"),
             then=f"{draft_text}; gaps: x")
        case("with another cause (dirty tree): one line each", b, on_a, body(GAP),
             before=lambda: (w.wt[b] / "stray.txt").write_text("x\n", encoding="utf-8"))
        (w.wt[b] / "stray.txt").unlink(missing_ok=True)
        case("a blocked CR's Driver hands back ready directly", b, on_a, body(GAP),
             before=lambda: (
                 w.say("agents set: " + w.cli("agents", "set", b, "agent-v", "--epoch", "1").strip()),
                 w.say("blocked first: " + w.cli("handback", b, "blocked", "infra: x",
                                                 "--lease", w.lease[b]).splitlines()[0]),
             ),
             then=f"{draft_text}; gaps: x")
        w.restore()
        w.set_body(b, body(GAP))
        done = w.run("handback", b, "blocked", "infra: x", "--lease", w.lease[b])
        summary.append(f"a blocked hand-back is not checked: exit {done.returncode} "
                       f"status {w.cr(b)['status']}")
        w.say()
        w.say("=== summary")
        for row in summary:
            w.say(row)
        write_evidence(file, w, w.lines)
        drop(w.root)


DUMP = """
import base64, json, sys
sys.path[:0] = [sys.argv[1]]
import test_handback_text as t
out = []
for name, (fields, body, text, want) in t.CASES.items():
    data = None if body is None else (body if isinstance(body, bytes) else body.encode("utf-8"))
    out.append({"name": name, "fields": fields, "text": text.replace(t.PR, "{PR}"), "want": want,
                "body": None if data is None else base64.b64encode(data).decode()})
print(json.dumps(out))
"""


def matrix() -> None:
    """The head test's own inputs, each driven through the real command on base and head."""
    tests = HEAD_ROOT / "skills/chantier/scripts/cli/tests"
    src = HEAD_ROOT / "skills/chantier/scripts/cli/src"
    env = {**os.environ, "PYTHONPATH": str(src), "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1"}
    dumped = subprocess.run(
        [sys.executable, "-c", DUMP, str(tests)], env=env, cwd=HERE,
        capture_output=True, text=True, encoding="utf-8",
    )
    assert dumped.returncode == 0, dumped.stderr
    cases = json.loads(dumped.stdout)
    wh = {"name": "configured default develop: a release draft on main",
          "fields": {"kind": "release", "pr_draft": True, "pr_base": "main"},
          "text": "{PR}", "want": ["draft"], "body": None, "default": "develop"}
    wd = {**wh, "name": "configured default develop: a release draft on develop",
          "fields": {"kind": "release", "pr_draft": True, "pr_base": "develop"}, "want": []}
    cases += [wh, wd]
    results: dict[str, list[tuple[int, list[str], str, int]]] = {}
    shas = {}
    for name, plugin in (("o", BASE_ROOT), ("n", HEAD_ROOT)):
        w = World(name, plugin)
        w.setup()
        _, b = w.ids
        w.save()
        shas[name] = sha_of(plugin)
        results[name] = []
        for case in cases:
            w.restore()
            path = w.planning / "4-batch" / "batch.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            c = next(x for x in data["crs"] if x["id"] == b)
            c.pop("pr_draft", None)
            c.pop("pr_base", None)
            c.update(case["fields"])
            if case.get("default"):
                data["settings"]["default_branch"] = case["default"]
            path.write_text(json.dumps(data), encoding="utf-8")
            w.set_body(b, None if case["body"] is None else base64.b64decode(case["body"]))
            done = w.run("handback", b, "ready", case["text"].replace("{PR}", PR_B),
                         "--lease", w.lease[b])
            if done.returncode not in (0, 2) or "Traceback" in done.stderr:
                print(case["name"], done.returncode, done.stderr)
            results[name].append(
                (done.returncode, causes(done), w.cr(b)["status"], len(w.events("handback", b)))
            )
        drop(w.root)
    lines = [
        f"CR-564: the {len(cases) - 2} inputs of test_handback_text.CASES, and 2 for a configured",
        "default branch, each through the real `chantier handback <cr> ready` command",
        f"base {shas['o']}  head {shas['n']}",
        "columns: case | wanted causes | base: exit, causes | head: exit, causes, status, events",
        "",
    ]
    bad = []
    for case, old, new in zip(cases, results["o"], results["n"], strict=True):
        want = case["want"]
        lines.append(f"{case['name']} | {want} | {old[0]} {old[1]} | {new[0]} {new[1]} {new[2]} {new[3]}")
        ok_new = (
            new == (2, want, "working", 0) if want else new == (0, [], "ready", 1)
        )
        if not ok_new or old[0] != 0 or old[1]:
            bad.append(case["name"])
    refusals = [i for i, c in enumerate(cases) if c["want"]]
    lines += [
        "",
        f"cases: {len(cases)}; refusal cases: {len(refusals)}; "
        f"refusal cases the base accepted (exit 0): {sum(results['o'][i][0] == 0 for i in refusals)}",
        f"head differs from wanted, or base refused: {bad or 'none'}",
    ]
    w = World("m", HEAD_ROOT)
    write_evidence("matrix.txt", w, lines)
    drop(w.root)


def cards() -> None:
    w = World("c", HEAD_ROOT)
    w.demo.mkdir()
    sh("git", "init", "-q", "-b", "main", ".", cwd=w.demo)
    out = [f"`chantier help <topic>`, code and cards at {sha_of(HEAD_ROOT)}"]
    for topic in ("cr-handback", "handback-refused"):
        done = w.run("help", topic)
        out += ["", f"$ chantier help {topic}", *done.stdout.splitlines(), f"exit: {done.returncode}"]
    write_evidence("cards-help.txt", w, out)
    drop(w.root)


if __name__ == "__main__":
    {"flow": flow, "variants": variants, "matrix": matrix, "cards": cards}[sys.argv[1]]()
