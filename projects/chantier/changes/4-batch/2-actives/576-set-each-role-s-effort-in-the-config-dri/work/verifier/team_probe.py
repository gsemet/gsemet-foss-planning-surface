"""Verifier probe of CR-576 round 2: `team_probe.py <worktree> <old copy> <scratch> <out>`.

Opens a batch by the real CLI per host cell in throwaway repositories and keeps the `Team:`/`team:` lines.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

WT, OLD, SCRATCH, OUT = (Path(a).resolve() for a in sys.argv[1:5])
lines: list[str] = []


def env(host):
    drop = ("CHANTIER", "CLAUDE", "T3CODE", "COPILOT", "AI_AGENT", "VIRTUAL_ENV", "PYTHONPATH")
    out = {k: v for k, v in os.environ.items() if not k.startswith(drop)}
    return out | {"CHANTIER_CONFIG_HOME": str(SCRATCH / "home"), "CHANTIER_HOST": host,
                  "CLAUDE_CODE_ENTRYPOINT": "claude-desktop", "PYTHONUTF8": "1"}


def clean(text):
    home = Path.home()
    for path, name in ((SCRATCH, "<scratch>"), (WT, "<worktree>"), (home, "<home>")):
        for form in (path.as_posix(), str(path), str(path).replace("\\", "\\\\")):
            text = re.sub(re.escape(form), lambda _m, n=name: n, text, flags=re.I)
    return text.replace(home.name, "<user>")


def run(src, folder, host, *args, keep=None):
    done = subprocess.run(["uv", "run", "--quiet", "--project", str(src), "chantier", *args], env=env(host),
                          cwd=folder, capture_output=True, encoding="utf-8", check=False)
    text = done.stdout + done.stderr
    shown = text.rstrip().splitlines()
    if keep and done.returncode == 0:
        shown = [ln for ln in shown if re.search(keep, ln)]
    side = "71600ca" if src == OLD else "302a676"
    lines.append(clean(f"$ [{side}, host {host}] chantier {' '.join(map(str, args))}  (exit {done.returncode})"))
    lines.extend(clean(ln) for ln in shown)
    return done.returncode, text


def git(folder, *args):
    subprocess.run(["git", "-C", str(folder), "-c", "user.name=t", "-c", "user.email=t@example.com", *args],
                   check=True, capture_output=True)


def cell(name, src, host, yaml, mode=()):
    folder = SCRATCH / name
    folder.mkdir(parents=True)
    subprocess.run(["git", "init", "-q", "-b", "main", str(folder)], check=True)
    (folder / "AGENTS.md").write_text("# test\n", encoding="utf-8")
    git(folder, "add", "AGENTS.md")
    git(folder, "commit", "-qm", "init")
    git(folder, "remote", "add", "origin", str(SCRATCH / "o.git"))
    lines.append(f"\n## {name}: host {host}, chantier.yaml: {json.dumps(yaml)}")
    if yaml:
        (folder / "chantier.yaml").write_text(yaml, encoding="utf-8")
    _, out = run(src, folder, host, "file", "E", keep="^filed")
    cr_folder = folder / out.splitlines()[0].removeprefix("filed ").split(";")[0]
    (cr_folder / "03-change-spec.md").write_text("# E\n\nDo it.\n", encoding="utf-8")
    run(src, folder, host, "open", str(cr_folder), "--default-branch", "main", *mode, keep="^opened")
    path = folder / ".agents/changes/4-batch/batch.json"
    rec = json.loads(path.read_text("utf-8"))
    batch, cr = rec["id"], rec["crs"][0]["id"]
    lines.append(f"record host={rec['host']} effort={json.dumps(rec.get('effort'), sort_keys=True)}")
    run(src, folder, host, "foreman", "set", "local_foreman_t", "--epoch", "1", "--batch", batch, keep="^$")
    target = "stack" if mode else cr
    _, took = run(src, folder, host, "take", target, "--note", "why", "--epoch", "1", "--batch", batch,
                  keep=r"^\s*(Team:|team:)|brief|^refus")
    return folder, batch, cr, took, path


def show(src, folder, host, batch, cr, role="cr-driver"):
    _, out = run(src, folder, host, "brief", role, cr, "--lease", "1", "--batch", batch, keep=r"Team:|^team:|\.md")
    found = re.search(r"(\S+%s\.md)" % role, out)
    if found:
        brief = Path(found.group(1).strip("`'\""))
        if brief.is_file():
            hit = [ln for ln in brief.read_text("utf-8").splitlines() if re.match(r"\s*(Team:|team:)", ln)]
            lines.append("  in the brief file:")
            lines.extend("  " + clean(ln) for ln in hit)
    run(src, folder, host, "handoff", cr, "--batch", batch, keep=r"^\s*(Team:|team:)")


def yml(host, roles):
    return f"hosts:\n  {host}:\n    roles:\n" + "".join(
        f"      {r}:\n        {k}: {v}\n" for r, k, v in roles)


(SCRATCH / "home").mkdir(parents=True, exist_ok=True)
n = 0
for host in ("claude", "t3code", "copilot"):
    for team, roles in (("none", []), ("team", [("coder", "skills", "[jira]")])):
        n += 1
        f, b, c, _, _ = cell(f"c{n}-{host[:2]}-{team}", WT, host, yml(host, roles) if roles else "")
        show(WT, f, host, b, c)

# a configured role keeps its own effort; a reset worker gets the default
for host in ("claude", "t3code"):
    f, b, c, _, _ = cell(f"own-{host[:2]}", WT, host, yml(host, [
        ("coder", "effort", "low"), ("inspector", "effort", "default"), ("verifier", "effort", "xhigh")]))
    show(WT, f, host, b, c)

# stack driver
f, b, c, _, _ = cell("stk", WT, "t3code", "", mode=("--mode", "stack"))
run(WT, f, "t3code", "brief", "stack-driver", "stack", "--lease", "1", "--batch", b)

# a record with no effort (a batch opened before the key)
for name, roles in (("old-n", []), ("old-t", [("coder", "skills", "[jira]")])):
    f, b, c, _, path = cell(name, WT, "t3code", yml("t3code", roles) if roles else "")
    rec = json.loads(path.read_text("utf-8"))
    rec.pop("effort", None)
    path.write_text(json.dumps(rec), encoding="utf-8")
    lines.append("(`effort` removed from batch.json by hand)")
    show(WT, f, "t3code", b, c)

# before: the previous head
for name, roles in (("b-n", []), ("b-t", [("coder", "skills", "[jira]")])):
    f, b, c, _, _ = cell(name, OLD, "t3code", yml("t3code", roles) if roles else "")
    show(OLD, f, "t3code", b, c)

OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
