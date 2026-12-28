"""CR-659 probe: the real flows on throwaway repositories under <CR>/work/scratch.

Run: python -I probe.py <CR folder>/work/scratch <head worktree> <base worktree>
Every chantier call runs with a scratch repository as its working folder (or names it with
--project), as `uvx --from <worktree> chantier`, the way another project runs the plugin.
Output is redacted: S = the scratch folder, W = the head worktree, B = the base worktree.
"""

from __future__ import annotations

import difflib
import getpass
import hashlib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

S = Path(sys.argv[1]).resolve()
W = Path(sys.argv[2]).resolve()
B = Path(sys.argv[3]).resolve()
RUN = S / "v"
HOME = Path.home()

ENV = {k: v for k, v in os.environ.items() if not k.startswith("CHANTIER_")}
ENV.pop("VIRTUAL_ENV", None)
ENV.update(
    CHANTIER_HOST="claude",
    CLAUDE_CODE_ENTRYPOINT="claude-desktop",
    CHANTIER_CONFIG_HOME=str(S / "cfg"),
    CHANTIER_T3CODE_DATA=str(S / "t3"),
    GIT_SSH_COMMAND="false",  # no network through ssh, whatever a command tries
    PYTHONUTF8="1",
)

URL = "https://github.com/acme/surface"
SSH = "git@github.com:acme/surface.git"
LINE = f"- planning: {URL}, projects/demo"
ID = ["-c", "user.name=t", "-c", "user.email=t@example.com"]


def clean(text: str) -> str:
    for path, name in ((S, "S"), (W, "W"), (B, "B"), (HOME, "~")):
        for form in (str(path), path.as_posix()):
            text = re.sub(re.escape(form), name, text, flags=re.I)
    for word in {getpass.getuser(), HOME.name}:
        text = re.sub(re.escape(word), "<user>", text, flags=re.I)
    return text


def say(*words: object) -> None:
    print(clean(" ".join(str(w) for w in words)), flush=True)


def check(label: str, ok: bool) -> None:
    say(("PASS " if ok else "FAIL ") + label)


def run(args: list[str], cwd: Path) -> tuple[int, str, str]:
    p = subprocess.run(args, cwd=cwd, env=ENV, capture_output=True, encoding="utf-8", errors="replace")
    return p.returncode, p.stdout, p.stderr


def git(cwd: Path, *args: str) -> str:
    code, out, err = run(["git", *ID, *args], cwd)
    if code:
        sys.exit(clean(f"git {args} in {cwd}: {err}"))
    return out.strip()


def chantier(cwd: Path, *args: str, tree: Path = W) -> tuple[int, str, str]:
    return run(["uvx", "--from", str(tree), "chantier", "--skill", str(tree / "skills" / "chantier"), *args], cwd)


def shell(cwd: Path, command: str) -> tuple[int, str, str]:
    """A printed command, run as printed by Git's bash."""
    bash = Path(run(["git", "--exec-path"], cwd)[1].strip()).parents[2] / "bin" / "bash.exe"
    return run([str(bash), "-c", command], cwd)


def remove(folder: Path) -> None:
    """rmtree that also removes git's read-only objects on Windows."""

    def writable(func, path, _exc) -> None:
        os.chmod(path, 0o700)
        func(path)

    if folder.exists():
        shutil.rmtree(folder, onexc=writable)


def init(folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    git(folder, "init", "--quiet", "-b", "main")
    git(folder, "config", "core.longpaths", "true")


def project(case: str, name: str = "p") -> Path:
    """A project with a bare remote, one commit, a `## chantier` section with no planning entry."""
    seed = RUN / case / name
    bare = RUN / case / "r" / f"{name}.git"
    bare.mkdir(parents=True)
    git(bare, "init", "--quiet", "--bare", "-b", "main")
    init(seed)
    (seed / "README.md").write_text("probe\n", encoding="utf-8")
    git(seed, "add", "README.md")
    git(seed, "commit", "-qm", "init")
    git(seed, "remote", "add", "origin", bare.as_posix())
    git(seed, "push", "-q", "-u", "origin", "main")
    git(seed, "remote", "set-head", "origin", "main")
    declare(seed, "")
    return seed


def declare(repo: Path, line: str = LINE) -> None:
    text = f"# Project instructions\n\n## chantier\n\n- release: README.md\n{line}\n"
    (repo / "AGENTS.md").write_text(text, encoding="utf-8")


def surface(case: str, name: str, origin: str = SSH) -> Path:
    """A local surface clone beside the project; returns its project's folder."""
    root = RUN / case / name
    demo = root / "projects" / "demo"
    demo.mkdir(parents=True)
    init(root)
    (demo / "checkout.yml").write_text("repo: .repo\nworktrees: ../../../wt\n", encoding="utf-8")
    git(root, "add", "projects/demo/checkout.yml")
    git(root, "commit", "-qm", "init")
    git(root, "remote", "add", "origin", origin)
    bare = RUN / case / "r" / "p.git"
    git(demo, "clone", "-q", bare.as_posix(), ".repo")
    return demo


def tree(*folders: Path) -> dict[str, str]:
    """Every file (by hash) and folder below the given folders, `.git` included."""
    out = {}
    for folder in folders:
        for p in folder.rglob("*"):
            key = f"{folder.name}/{p.relative_to(folder).as_posix()}"
            out[key] = hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else "dir"
    return out


def changed(before: dict[str, str], after: dict[str, str]) -> list[str]:
    return sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))


def brief_file(out: str) -> bytes:
    found = re.search(r"Read (\S.*?-[a-z-]+\.md) whole", out)
    return Path(found[1]).read_bytes() if found else b""


def shown(label: str, result: tuple[int, str, str], stdout_lines: int = 12) -> None:
    code, out, err = result
    say(f"$ {label}")
    say(f"  exit {code}")
    for line in out.splitlines()[:stdout_lines]:
        say(f"  out| {line}")
    for line in err.splitlines()[:8]:
        say(f"  err| {line}")


def p6(out: str) -> list[str]:
    return [x for x in out.splitlines() if x.startswith(("P6", "P7"))]


# ---------------------------------------------------------------- flow 1: one clone
def one_clone() -> None:
    say("\n=== flow 1: one local clone (ssh origin), https URL in the instructions, empty folder")
    p = project("1")
    demo = surface("1", "s")
    roles = ["chief-of-staff", "coder"]
    plain_pre = chantier(p, "preflight")
    plain_brief = {r: chantier(p, "brief", r) for r in roles}
    plain_files = {r: brief_file(plain_brief[r][1]) for r in roles}

    declare(p)
    say("project AGENTS.md line:", LINE)
    say("surface origin:", git(demo, "remote", "get-url", "origin"))

    pre = chantier(p, "preflight")
    say("$ preflight (no declaration) -> P6/P7 lines, exit, last line")
    say(f"  exit {plain_pre[0]}; last: {plain_pre[1].splitlines()[-1]}")
    for line in p6(plain_pre[1]):
        say("  out|", line)
    say("$ preflight (declared, no --project)")
    say(f"  exit {pre[0]}; last: {pre[1].splitlines()[-1]}")
    for line in p6(pre[1]):
        say("  out|", line)
    diff = [x for x in difflib.ndiff(plain_pre[1].splitlines(), pre[1].splitlines()) if x[:1] in "+-"]
    say("  diff of the two outputs:", diff)
    check("preflight: same exit code and last line, one added line, a P6 warn",
          pre[0] == plain_pre[0] and pre[1].splitlines()[-1] == plain_pre[1].splitlines()[-1]
          and len(diff) == 1 and diff[0].startswith("+ P6 warn"))

    for r in roles:
        got = chantier(p, "brief", r)
        shown(f"brief {r} (declared, no --project)", got, 3)
        check(f"brief {r}: exit and stdout identical to no declaration",
              got[0] == plain_brief[r][0] == 0 and got[1] == plain_brief[r][1])
        data = brief_file(got[1])
        check(f"brief {r}: brief file byte-identical ({len(data)} bytes, sha256 "
              f"{hashlib.sha256(data).hexdigest()[:12]} == {hashlib.sha256(plain_files[r]).hexdigest()[:12]})",
              bool(data) and data == plain_files[r])
        check(f"brief {r}: no warning without the declaration", "warning:" not in plain_brief[r][2])

    check("planning folder absent before open", not (p / ".agents").exists())
    before = tree(p, demo.parents[1])
    opened = chantier(p, "open")
    shown("open (no --project, folder absent)", opened)
    diff_tree = changed(before, tree(p, demo.parents[1]))
    say("  files/folders changed in project and surface (.git included):", diff_tree)
    check("open: exit 2, nothing created or changed, .agents still absent",
          opened[0] == 2 and not diff_tree and not (p / ".agents").exists())

    changes = p / ".agents" / "changes"
    for d in ("1-inbox", "2-backlog/P1", "3-ready", "4-batch/1-pending", "5-archives/batches", "6-trash/101-x"):
        (changes / d).mkdir(parents=True)
    for f in (".gitignore", "STATUS.md", "STATUS.json", "seat.json", ".lifecycle.lock", "journal.jsonl"):
        (changes / f).write_text("{}", encoding="utf-8")
    before = tree(p, demo.parents[1])
    again = chantier(p, "open", "--default-branch", "main")
    diff_tree = changed(before, tree(p, demo.parents[1]))
    shown("open --default-branch main (CLI's own files, empty stages, a trashed CR)", again)
    say("  changed:", diff_tree)
    check("open: exit 2, tree unchanged", again[0] == 2 and not diff_tree)
    remove(p / ".agents")

    printed = opened[2].strip().split("; use: ", 1)[1]
    say("\nprinted command:", printed)
    first = shell(p, printed)
    shown("<the printed command, as printed>", first)
    if first[0]:
        # a surface publishes only while its planning sync runs: record this probe as that sync,
        # as the tests' `live_writer` does (the board is not started)
        code = ("import sys, os; from chantier.core import clock; from chantier.forge import state as s; "
                "from pathlib import Path; s.modify(Path(sys.argv[1]), lambda d: d.__setitem__(s.PLANSYNC, "
                "{'pid': int(sys.argv[2]), 'started': clock.now(), 'state': 'synced'}))")
        rec = run(["uvx", "--from", str(W), "python", "-c", code,
                   str(demo.parents[1] / ".git"), str(os.getpid())], p)
        say(f"  planning-sync record written in the scratch surface: exit {rec[0]} {rec[2].strip()}")
        first = shell(p, printed)
        shown("<the printed command, as printed, again>", first)
    batch = demo / "changes" / "4-batch" / "batch.json"
    check("printed command: exit 0, the batch is in the surface's projects/demo",
          first[0] == 0 and batch.is_file())
    check("printed command: the project's repository got no .agents/", not (p / ".agents").exists())

    for label, args, cwd in (
        ("preflight --project <surface>/projects/demo (from the project)", ["--project", str(demo), "preflight"], p),
        ("preflight from the surface's root, no --project", ["preflight"], demo.parents[1]),
    ):
        got = chantier(cwd, *args)
        say(f"$ {label}: exit {got[0]}; lines naming the declaration:",
            [x for x in got[1].splitlines() if "plans in" in x])
        check(f"no warning: {label}", "plans in" not in got[1] + got[2])
    got = chantier(p, "--project", str(demo), "brief", "chief-of-staff")
    shown("--project <surface>/projects/demo brief chief-of-staff", got, 2)
    check("brief with --project: no warning", got[0] == 0 and "warning:" not in got[2])
    declare(demo / ".repo")
    got = chantier(demo.parents[1], "brief", "chief-of-staff")
    check("brief from the surface's root (single project, clone declares): no warning",
          got[0] == 0 and "warning:" not in got[2])

    say("\n--- the printed preflight and brief commands, run as printed")
    for args in (["preflight"], ["brief", "coder"]):
        got = chantier(p, *args)
        text = (got[1] if args == ["preflight"] else got[2])
        cmd = text.split("; use: ", 1)[1].splitlines()[0]
        say("printed:", cmd)
        ran = shell(p, cmd)
        shown("<as printed>", ran, 4)
        check(f"printed {args[0]} command reaches the surface, no warning",
              "plans in" not in ran[1] + ran[2] and "no project folder" not in ran[2])

    say("\n--- every role of roles.yaml: `brief <role>` warns on stderr")
    names = re.findall(r"^  - name: ([a-z-]+)", (W / "skills/chantier/roles.yaml").read_text("utf-8"), re.M)
    for r in names:
        got = chantier(p, "brief", r)
        warned = [x for x in got[2].splitlines() if x.startswith("warning: this project plans in")]
        other = [x for x in got[2].splitlines() if not x.startswith("warning: this project")]
        say(f"  {r}: exit {got[0]}, warnings {len(warned)}, stdout warns: {'plans in' in got[1]}"
            + (f", other stderr: {other[0][:120]}" if other else ""))

    say("\n--- observation: a session in the surface's own project clone (.repo), no --project")
    got = chantier(demo / ".repo", "open")
    shown("open from <surface>/projects/demo/.repo", got)


# ---------------------------------------------------------------- flow 2: history
def history() -> None:
    say("\n=== flow 2: an in-project folder with history opens as before (head against base)")

    def cr(p: Path) -> None:
        got = chantier(p, "file", "Probe request")
        shown("file 'Probe request' (no --project)", got, 2)

    def record(p: Path) -> None:
        (p / ".agents/changes/5-archives/batches").mkdir(parents=True)
        (p / ".agents/changes/5-archives/batches/batch-01.md").write_text("closed\n", encoding="utf-8")

    def number(p: Path) -> None:
        (p / ".agents/changes").mkdir(parents=True)
        (p / ".agents/changes/.batch-number").write_text("1", encoding="utf-8")

    for n, (label, prepare) in enumerate((("a CR filed by `file`", cr), ("a closed batch's record only", record),
                                           (".batch-number only", number))):
        results = {}
        for key, tree_, line in (("base", B, LINE), ("head", W, LINE)):
            case = f"2{n}{key}"
            p = project(case)
            surface(case, "s")
            declare(p, line)
            prepare(p)
            code, out, err = chantier(p, "open", "--default-branch", "main", tree=tree_)
            results[key] = (code, clean(out).replace(case, "<case>"), clean(err).replace(case, "<case>"),
                            (p / ".agents/changes/4-batch/batch.json").is_file())
        shown(f"open --default-branch main at head, {label}", results["head"][:3], 6)
        norm = lambda t: re.sub(r"\b[WB]\b", "T", t)  # noqa: E731
        same = [norm(x) for x in results["base"][:3][1:]] == [norm(x) for x in results["head"][1:3]]
        check(f"{label}: exit 0 and batch.json at base and head, same output",
              results["base"][0] == results["head"][0] == 0 and results["base"][3] and results["head"][3] and same)

    say("\n--- with history, preflight and brief still warn (D1: no condition on the folder)")
    p = RUN / "20head" / "p"
    got = chantier(p, "preflight")
    say("  preflight:", [x[:140] for x in got[1].splitlines() if x.startswith("P6 warn")])
    got = chantier(p, "brief", "coder", "CR-101")
    shown("brief coder CR-101", got, 3)

    say("\n--- one CR folder in each stage: does `open` refuse?")
    p = project("3s")
    declare(p)
    for stage in ("1-inbox", "2-backlog/P0", "2-backlog/P1", "2-backlog/P2", "2-backlog/P3", "3-ready",
                  "4-batch/1-pending", "4-batch/2-actives", "4-batch/3-done", "5-archives", "6-trash"):
        remove(p / ".agents")
        (p / ".agents/changes" / stage / "101-x").mkdir(parents=True)
        code, out, err = chantier(p, "open", "--default-branch", "main")
        refused = "no batch is opened" in err
        say(f"  {stage}: exit {code}, refused by the declaration: {refused}"
            + ("" if refused or not err else f", stderr: {err.strip()[:100]}"))


# ---------------------------------------------------------------- flow 3: no and several clones
def clones() -> None:
    for case, names, others in (("4", [], []), ("5", ["s1", "s2"], [("x", "https://github.com/acme/elsewhere")])):
        say(f"\n=== flow 3: {len(names)} matching clone(s), {len(others)} sibling(s) with another origin")
        p = project(case)
        found = [surface(case, n) for n in names]
        for name, origin in others:
            surface(case, name, origin)
        if not names:  # a sibling of another surface is not a match either
            found_other = surface(case, "x", "https://github.com/acme/elsewhere")
            say("  one sibling with another origin:", found_other.parents[1].name)
        declare(p)
        before = tree(RUN / case)
        opened = chantier(p, "open")
        diff_tree = changed(before, tree(RUN / case))
        shown("open", opened)
        say("  changed:", diff_tree)
        check("open: exit 2, nothing changed", opened[0] == 2 and not diff_tree and not (p / ".agents").exists())
        if names:
            options = ", ".join(f'--project "{f.resolve().as_posix()}"' for f in found)
            ending = f"several local clones, choose one: {options}"
        else:
            ending = (f"no local clone beside {p.resolve().as_posix()}: clone it or find its checkout, then pass "
                      '--project "<its folder>/projects/demo"')
        check("open ends as the table says", opened[2].strip().endswith(ending))
        pre = chantier(p, "preflight")
        warn = [x for x in pre[1].splitlines() if x.startswith("P6 warn")]
        say("  preflight:", warn, f"exit {pre[0]}")
        check("preflight ends the same", len(warn) == 1 and warn[0].endswith(ending))
        br = chantier(p, "brief", "coder")
        shown("brief coder", br, 2)
        check("brief stderr ends the same", br[2].strip().endswith(ending) and br[2].startswith("warning: "))


# ---------------------------------------------------------------- flow 4: this repository's own file
def own_instructions() -> None:
    say("\n=== flow 4: chantier's own AGENTS.md at the head, a clone of its surface beside (made up, ssh origin)")
    p = project("6")
    shutil.copy(W / "AGENTS.md", p / "AGENTS.md")
    root = RUN / "6" / "s"
    demo = root / "projects" / "chantier"
    demo.mkdir(parents=True)
    init(root)
    (demo / "checkout.yml").write_text("repo: .repo\n", encoding="utf-8")
    git(root, "add", ".")
    git(root, "commit", "-qm", "init")
    git(root, "remote", "add", "origin", "git@github.com:gsemet/gsemet-foss-planning-surface.git")
    opened = chantier(p, "open")
    shown("open", opened)
    check("open refuses and names the sibling's projects/chantier",
          opened[0] == 2 and "projects/chantier (AGENTS.md)" in opened[2]
          and f'--project "{demo.resolve().as_posix()}" open' in opened[2] and not (p / ".agents").exists())


if __name__ == "__main__":
    remove(RUN)
    RUN.mkdir(parents=True)
    for name, tree_ in (("head", W), ("base", B)):
        got = run(["uvx", "--from", str(tree_), "python", "-c",
                   "import chantier, chantier.commands.opening as o; print(o.__file__)"], S)
        say(f"{name} build serves: {got[1].strip()} {got[2].strip()[-200:] if got[0] else ''}")
        say(f"{name} SHA: {git(tree_, 'rev-parse', 'HEAD')}")
    for flow in (one_clone, history, clones, own_instructions):
        flow()
