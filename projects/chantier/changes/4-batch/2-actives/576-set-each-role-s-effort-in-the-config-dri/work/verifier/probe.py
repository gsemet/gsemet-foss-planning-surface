"""The Verifier's probes of CR-576 on throwaway projects: `probe.py <worktree> <base> <scratch> <out>`.

Runs the real CLI (`uv run --project <source> chantier`) of the base and of the head.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

WT, BASE, SCRATCH, OUT = (Path(a).resolve() for a in sys.argv[1:5])
lines: list[str] = []

import atexit


def save() -> None:
    OUT.write_text(chr(10).join(lines) + chr(10), encoding="utf-8")


atexit.register(save)


def env(host: str) -> dict[str, str]:
    drop = ("CHANTIER", "CLAUDE", "T3CODE", "COPILOT", "AI_AGENT", "VIRTUAL_ENV", "PYTHONPATH")
    out = {k: v for k, v in os.environ.items() if not k.startswith(drop)}
    out |= {"CHANTIER_CONFIG_HOME": str(SCRATCH / "home"), "CHANTIER_HOST": host, "PYTHONUTF8": "1"}
    return out


def clean(text: str) -> str:
    for path, name in ((SCRATCH, "<scratch>"), (WT, "<worktree>")):
        for form in (path.as_posix(), str(path)):
            text = re.sub(re.escape(form), lambda _m, n=name: n, text, flags=re.I)
    home = Path.home()
    for form in (home.as_posix(), str(home)):
        text = re.sub(re.escape(form), "<home>", text, flags=re.I)
    return text.replace(home.name, "<user>")


def run(source: Path, folder: Path, host: str, *args: str, keep: str | None = None) -> str:
    argv = ["uv", "run", "--quiet", "--project", str(source), "chantier"]
    if folder.parent.name == "projects":
        argv += ["--project", str(folder)]
    done = subprocess.run(
        [*argv, *args], env=env(host), cwd=folder, capture_output=True, encoding="utf-8", check=False
    )
    text = done.stdout + done.stderr
    shown = text.rstrip().splitlines()
    if keep and done.returncode == 0:
        shown = [ln for ln in shown if re.search(keep, ln)]
    side = "base" if source == BASE else "head"
    lines.append(f"$ [{side}, host {host}] chantier {' '.join(args)}")
    lines.append(f"exit {done.returncode}")
    lines.extend(clean(ln) for ln in shown)
    lines.append("")
    return text


def git(folder: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-C", str(folder), "-c", "user.name=t", "-c", "user.email=t@example.com", *args],
        check=True,
        capture_output=True,
    )


def repo(folder: Path) -> None:
    folder.mkdir(parents=True)
    subprocess.run(["git", "init", "-q", "-b", "main", str(folder)], check=True)
    (folder / "AGENTS.md").write_text("# test\n", encoding="utf-8")
    git(folder, "add", "AGENTS.md")
    git(folder, "commit", "-qm", "init")


def config(folder: Path, host: str, roles: str | None) -> None:
    path = folder / "chantier.yaml"
    if roles is None:
        path.unlink(missing_ok=True)
        lines.append("(no chantier.yaml)")
        return
    body = ""
    for entry in roles.splitlines():  # `role: {key: value}`, written as a block mapping
        role, rest = entry.split(": ", 1)
        key, value = rest.strip("{}").split(": ")
        body += "      " + role + ":" + chr(10) + "        " + key + ": " + value + chr(10)
    text = f"hosts:\n  {host}:\n    roles:\n{body}"
    path.write_text(text, encoding="utf-8")
    lines.append(f"({path.relative_to(SCRATCH).as_posix()}:)")
    lines.extend("  " + ln for ln in text.splitlines())


ROLE = r"^(playbook|team)|^[a-z-]+: agent=|effort"

(SCRATCH / "home").mkdir(parents=True, exist_ok=True)
project = SCRATCH / "p"
repo(project)

lines.append("## 0. the PR description's yaml example, written as printed there")
pr = [
    "hosts:",
    "  claude:",
    "    roles:",
    "      cr-driver: {effort: default}   # no effort passed: the host's own default",
    "      coder: {effort: low}           # low | medium | high | xhigh | max",
]
(project / "chantier.yaml").write_text(chr(10).join(pr) + chr(10), encoding="utf-8")
lines.append("(p/chantier.yaml:)")
lines.extend("  " + ln for ln in pr)
run(WT, project, "claude", "playbook")
(project / "chantier.yaml").unlink()

lines.append("## 1. no effort configured: base and head")
for host in ("claude", "t3code", "copilot"):
    for source in (BASE, WT):
        run(source, project, host, "playbook", keep=ROLE)

lines.append("## 2. one project file")
for host in ("claude", "t3code"):
    config(project, host, "coder: {effort: low}")
    run(WT, project, host, "playbook", keep=ROLE)
    config(project, host, "cr-driver: {effort: default}")
    run(WT, project, host, "playbook", keep=ROLE)
    config(project, host, "coder: {effort: huge}")
    run(WT, project, host, "playbook")
    for value in ("low", "medium", "high", "xhigh", "max", "ultrathink"):
        config(project, host, f"coder: {{effort: {value}}}")
        run(WT, project, host, "playbook", keep=r"^coder:|effort \"")
    for reset in ("~", "null"):
        config(project, host, f"cr-driver: {{effort: {reset}}}")
        run(WT, project, host, "playbook", keep=r"^cr-driver:")
for value in ("low", "medium", "max", "huge", "default"):
    config(project, "copilot", f"coder: {{effort: {value}}}")
    run(WT, project, "copilot", "playbook", keep=ROLE)
lines.append("(control: the base on an effort key)")
config(project, "claude", "coder: {effort: low}")
run(BASE, project, "claude", "playbook")

lines.append("## 2b. an external planning surface: the layer's label")
surface = SCRATCH / "s"
demo = surface / "projects" / "demo"
demo.mkdir(parents=True)
subprocess.run(["git", "init", "-q", "-b", "main", str(surface)], check=True)
(demo / "checkout.yml").write_text("repo: .repo\nworktrees: ../../../wt\n", encoding="utf-8")
repo(demo / ".repo")
config(demo, "claude", "coder: {effort: low}")
run(WT, demo, "claude", "playbook", keep=ROLE)
config(demo, "claude", "cr-driver: {effort: default}")
run(WT, demo, "claude", "playbook", keep=ROLE)

lines.append("## 3. a batch keeps the effort it opened with")
batch_repo = SCRATCH / "b"
repo(batch_repo)
git(batch_repo, "remote", "add", "origin", str(SCRATCH / "origin.git"))
config(batch_repo, "claude", "coder: {effort: low}")
out = run(WT, batch_repo, "claude", "file", "Effort kept")
folder = batch_repo / out.splitlines()[0].removeprefix("filed ").split(";")[0]
(folder / "03-change-spec.md").write_text("# Effort kept\n\nDo it.\n", encoding="utf-8")
run(WT, batch_repo, "claude", "open", str(folder), "--default-branch", "main")
record_path = batch_repo / ".agents" / "changes" / "4-batch" / "batch.json"
record = json.loads(record_path.read_text("utf-8"))
batch, cr = record["id"], record["crs"][0]["id"]
run(WT, batch_repo, "claude", "brief", "coder", cr, "--batch", batch)
lines.append(f"batch.json effort: {json.dumps(record.get('effort'), sort_keys=True)}")
config(batch_repo, "claude", "coder: {effort: max}\ncr-driver: {effort: high}")
run(WT, batch_repo, "claude", "playbook", keep=r"^(coder|cr-driver):")
run(WT, batch_repo, "claude", "playbook", "--batch", batch, keep=ROLE)
run(WT, batch_repo, "claude", "handoff", cr, "--batch", batch, keep=r"^team:")
run(WT, batch_repo, "claude", "take", cr, "--epoch", "0", "--batch", batch, keep=r"^team:|^refus|effort")
record = json.loads(record_path.read_text("utf-8"))
record.pop("effort", None)
record_path.write_text(json.dumps(record), encoding="utf-8")
lines.append("(the `effort` entry removed from batch.json: a record made before the key)")
run(WT, batch_repo, "claude", "playbook", "--batch", batch, keep=ROLE)
run(WT, batch_repo, "claude", "handoff", cr, "--batch", batch, keep=r"^team:|^CR-|effort")

lines.append("## 3b. a batch opened with no chantier.yaml")
bare = SCRATCH / "n"
repo(bare)
git(bare, "remote", "add", "origin", str(SCRATCH / "origin.git"))
out = run(WT, bare, "claude", "file", "No file")
folder = bare / out.splitlines()[0].removeprefix("filed ").split(";")[0]
(folder / "03-change-spec.md").write_text("# No file" + chr(10) * 2 + "Do it." + chr(10), encoding="utf-8")
run(WT, bare, "claude", "open", str(folder), "--default-branch", "main", keep=r"^opened")
run(WT, bare, "claude", "playbook", "--batch", "batch-01", keep=r"^playbook|effort")

lines.append("## 3c. a weaker layer sets cr-driver high, the project file resets the whole role or all roles")
weak = surface / "chantier.yaml"
config(surface, "claude", "cr-driver: {effort: high}")
config(demo, "claude", "coder: {effort: low}")
run(WT, demo, "claude", "playbook", keep=r"^cr-driver:")
for text in (["hosts:", "  claude:", "    roles:", "      cr-driver: default"], ["hosts:", "  claude:", "    roles: default"]):
    (demo / "chantier.yaml").write_text(chr(10).join(text) + chr(10), encoding="utf-8")
    lines.append("(s/projects/demo/chantier.yaml:)")
    lines.extend("  " + ln for ln in text)
    run(WT, demo, "claude", "playbook", keep=r"^cr-driver:|problem|chantier.yaml:")

lines.append("## 4. the host rows as printed")
for host in ("claude", "t3code", "copilot"):
    run(WT, project, host, "host", "effort-at-start")

OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
