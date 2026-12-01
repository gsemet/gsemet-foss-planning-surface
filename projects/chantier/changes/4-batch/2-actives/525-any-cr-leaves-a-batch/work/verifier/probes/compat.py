"""Run the base and the head CLI on two identical copies of the live batch's records and compare.

usage: compat.py            (writes <evidence>/compat-<side>.log and compat-diff.log)
No network: `gh` and `glab` are stubs that fail. Nothing outside this script's folder is written
but the three logs.
"""

from __future__ import annotations

import difflib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE.parents[1] / "verifier" / "evidence"
WORKTREE = Path("<worktree>")
ROOTS = {"b": HERE / "base", "h": WORKTREE}
NAMES = {"b": "base", "h": "head"}
STUB = HERE / "k" / "stub"


def clean(text: str, side: str) -> str:
    out = text.replace("\\\\", "/").replace("\\", "/")
    pairs = ((HERE / "k" / side).as_posix(), "<copy>"), (ROOTS[side].as_posix(), "<code>"), (
        HERE.as_posix(), "<scratch>"), (Path.home().as_posix(), "<home>")
    for path, word in pairs:
        out = re.sub(re.escape(path), word, out, flags=re.IGNORECASE)
    return re.sub(re.escape(Path.home().name), "<user>", out, flags=re.IGNORECASE)


def env(side: str) -> dict[str, str]:
    e = {k: v for k, v in os.environ.items()
         if not k.upper().startswith(("CHANTIER", "CLAUDE", "UV_"))}
    e.update(
        PYTHONPATH=str(ROOTS[side] / "skills/chantier/scripts/cli/src"),
        CHANTIER_SKILL_DIR=str(ROOTS[side] / "skills/chantier"),
        CHANTIER_CONFIG_HOME=str(HERE / "k" / side / "config"),
        CHANTIER_CLAUDE_PROJECTS=str(HERE / "k" / side / "claude-projects"),
        PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8",
        GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="core.longpaths", GIT_CONFIG_VALUE_0="true",
        PATH=str(STUB) + os.pathsep + e.get("PATH", ""))
    return e


def surface(side: str) -> Path:
    return HERE / "k" / side / "surface" / "projects" / "chantier"


def run(side: str, *args: str) -> list[str]:
    cmd = [str(WORKTREE / ".venv/Scripts/python.exe"), "-m", "chantier", "--project",
           str(surface(side)), *args, *([] if args[0] == "interests" else ["--batch", "batch-32"])]
    p = subprocess.run(cmd, env=env(side), cwd=HERE / "k" / side, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    out = [f"$ chantier {' '.join(cmd[5:])}  -> exit {p.returncode}"]
    out += [f"  {x}" for x in p.stdout.splitlines()]
    out += [f"  stderr: {x}" for x in p.stderr.splitlines()]
    return [clean(x, side) for x in out]


def record(side: str) -> dict:
    return json.loads((surface(side) / "changes/4-batch/batch.json").read_text("utf-8"))


def snapshot(side: str) -> dict[str, bytes]:
    root = surface(side) / "changes/4-batch"
    return {n: (root / n).read_bytes() for n in ("batch.json", "events.jsonl")}


def restore(side: str, snap: dict[str, bytes]) -> None:
    for name, data in snap.items():
        (surface(side) / "changes/4-batch" / name).write_bytes(data)


def git(side: str, *args: str) -> str:
    who = {f"GIT_{r}_{k}": v for r in ("AUTHOR", "COMMITTER") for k, v in
           (("NAME", "probe"), ("EMAIL", "probe@example.invalid"),
            ("DATE", "2026-12-01T00:00:00+00:00"))}
    p = subprocess.run(["git", "-C", str(HERE / "k" / side / "chantier"), *args],
                       env={**env(side), **who}, capture_output=True, text=True, check=True)
    return p.stdout.strip()


def delta(a, b, at: str = "") -> list[str]:
    """Every path whose value differs between two JSON values."""
    if isinstance(a, dict) and isinstance(b, dict):
        out = []
        for k in sorted(set(a) | set(b)):
            if k not in a:
                out.append(f"added {at}.{k} = {json.dumps(b[k])[:160]}")
            elif k not in b:
                out.append(f"removed {at}.{k} (was {json.dumps(a[k])[:160]})")
            else:
                out += delta(a[k], b[k], f"{at}.{k}")
        return out
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        out = []
        for i, (x, y) in enumerate(zip(a, b)):
            label = x.get("id", i) if isinstance(x, dict) else i
            out += delta(x, y, f"{at}[{label}]")
        return out
    return [] if a == b and type(a) is type(b) else [
        f"changed {at}: {json.dumps(a)[:160]} -> {json.dumps(b)[:160]}"]


ROUNDTRIP = """
import json, sys
from pathlib import Path
from chantier.core.records import BatchRecord, EventRecord
root = Path(sys.argv[1])
raw = json.loads((root / 'batch.json').read_text('utf-8'))
model = BatchRecord.model_validate(raw)
back = model.to_data()
lines = [l for l in (root / 'events.jsonl').read_text('utf-8').splitlines() if l.strip()]
events = [EventRecord.model_validate_json(l) for l in lines]
same_events = sum(e.to_data() == json.loads(l) for e, l in zip(events, lines))
print('batch.json loads; load then dump equals the file:', back == raw)
print('keys in file order kept for every CR:', all(sorted(a) == sorted(b) for a, b in zip(raw['crs'], back['crs'])))
print('batch.json: CRs', len(model.crs), 'orders', len(model.orders), 'asks', len(model.asks))
print('events.jsonl:', len(lines), 'lines load;', same_events, 'dump back equal')
"""


def main() -> None:
    shutil.rmtree(STUB, ignore_errors=True)
    STUB.mkdir(parents=True)
    for tool in ("gh", "glab"):
        (STUB / f"{tool}.cmd").write_text(
            "@echo stub forge: no network in this probe 1>&2\r\n@exit /b 1\r\n", newline="")
    logs: dict[str, list[str]] = {"b": [], "h": []}
    for side, log in logs.items():
        log.append(f"== {NAMES[side]} code, its own identical copy of the live records ==")
        log.append("== 1. load and dump through the side's own record model ==")
        p = subprocess.run(
            [str(WORKTREE / ".venv/Scripts/python.exe"), "-c", ROUNDTRIP,
             str(surface(side) / "changes/4-batch")], env=env(side), cwd=HERE / "k" / side,
            capture_output=True, text=True, encoding="utf-8")
        log += [clean(x, side) for x in (p.stdout + p.stderr).splitlines()]
        log.append("== 2. read-only commands ==")
        before = record(side)
        for args in (("status",), ("handoff", "CR-524"), ("handoff", "CR-525"),
                     ("handoff", "CR-526"), ("handoff", "CR-523"), ("next", "--epoch", "2"),
                     ("interests",), ("judge", "CR-523", "--epoch", "2"),
                     ("take", "CR-524", "--epoch", "2")):
            log += run(side, *args)
        found = delta(before, record(side))
        log.append(f"batch.json differences after these commands: {found or 'none'}")
        snap = snapshot(side)
        log.append("== 3. one command that rewrites the record: `order note` ==")
        before = record(side)
        log += run(side, "order", "note", "CR-524", "--note", "verifier probe on a copy")
        log += [clean(f"  record delta: {x}", side) for x in delta(before, record(side))]
        log.append("== 4. (record restored) the release's waits: `order after CR-524` ==")
        restore(side, snap)
        for args in (("--remove", "CR-526"), ("--add", "CR-526")):
            before = record(side)
            log += run(side, "order", "after", "CR-524", *args)
            log += [clean(f"  record delta: {x}", side) for x in delta(before, record(side))]
        log += run(side, "status")
        log.append("== 5. (record restored) the older batch-level grant: change CR-524's grant ==")
        restore(side, snap)
        for note in ("releases=1", "budget=50"):
            before = record(side)
            log += run(side, "order", "grant", "CR-524", "--note", note)
            log.append(clean(
                f"  record: batch budget_usd {before.get('budget_usd')} -> "
                f"{record(side).get('budget_usd')}; batch release {before.get('release')} -> "
                f"{record(side).get('release')}; CR-524 grant -> "
                f"{next(c for c in record(side)['crs'] if c['id'] == 'CR-524').get('grant')}", side))
        log.append("== 6. (record restored) prepared state: CR-525, CR-526 handed back ready, "
                   "stacked ==")
        restore(side, snap)
        d = record(side)
        crs = {c["id"]: c for c in d["crs"]}
        low = "00b7fed76807dfdb783de51d3117b06684d6625c"
        top = git(side, "commit-tree", f"{low}^{{tree}}", "-p", low, "-m", "probe: CR-526")
        git(side, "update-ref", f"refs/heads/{crs['CR-526']['branch']}", top)
        git(side, "update-ref", f"refs/heads/{crs['CR-525']['branch']}", low)
        for cr, head, n in (("CR-525", low, 494), ("CR-526", top, 902)):
            crs[cr].update(status="ready", pr=f"https://github.com/gsemet/chantier/pull/{n}",
                           pr_draft=False, head=head)
            crs[cr].pop("agent", None)
            crs[cr].pop("lease", None)
        (surface(side) / "changes/4-batch/batch.json").write_text(
            json.dumps(d, indent=2) + chr(10), encoding="utf-8", newline=chr(10))
        log.append(clean(f"  prepared: CR-525 head {low[:7]}; CR-526 head {top[:7]} (a commit "
                         "made on top of it in the scratch clone)", side))
        for args in (("status",), ("next", "--epoch", "2"), ("take", "CR-524", "--epoch", "2")):
            before = record(side)
            log += run(side, *args)
        log += [clean(f"  record delta of the take: {x}", side)
                for x in delta(before, record(side))]
    for side, log in logs.items():
        (EVIDENCE / f"compat-{NAMES[side]}.log").write_text(
            "\n".join(log) + "\n", encoding="utf-8", newline="\n")
    diff = list(difflib.unified_diff(logs["b"], logs["h"], "base", "head", n=1, lineterm=""))
    (EVIDENCE / "compat-diff.log").write_text(
        "\n".join(diff) + "\n", encoding="utf-8", newline="\n")
    print(len(logs["b"]), "base lines;", len(logs["h"]), "head lines;", len(diff), "diff lines")


if __name__ == "__main__":
    sys.exit(main())
