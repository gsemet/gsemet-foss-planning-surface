"""Verifier probe for CR-689: the real CLI, head and base, on a scratch planning surface."""

import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WT = Path.home() / "Projets/chantier.worktrees/batch-37-CR-689"
BASE = Path.home() / "Projets/chantier.worktrees/batch-37-CR-688"
ROOT = HERE.parent / "v"
SURF = ROOT / "s"
LOG = HERE.parents[1] / "verifier" / "evidence" / "probe-r2.log"
HOSTS = {"claude": "CLAUDE_CODE_SESSION_ID", "copilot": "COPILOT_AGENT_SESSION_ID",
         "t3code": "T3CODE_THREAD_ID"}
SECTION = """
## chantier

- planning: https://example.org/surface, projects/demo
- docs-review: `docs-reviewer`, after the Inspector: every new option is
  documented in README.md
- coder: `a-role-is-no-review-step`
- style-review: `strict-reviewer`, after the Inspector: the house style
- release: RELEASING.md

## Other

- late-review: outside the section
"""

sys.path.insert(0, str(WT / "skills/chantier/scripts/cli/src"))
from chantier.core import clock  # noqa: E402
from chantier.forge import state  # noqa: E402

lines_out = []


def clean(text):
    home = Path.home()
    for form in (str(home), home.as_posix(), str(home).replace("\\", "\\\\")):
        text = text.replace(form, "<home>")
    return text


def log(*parts):
    text = clean(" ".join(str(p) for p in parts))
    lines_out.append(text)
    print(text)


def env_for(host, session):
    env = {k: v for k, v in os.environ.items()
           if not k.upper().startswith(("CHANTIER", "CLAUDE", "T3CODE", "T3_", "COPILOT",
                                        "AI_AGENT", "VIRTUAL_ENV", "PYTHON"))}
    env["HOME"] = env["USERPROFILE"] = str(ROOT / "home")
    env["CHANTIER_CONFIG_HOME"] = str(ROOT / "cfg")
    env["CHANTIER_HOST"] = host
    env["PYTHONUTF8"] = env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["CLAUDE_CODE_ENTRYPOINT"] = "claude-desktop"
    if session:
        env[HOSTS[host]] = session
    return env


def run(side, project, host, session, *args, show=True):
    repo = WT if side == "head" else BASE
    python = repo / ".venv/Scripts/python.exe"
    cmd = [str(python), "-m", "chantier", "--project", str(SURF / "projects" / project), *args]
    done = subprocess.run(cmd, cwd=SURF, env=env_for(host, session), capture_output=True,
                          text=True, encoding="utf-8")
    if show:
        log(f"\n$ [{side} host={host} session={session} project={project}] chantier {' '.join(args)}")
        log(done.stdout.rstrip())
        if done.stderr.strip():
            log("stderr:", done.stderr.rstrip())
        log(f"exit {done.returncode}")
    return done.returncode, done.stdout.splitlines(), done.stderr


def sh(*args, cwd):
    subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True)


def commit(cwd):
    sh("git", "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "init", cwd=cwd)


def make_project(name, config=None, section=False):
    project = SURF / "projects" / name
    code = project / ".repo"
    code.mkdir(parents=True)
    (project / "checkout.yml").write_text("repo: .repo\nworktrees: ../../../wt\n", encoding="utf-8")
    sh("git", "init", "--quiet", "-b", "main", str(code), cwd=project)
    (code / "README.md").write_text("demo\n", encoding="utf-8")
    text = "# Project instructions\n\nRun `just check`.\n" + (SECTION if section else "")
    (code / "AGENTS.md").write_text(text, encoding="utf-8")
    if config:
        (code / "chantier.yaml").write_text(config, encoding="utf-8")
    sh("git", "add", ".", cwd=code)
    commit(code)
    sh("git", "remote", "add", "origin", "git@gitlab.example.com:acme/demo.git", cwd=code)


def config(host, wake, ttl, skills=True):
    text = "hosts:\n  " + host + ":\n"
    if skills:
        text += "    roles:\n      coder:\n        skills: [jira]\n"
    return text + f"    timing:\n      steering_wake: {wake}\n      cache_ttl: {ttl}\n"


def file_cr(project, host, session, title="One"):
    _, out, _ = run("head", project, host, session, "file", title, show=False)
    rel = out[0].removeprefix("filed ").split(";")[0]
    for base in (SURF / "projects" / project, SURF, SURF / "projects" / project / ".repo"):
        if (base / rel).is_dir():
            folder = base / rel
            break
    else:
        raise SystemExit(f"no folder for {out}")
    (folder / "03-change-spec.md").write_text(f"# {title}\n\nDo it.\n", encoding="utf-8")
    return folder


def brief_path(out):
    line = next(x for x in out if x.startswith("Read "))
    return Path(line.removeprefix("Read ").removesuffix(" whole, first."))


def above(out):
    return out[: next((i for i, x in enumerate(out) if x.startswith("=== start")), len(out))]


def below(out):
    return out[len(above(out)):]


def facts(path):
    text = path.read_text(encoding="utf-8").splitlines()
    start = text.index("=== facts")
    end = next(i for i in range(start, len(text)) if text[i].startswith("=== host rows"))
    return text[start:end]


def show_facts(path):
    log(f"--- facts of {path}")
    log("\n".join(facts(path)))


def both(project, host, session, *args):
    """Head then base on the same state: (head out, base out, head file, base file)."""
    got = {}
    for side in ("base", "head"):
        code, out, err = run(side, project, host, session, *args)
        text = brief_path(out).read_text(encoding="utf-8") if code == 0 else ""
        got[side] = (code, out, err, text)
    return got


def plain(text):
    """Two checkouts differ by their own folder: name it alike."""
    for repo in (WT, BASE):
        for form in (repo.as_posix(), str(repo)):
            text = text.replace(form + "/skills", "<plugin>/skills").replace(form, "<plugin>")
    return text


def compare(got, label):
    import difflib
    h, b = got["head"], got["base"]
    log(f"--- compare {label}: exit head={h[0]} base={b[0]}; stdout equal="
        f"{plain(chr(10).join(h[1])) == plain(chr(10).join(b[1]))}; "
        f"start block equal={below(h[1]) == below(b[1])}; "
        f"brief file equal={plain(h[3]) == plain(b[3])}; stderr equal={plain(h[2]) == plain(b[2])}")
    for name, old, new in (("stdout", chr(10).join(b[1]), chr(10).join(h[1])), ("file", b[3], h[3])):
        diff = list(difflib.unified_diff(plain(old).splitlines(), plain(new).splitlines(),
                                         "base", "head", n=0, lineterm=""))
        if diff:
            log(f"diff of {name}:")
            log("\n".join(diff))


def setup_surface():
    (ROOT / "home").mkdir(parents=True)
    (ROOT / "cfg").mkdir()
    SURF.mkdir()
    sh("git", "init", "--quiet", "-b", "main", str(SURF), cwd=ROOT)
    (SURF / "README.md").write_text("surface\n", encoding="utf-8")
    sh("git", "add", "README.md", cwd=SURF)
    commit(SURF)
    state.modify(SURF / ".git", lambda data: data.__setitem__(
        state.PLANSYNC, {"pid": os.getpid(), "started": clock.now(), "state": "synced"}))


def opened(project, host, extra=(), seat=True):
    chief = f"chief-{project}"
    folder = file_cr(project, host, chief)
    if seat:
        run("head", project, host, chief, "seat", "take", chief, "--title", "chief")
    code, out, err = run("head", project, host, chief, "open", str(folder),
                         "--default-branch", "main", *extra)
    assert code == 0, err
    return chief


def claim(project, host):
    fid = f"foreman-{project}"
    code, out, err = run("head", project, host, fid, "foreman", "set", fid, "--epoch", "1",
                         "--batch", "batch-01")
    assert code == 0, err
    return fid


def hosts_cases():
    sys.path.insert(0, str(WT / "evals/kit"))
    import behaviour
    from types import SimpleNamespace
    for project, host in (("cl", "claude"), ("co", "copilot"), ("t3", "t3code")):
        log(f"\n=================== host {host} (configured project `{project}`) C1 C3 C5 C6 C9")
        make_project(project, config(host, "60m", "5m"), section=True)
        chief = opened(project, host)
        fid = claim(project, host)
        args = ["brief", "foreman", "--batch", "batch-01", "--epoch", "1"]
        extra = []
        if host == "t3code":
            extra = ["--offered", "claudeAgent/claude-opus-5", "--offered", "claudeAgent/claude-sonnet-5-6", "--provider", "claudeAgent"]
        # C1/C3: from the Foreman's own session, not the seat's
        got = both(project, host, fid, *args, *extra)
        compare(got, f"{host} with a batch")
        out = got["head"][1]
        log(f"C1 above === start: {len(above(out))} lines; blank-stripped:",
            json.dumps([x for x in above(out)], ensure_ascii=False))
        show_facts(brief_path(out))
        first = out[0]
        run_ = SimpleNamespace(meta_type=None, first_line=first, main=True, skill_role=None)
        log(f"C9 role_of(first printed line={first!r}) -> {behaviour.role_of(run_)!r}")
        run("head", project, host, "third-session", *args, *extra)
        run("head", project, host, chief, "brief", "foreman", "--batch", "batch-01", "--epoch", "7", *extra)
        show_facts(brief_path(out))
        run("head", project, host, chief, "brief", "foreman", "--batch", "batch-01", *extra)
        log(f"\n=================== host {host} C2 no seat")
        run("head", project, host, chief, "seat", "leave", chief)
        got = both(project, host, fid, *args, *extra)
        compare(got, f"{host} with a batch, no seat")


def bare_cases():
    args = ["brief", "foreman", "--batch", "batch-01", "--epoch", "1"]
    for project, host, cfg, label in (
        ("bare", "claude", None, "neither role nor review step"),
        ("low", "claude", config("claude", "4m", "5m", False), "wake 4m < ttl 5m"),
        ("eq", "claude", config("claude", "5m", "5m", False), "wake = ttl 5m"),
        ("bt3", "t3code", None, "t3code defaults"),
    ):
        log(f"\n=================== {label} (`{project}`, {host}) C5 C6")
        make_project(project, cfg)
        opened(project, host)
        claim(project, host)
        got = both(project, host, f"chief-{project}", *args)
        compare(got, label)
        show_facts(brief_path(got["head"][1]))


def direct_case():
    for project, host in (("dir", "claude"), ("dt3", "t3code")):
        log(f"\n=================== direct mode C4 C7 ({host}, `{project}`)")
        make_project(project)
        chief = opened(project, host, ("--direct",))
        run("head", project, host, chief, "foreman", "get", "--batch", "batch-01")
        got = both(project, host, chief, "brief", "foreman", "--batch", "batch-01", "--epoch", "1")
        compare(got, "direct")
        text = got["head"][3]
        log("titles in prompt:", json.dumps([x for x in above(got["head"][1]) if "title" in x], ensure_ascii=False))
        log("title lines in file:", json.dumps([x for x in text.splitlines() if x.startswith("session title")], ensure_ascii=False))
        run("head", project, host, chief, "foreman", "set", chief, "--epoch", "1", "--batch", "batch-01")


def nobatch_and_empty():
    log("\n=================== C2 no batch")
    make_project("nb", config("claude", "60m", "5m"), section=True)
    compare(both("nb", "claude", "s1", "brief", "foreman"), "no batch, no seat")
    run("head", "nb", "claude", "chief-nb", "seat", "take", "chief-nb", "--title", "chief")
    compare(both("nb", "claude", "s1", "brief", "foreman"), "no batch, seat")
    compare(both("nb", "claude", "s1", "brief", "foreman", "--epoch", "3"), "no batch, --epoch")
    run("head", "nb", "claude", "s1", "brief", "foreman", "--batch", "batch-09")
    run("base", "nb", "claude", "s1", "brief", "foreman", "--batch", "batch-09")
    log("\n=================== C7 open with no CR")
    make_project("emp")
    run("head", "emp", "claude", "chief-emp", "seat", "take", "chief-emp", "--title", "chief")
    run("head", "emp", "claude", "chief-emp", "open", "--default-branch", "main")
    run("head", "emp", "claude", "chief-emp", "brief", "foreman", "--batch", "batch-01", "--epoch", "1")


def needs_case():
    log("\n=================== C5 Needs: can chantier.yaml give the Foreman skills or tools?")
    for project, key in (("nsk", "skills"), ("nto", "tools")):
        make_project(project, f"hosts:\n  claude:\n    roles:\n      foreman:\n        {key}: [jira]\n")
        run("head", project, "claude", "c", "playbook")
        folder = file_cr(project, "claude", "c")
        run("head", project, "claude", "c", "open", str(folder), "--default-branch", "main")
    log("\n--- a hand-edited batch record (not a supported setting), to run the unchanged line")
    make_project("nrec")
    opened("nrec", "claude")
    record = next((SURF / "projects" / "nrec").rglob("batch.json"))
    data = json.loads(record.read_text(encoding="utf-8"))
    data.setdefault("playbook", {}).setdefault("roles", {}).setdefault("foreman", {}).update(
        {"skills": ["jira"], "tools": ["gh"]})
    record.write_text(json.dumps(data), encoding="utf-8")
    code, out, err = run("head", "nrec", "claude", "c", "brief", "foreman", "--batch", "batch-01")
    if code == 0:
        show_facts(brief_path(out))


def others():
    log("\n=================== unchanged outputs: playbook and other briefs (base vs head)")
    for args in (["playbook"], ["brief", "chief-of-staff"], ["brief", "griller"], ["help", "--for", "foreman"]):
        h = run("head", "cl", "claude", "x", *args, show=False)
        b = run("base", "cl", "claude", "x", *args, show=False)
        same = plain("\n".join(h[1])) == plain("\n".join(b[1]))
        log(f"chantier {' '.join(args)}: exit head={h[0]} base={b[0]} equal={same}")
        if not same:
            import difflib
            log("\n".join(difflib.unified_diff(plain("\n".join(b[1])).splitlines(),
                plain("\n".join(h[1])).splitlines(), "base", "head", n=0, lineterm="")))


if __name__ == "__main__":
    for side, repo in (("head", WT), ("base", BASE)):
        sha = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        where = subprocess.run([str(repo / ".venv/Scripts/python.exe"), "-c", "import chantier;print(chantier.__file__)"],
                               capture_output=True, text=True, cwd=HERE, env=env_for("claude", None)).stdout.strip()
        dirty = subprocess.run(["git", "-C", str(repo), "status", "--short", "--untracked-files=no"], capture_output=True, text=True).stdout.strip()
        log(f"{side}: {sha} tracked changes: {dirty or 'none'}; imports {where}")
    setup_surface()
    try:
        hosts_cases()
        bare_cases()
        direct_case()
        nobatch_and_empty()
        needs_case()
        others()
    finally:
        LOG.parent.mkdir(parents=True, exist_ok=True)
        LOG.write_text("\n".join(lines_out) + "\n", encoding="utf-8")
