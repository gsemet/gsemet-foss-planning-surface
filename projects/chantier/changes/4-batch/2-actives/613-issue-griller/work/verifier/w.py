"""Verifier harness for CR-613: a made-up external planning surface under work/scratch/v, a `gh`
stand-in, and the real CLI run against them with a clean environment.

    python w.py setup                      build the world (removes an older one)
    python w.py run STEPS.json             run the steps, print and append their captures

A steps file holds {"log": "<name>", "steps": [{"say": ..} | {"cli": [..], "host": ..,
"session": .., "build": "head|base", "at": ..} | {"sh": ..} | {"py": ..}]}."""

from __future__ import annotations

import json
import os
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CR = HERE.parents[1]
ROOT = CR / "work" / "scratch" / "v"
EVIDENCE = HERE / "evidence"
WT = Path.home() / "Projets" / "chantier.worktrees" / "batch-35-CR-613"
SURFACE = ROOT / "s"
PROJECT = SURFACE / "projects" / "demo"
CLONE = PROJECT / ".repo"
CHANGES = PROJECT / "changes"
BASE_SHA = "079d1a3ca16e07c5390543a1e5fc58befeac296b"

GH_PY = r'''
import json, os, sys, time
from pathlib import Path
root = Path(__file__).resolve().parent.parent
argv = sys.argv[1:]
with open(root / "gh.log", "a", encoding="utf-8") as f:
    f.write(json.dumps(argv) + "\n")
state = json.loads((root / "gh.json").read_text(encoding="utf-8"))
def out(x):
    sys.stdout.write(json.dumps(x))
    sys.exit(0)
path = next((a for a in argv if a.startswith("repos/")), "")
if argv[:2] == ["label", "create"]:
    if state.get("fail_create"):
        sys.stderr.write("HTTP 403: must have admin rights to Repository\n"); sys.exit(1)
    state["labels"].append(argv[2])
    (root / "gh.json").write_text(json.dumps(state), encoding="utf-8")
    sys.exit(0)
if argv[:2] == ["issue", "comment"]:
    print("https://github.com/acme/demo/issues/%s#issuecomment-9001" % argv[2]); sys.exit(0)
if argv[:2] == ["issue", "edit"]:
    sys.exit(0)
if "graphql" in argv:
    import re
    q = next(a for a in argv if a.startswith("query="))
    nodes = {}
    for n in re.findall(r"p(\d+): pullRequest", q):
        nodes["p" + n] = {"state": state.get("pr_state", "OPEN"), "isDraft": False,
            "mergeable": "MERGEABLE", "baseRefName": "main", "headRefOid": state.get("head"),
            "mergedAt": None, "closedAt": None, "createdAt": "2026-12-10T00:00:00Z",
            "updatedAt": "2026-12-10T00:00:00Z", "mergeCommit": None,
            "commits": {"nodes": [{"commit": {"statusCheckRollup": None}}]}}
    out({"data": {"repository": dict(nodes, wf=None, dh=None)}})
if path.startswith("repos/acme/demo/labels"):
    out([{"name": n} for n in state["labels"]])
if "/comments?" in path:
    n = path.split("/issues/")[1].split("/")[0]
    out(state["comments"].get(n, []))
if path.startswith("repos/acme/demo/issues?"):
    out([{"number": int(n)} for n in state["comments"]])
out({})
'''

GH_CS = r'''
using System; using System.Diagnostics; using System.IO; using System.Reflection;
class P { static int Main() {
  string cl = Environment.CommandLine; string rest;
  if (cl.StartsWith("\"")) { rest = cl.Substring(cl.IndexOf('"', 1) + 1); }
  else { int i = cl.IndexOf(' '); rest = i < 0 ? "" : cl.Substring(i); }
  string dir = Path.GetDirectoryName(Assembly.GetExecutingAssembly().Location);
  var psi = new ProcessStartInfo(@"__PY__", "\"" + Path.Combine(dir, "gh.py") + "\" " + rest);
  psi.UseShellExecute = false;
  var p = Process.Start(psi); p.WaitForExit(); return p.ExitCode; } }
'''

ENV_DROP = re.compile(r"^(CHANTIER_|CLAUDE|T3CODE_|COPILOT|AI_AGENT|VIRTUAL_ENV)", re.I)


def env(host: str | None = None, session: str | None = None, extra: dict | None = None) -> dict:
    out = {k: v for k, v in os.environ.items() if not ENV_DROP.match(k)}
    path = next(k for k in out if k.upper() == "PATH")
    out[path] = str(ROOT / "bin") + os.pathsep + out[path]
    out.update(
        CHANTIER_CONFIG_HOME=str(ROOT / "cfg"),
        HOME=str(ROOT / "home"),
        USERPROFILE=str(ROOT / "home"),
        CHANTIER_CLAUDE_PROJECTS=str(ROOT / "cp"),
        CHANTIER_T3CODE_DATA=str(ROOT / "t3"),
        COPILOT_HOME=str(ROOT / "cop"),
        GIT_CONFIG_GLOBAL=str(ROOT / "gitconfig"),
        GIT_ALLOW_PROTOCOL="file",
        PYTHONIOENCODING="utf-8",
    )
    if host:
        out["CHANTIER_HOST"] = host
        var = {"claude": "CLAUDE_CODE_SESSION_ID", "t3code": "T3CODE_THREAD_ID",
               "copilot": "COPILOT_AGENT_SESSION_ID"}[host]
        if session:
            out[var] = session
    out.update(extra or {})
    return out


def clean(text: str) -> str:
    """Made-up paths: no username, no home folder."""
    user = os.environ.get("USERNAME", "")
    for real, made in ((ROOT, "C:/demo"), (WT, "<plugin>"), (CR, "<cr-folder>"), (Path.home(), "~")):
        parts = [re.escape(p) for p in re.split(r"[\\/]", str(real))]
        text = re.sub(r"(?:\\\\|[\\/])".join(parts), lambda _: made, text, flags=re.I)
        slug = re.sub(r"[^A-Za-z0-9]", "-", str(real))
        text = text.replace(slug, "<slug>")
    text = re.sub(r"\?k=[\w-]+", "?k=<key>", text)
    return re.sub(re.escape(user), "user", text, flags=re.I) if user else text


def git(*args: str, cwd: Path) -> str:
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True,
                          encoding="utf-8", env=env()).stdout.strip()


def _unlock(func, path, _):
    os.chmod(path, stat.S_IWRITE)
    func(path)


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def setup() -> None:
    if (ROOT / "s").exists():
        for part in ("s", "bin", "cfg", "home", "cp", "t3", "cop", "remote.git"):
            if (ROOT / part).exists():
                shutil.rmtree(ROOT / part, onexc=_unlock)
    for part in ("bin", "cfg", "home", "cp", "t3", "cop"):
        (ROOT / part).mkdir(parents=True, exist_ok=True)
    (ROOT / "gh.log").unlink(missing_ok=True)
    write(ROOT / "gitconfig", "[user]\n\tname = t\n\temail = t@example.com\n[init]\n\tdefaultBranch = main\n[core]\n\tautocrlf = false\n")
    write(ROOT / "bin" / "gh.py", GH_PY)
    write(ROOT / "bin" / "gh.cs", GH_CS.replace("__PY__", sys.executable))
    csc = r"C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe"
    subprocess.run([csc, "/nologo", "/out:gh.exe", "gh.cs"], cwd=ROOT / "bin", check=True)
    write(ROOT / "gh.json", json.dumps({"labels": ["chantier", "P1", "P2", "P3", "P4"], "comments": {}}))
    CLONE.mkdir(parents=True)
    git("init", "--quiet", str(CLONE), cwd=ROOT)
    write(CLONE / "README.md", "demo\n")
    write(CLONE / "AGENTS.md", "# Project instructions\n\nRun `just check`.\n")
    git("add", ".", cwd=CLONE)
    git("commit", "-qm", "init", cwd=CLONE)
    git("remote", "add", "origin", "https://github.com/acme/demo.git", cwd=CLONE)
    write(PROJECT / "checkout.yml", "repo: .repo\nworktrees: ../../../wt\n")
    write(PROJECT / "chantier.yaml", "issues:\n  owner: someone\n  every: 5m\n")
    git("init", "--quiet", str(SURFACE), cwd=ROOT)
    git("add", "projects/demo/checkout.yml", "projects/demo/chantier.yaml", cwd=SURFACE)
    git("commit", "-qm", "init", cwd=SURFACE)
    git("init", "--quiet", "--bare", str(ROOT / "remote.git"), cwd=ROOT)
    git("remote", "add", "origin", str(ROOT / "remote.git"), cwd=SURFACE)
    git("push", "-qu", "origin", "main", cwd=SURFACE)
    print(clean(f"world built at {ROOT}"))


def command(step: dict) -> list[str]:
    if step.get("build") == "base":
        head = ["uvx", "--from", str(ROOT / "b"), "chantier"]
    else:
        head = ["uv", "run", "--no-sync", "--project", str(WT), "chantier"]
    if step.get("at"):
        # the same CLI with its clock pinned, as `serve --clock` pins it
        code = ("import sys; from chantier.core import clock; clock.fix(sys.argv.pop(1)); "
                "from chantier.cli import main; sys.exit(main())")
        head = ["uv", "run", "--no-sync", "--project", str(WT), "python", "-c", code, step["at"]]
    args = [a.replace("{P}", str(PROJECT).replace("\\", "/")) for a in step["cli"]]
    project = [] if step.get("noproject") else ["--project", str(PROJECT)]
    return [*head, *project, *args]


def run(steps_file: str) -> None:
    spec = json.loads(Path(steps_file).read_text(encoding="utf-8"))
    out: list[str] = []
    for step in spec["steps"]:
        if "say" in step:
            out.append(f"\n## {step['say']}")
        elif "cli" in step:
            host, session = step.get("host", "claude"), step.get("session", "sess-chief")
            p = subprocess.run(command(step), cwd=SURFACE, env=env(host, session, step.get("env")),
                               capture_output=True, text=True, encoding="utf-8", errors="replace",
                               timeout=step.get("timeout", 120))
            tags = [f"host={host}", f"session={session}"]
            tags += ["build=base"] if step.get("build") == "base" else []
            tags += [f"clock={step['at']}"] if step.get("at") else []
            out.append(f"$ chantier {' '.join(step['cli'])}    [{' '.join(tags)}]")
            out.append((p.stdout + p.stderr).rstrip())
            out.append(f"(exit {p.returncode})")
        elif "sh" in step:
            p = subprocess.run(["bash", "-c", step["sh"]], cwd=SURFACE, env=env(), capture_output=True,
                               text=True, encoding="utf-8", errors="replace")
            out.append(f"$ {step['sh']}")
            out.append((p.stdout + p.stderr).rstrip())
            out.append(f"(exit {p.returncode})")
        elif "py" in step:
            scope = {"ROOT": ROOT, "SURFACE": SURFACE, "PROJECT": PROJECT, "CLONE": CLONE,
                     "CHANGES": CHANGES, "WT": WT, "json": json, "write": write, "git": git,
                     "Path": Path, "show": lambda *a: out.append(" ".join(str(x) for x in a))}
            exec(step["py"], scope)
    text = clean("\n".join(out)) + "\n"
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    with open(EVIDENCE / f"{spec['log']}.txt", "a", encoding="utf-8", newline="\n") as f:
        f.write(text)
    sys.stdout.reconfigure(encoding="utf-8")
    print(text)


if __name__ == "__main__":
    if sys.argv[1] == "setup":
        setup()
    elif sys.argv[1] == "serve":
        # run as a host background task: the board over the scratch surface
        cmd = command({"cli": ["serve", "--port", "0", "--forge-always", "--stop-idle"]})
        cmd = [c for c in cmd if c != "--forge-always"] if "--idle" in sys.argv else [c for c in cmd if c != "--stop-idle"]
        sys.exit(subprocess.run(cmd, cwd=SURFACE, env=env("claude", "sess-board", {"CHANTIER_HUB_TEST_TIMES": "3:2"})).returncode)
    elif sys.argv[1] == "watch":
        # run as a host background task: `watch` of one session
        host, session = sys.argv[2], sys.argv[3]
        cmd = command({"cli": ["watch", *sys.argv[4:]]})
        p = subprocess.run(cmd, cwd=SURFACE, env=env(host, session, {"CHANTIER_HUB_TEST_TIMES": "3:2"}),
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        text = clean(f"$ chantier watch {' '.join(sys.argv[4:])}    [host={host} session={session}]\n{p.stdout}{p.stderr}(exit {p.returncode})\n")
        EVIDENCE.mkdir(parents=True, exist_ok=True)
        with open(EVIDENCE / f"watch-{session.replace(':', '')}.txt", "a", encoding="utf-8", newline="\n") as f:
            f.write(text)
        print(text)
    else:
        run(sys.argv[2])
