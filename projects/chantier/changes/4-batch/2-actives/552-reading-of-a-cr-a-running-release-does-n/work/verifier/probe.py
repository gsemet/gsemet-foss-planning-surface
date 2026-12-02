"""Verifier probe of CR-552: a throwaway repository, the CLI at the head, run as a subprocess.
usage: python probe.py <scratch folder> <worktree> <scenario>"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

scratch, wt, scenario = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
proj = scratch / f"proj-{scenario}"
PR = "https://github.com/o/r/pull/346"
env = {
    **os.environ,
    "CHANTIER_HOST": "claude",
    "CLAUDE_CODE_ENTRYPOINT": "claude-desktop",
    "CHANTIER_CONFIG_HOME": str(scratch / "cfg"),
}
for v in ("CHANTIER_ROOT", "CHANTIER_BATCH", "CLAUDE_CODE_SESSION_ID", "T3CODE_THREAD_ID"):
    env.pop(v, None)


def sh(*a: str, cwd: Path = proj) -> str:
    return subprocess.run(a, cwd=cwd, check=True, capture_output=True, text=True).stdout


def ch(*a: object, ok: bool = True) -> list[str]:
    cmd = ["uv", "run", "--no-sync", "--project", str(wt), "chantier", *map(str, a)]
    p = subprocess.run(cmd, cwd=proj, env=env, capture_output=True, text=True, encoding="utf-8")
    print(f"$ chantier {' '.join(map(str, a))}   -> exit {p.returncode}")
    for ln in p.stdout.splitlines():
        print("  " + ln)
    for ln in p.stderr.splitlines():
        print("  ERR " + ln)
    if ok:
        assert p.returncode == 0, p.stderr
    return p.stdout.splitlines() + p.stderr.splitlines()


if proj.exists():
    shutil.rmtree(proj, onexc=lambda f, p, e: (os.chmod(p, 0o700), f(p)))
proj.mkdir(parents=True)
sh("git", "init", "-q", "-b", "main", str(proj))
(proj / "README.md").write_text("demo\n")
(proj / "AGENTS.md").write_text("# Project instructions\n\nRun `just check`.\n")
sh("git", "add", ".")
sh("git", "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "init")
sh("git", "remote", "add", "origin", "git@gitlab.example.com:acme/demo.git")

changes = proj / ".agents" / "changes"
rec_path = lambda: changes / "4-batch" / "batch.json"  # noqa: E731


def rec() -> dict:
    return json.loads(rec_path().read_text("utf-8"))


def patch(cr: str, **f: object) -> None:
    r = rec()
    r["crs"] = [{**c, **f} if c["id"] == cr else c for c in r["crs"]]
    rec_path().write_text(json.dumps(r), encoding="utf-8")


def prepared(title: str) -> Path:
    out = ch("file", title)
    folder = proj / out[0].removeprefix("filed ").split(";")[0]
    (folder / "03-change-spec.md").write_text(f"# {title}\n\nDo it.\n", encoding="utf-8")
    return folder


def drop_arrived() -> None:
    j = changes / "forge-journal.jsonl"
    if j.exists():
        j.unlink()


def add(title: str, *flags: str) -> str:
    f = prepared(title)
    drop_arrived()
    ch("order", "add", "--note", f, *flags)
    return rec()["crs"][-1]["id"]


a_folder = prepared("Alpha")
drop_arrived()
mode = ("--mode", "stack") if "stack" in scenario else ()
ch("open", a_folder, "--default-branch", "main", *mode)
env["CHANTIER_BATCH"] = rec()["id"]
ch("foreman", "set", "local_foreman_t", "--epoch", 1)
a = rec()["crs"][0]["id"]
rel1 = add("Release one", "--release")
rel2 = add("Release two", "--release") if "two" in scenario else None
patch(rel1, status="working", attempts=1)
if rel2:
    patch(rel2, status="working", attempts=1)
late = add("Late")  # added once the releases have started: they do not wait for it
print("IDS", a, rel1, rel2, late)
print("after:", {c["id"]: c.get("after") for c in rec()["crs"]})
draft = "draft" in scenario
patch(late, status="ready", attempts=1, pr=PR, pr_draft=draft, stacked="stack" in scenario)
if "acted" in scenario:
    line = {"t": "2026-12-02T00:00:00Z", "actor": "driver", "kind": "release-go", "cr": rel1,
            "action": "tag v1", "result": "go"}
    with (changes / "4-batch" / "events.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps(line) + "\n")

sys.path.insert(0, str(wt / "skills/chantier/scripts/cli/src"))
os.chdir(proj)
os.environ.update({k: v for k, v in env.items() if k.startswith("CHANTIER")})
from chantier.commands import forge_stack  # noqa: E402
from chantier.core.records import read_batch_json  # noqa: E402
from chantier.core.repo import Repo  # noqa: E402
from chantier.status.write import write_batch  # noqa: E402

here = Repo.find(proj)


def d_now():
    return read_batch_json(here.store, rec_path())


def status_files(tag: str) -> None:
    print(f"\n=== STATUS files {tag} (written in-process by write_batch, as a saved change does)")
    write_batch(here, d_now(), changes / "4-batch")
    for p in (changes / "4-batch", changes / rec()["crs"][-1]["path"]):
        j = json.loads((p / "STATUS.json").read_text("utf-8"))
        rows = [r for r in j["crs"] if r["cr"] == late] if "crs" in j else [j]
        print(p.name, "STATUS.json label:", [r.get("label") for r in rows])
        md = (p / "STATUS.md").read_text("utf-8")
        print(p.name, "STATUS.md:", [x.strip()[:300] for x in md.splitlines() if late in x and ("PR in draft" in x or "ready" in x)])


def show(tag: str) -> None:
    print(f"\n########## {tag}")
    ch("status")
    ch("judge", late, "--epoch", 1)
    status_files(tag)
    c = next(x for x in d_now().crs if x.id == late)
    print("forge-stack row `held` =", repr(forge_stack._row(d_now(), here, c, "4")["held"]))


show("BEFORE `order after`")
if "stack" in scenario:
    print("\n=== stack --out-of-draft (refusal)")
    ch("stack", "--out-of-draft", late, ok=False)
print("\n=== AFTER `order after <release> --add <cr>`")
for r in [rel1] + ([rel2] if rel2 else []):
    ch("order", "after", r, "--add", late, ok=("acted" not in scenario and "stack" not in scenario))
show("AFTER `order after`")
