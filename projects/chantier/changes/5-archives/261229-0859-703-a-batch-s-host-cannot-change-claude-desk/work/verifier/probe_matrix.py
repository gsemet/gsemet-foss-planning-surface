"""Verifier probe for CR-703: the host matrix, each cell by the real CLI on a scratch project.

usage: probe_matrix.py <worktree> <scratch folder> <report file>

Every id is made up. The session's host is given by the host's own environment variables
(CHANTIER_HOST stays unset), HOME/USERPROFILE and the config home are empty scratch folders."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

WT, ROOT, REPORT = (Path(a).resolve() for a in sys.argv[1:4])

PROJECT_CONFIG = """hosts:
  claude:
    roles:
      coder:
        agent: claude-coder
    timing:
      steering_wake: 40m
  t3code:
    roles:
      coder:
        agent: t3-coder
    timing:
      steering_wake: 20m
  copilot:
    timing:
      steering_wake: 50m
"""

ENVS = {
    "claude": lambda own: {
        "CLAUDE_CODE_ENTRYPOINT": "claude-desktop",
        "CLAUDE_CODE_SESSION_ID": own,
    },
    "t3code": lambda own: {
        "T3CODE_THREAD_ID": own,
        "CLAUDE_CODE_ENTRYPOINT": "t3-code",
        "CLAUDE_CODE_SESSION_ID": f"native-of-{own}",
    },
    "copilot": lambda own: {"COPILOT_CLI": "1", "COPILOT_AGENT_SESSION_ID": own},
}


def clean_env() -> dict[str, str]:
    drop = ("CHANTIER", "CLAUDE", "T3CODE", "COPILOT", "AI_AGENT", "VIRTUAL_ENV")
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith(drop)}
    home = ROOT / "home"
    env.update(
        HOME=str(home),
        USERPROFILE=str(home),
        CHANTIER_CONFIG_HOME=str(ROOT / "cfg"),
        CHANTIER_CLAUDE_PROJECTS=str(ROOT / "transcripts"),
        CHANTIER_T3CODE_DATA=str(ROOT / "t3"),
        PYTHONUTF8="1",
    )
    return env


UV = os.environ.get("UV") or "uv"


def run(repo: Path, host: str, own: str, *args: str) -> list[str]:
    cmd = [UV, "run", "--no-sync", "--project", str(WT), "chantier", *args]
    done = subprocess.run(
        cmd,
        cwd=repo,
        env={**clean_env(), **ENVS[host](own)},
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if done.returncode:
        raise SystemExit(f"{repo.name}: {args}: exit {done.returncode}\n{done.stdout}{done.stderr}")
    return done.stdout.splitlines()


def git(repo: Path, *args: str) -> None:
    who = ["-c", "user.name=t", "-c", "user.email=t@example.com"]
    subprocess.run(["git", "-C", str(repo), *who, *args], check=True, capture_output=True)


def make_project(name: str, config: str | None) -> Path:
    repo = ROOT / name
    repo.mkdir(parents=True)
    subprocess.run(["git", "init", "--quiet", "-b", "main", str(repo)], check=True)
    (repo / "README.md").write_text("probe\n", encoding="utf-8")
    (repo / "AGENTS.md").write_text("# Project instructions\n\nRun `just check`.\n", "utf-8")
    if config:
        (repo / "chantier.yaml").write_text(config, encoding="utf-8")
    git(repo, "add", ".")
    git(repo, "commit", "--quiet", "-m", "init")
    git(repo, "remote", "add", "origin", "git@gitlab.example.com:acme/probe.git")
    return repo


def batch_file(repo: Path, name: str) -> Path:
    return repo / ".agents" / "changes" / "4-batch" / name


def record(repo: Path) -> dict:
    return json.loads(batch_file(repo, "batch.json").read_text("utf-8"))


def host_events(repo: Path) -> list[dict]:
    lines = batch_file(repo, "events.jsonl").read_text("utf-8").splitlines()
    return [e for e in map(json.loads, lines) if "host" in (e.get("kind"), e.get("event"))]


def shown(d: dict) -> dict:
    team = d.get("playbook")
    return {
        "host": d.get("host"),
        "epoch": d.get("foreman_epoch"),
        "timing": d.get("timing"),
        "coder_agent": (team["roles"].get("coder", {}).get("agent") if team else "no team recorded"),
        "claim_hosts": [c.get("host") for c in d.get("foreman_claims", [])],
    }


def cell(number: str, old: str, new: str, expected: str, config: str | None) -> dict:
    repo = make_project(number, config)
    first, second = f"made-up-{old}-1", f"made-up-{new}-2"
    filed = run(repo, old, first, "file", "A")
    folder = repo / filed[0].removeprefix("filed ").split(";")[0]
    (folder / "03-change-spec.md").write_text("# A\n\nDo it.\n", encoding="utf-8")
    run(repo, old, first, "open", str(folder), "--default-branch", "main")
    run(repo, old, first, "foreman", "set", "s-typed-1", "--epoch", "1")
    run(repo, old, first, "foreman", "transcript", first, "--epoch", "1")
    before = record(repo)
    batch = before["id"]
    out = run(repo, new, second, "foreman", "set", "s-typed-2", "--epoch", "2")
    after = record(repo)
    changed = sorted(k for k in {*before, *after} if before.get(k) != after.get(k))
    events = host_events(repo)
    transcript = run(repo, new, second, "foreman", "transcript", second, "--epoch", "2")
    last = record(repo)
    driver = run(repo, new, second, "host", "start-driver", "--batch", batch)

    hosts = [x for x in out if x.startswith("host:")]
    warnings = [x for x in out if x.startswith("warning:")]
    nxt = [x for x in out if x.startswith("next:")]
    checks: dict[str, bool] = {"one next: line, last": len(nxt) == 1 and out[-1] == nxt[0]}
    if expected == "moves":
        checks |= {
            "one host: line, moved": hosts == [f"host: {batch} moved from {old} to {new}"],
            "record host is the new one": after["host"] == new,
            "next: names brief foreman and the new host": (
                f"does not name {new}, run $CHANTIER brief foreman --batch {batch} --epoch 2"
                in nxt[0]
            ),
            "one host event": len(events) == 1,
            "old claim got the old host": shown(after)["claim_hosts"][0] == old,
            "new claim carries the new host": shown(last)["claim_hosts"][-1] == new,
        }
        if config:
            want = {"claude": "claude-coder", "t3code": "t3-coder"}[new]
            checks["team of the new host"] = shown(after)["coder_agent"] == want
            checks["timing changed"] = before.get("timing") != after.get("timing")
    else:
        line = f"host: {batch} stays on {old}: a batch does not move to or from copilot"
        want_lines = [line] if expected == "stays" else []
        checks |= {
            "host: lines as expected": hosts == want_lines,
            "no warning": not warnings,
            "next: has no move clause": "does not name" not in nxt[0],
            "host, timing, team unchanged": not {"host", "timing", "playbook"} & set(changed),
            "no host event": not events,
        }
    return {
        "number": number,
        "old": old,
        "new": new,
        "expected": expected,
        "config": "repository chantier.yaml (below)" if config else "no user file",
        "before": shown(before),
        "out": out,
        "after": shown(after),
        "changed": changed,
        "events": events,
        "transcript": transcript,
        "last": shown(last),
        "driver": driver,
        "checks": checks,
    }


def main() -> None:
    head = subprocess.run(
        ["git", "-C", str(WT), "rev-parse", "HEAD"], capture_output=True, text=True, check=True
    ).stdout.strip()
    for name in ("home", "cfg", "transcripts", "t3"):
        (ROOT / name).mkdir(parents=True, exist_ok=True)
    cells = [
        ("c1", "claude", "t3code", "moves", PROJECT_CONFIG),
        ("c2", "t3code", "claude", "moves", PROJECT_CONFIG),
        ("c3", "claude", "claude", "same", PROJECT_CONFIG),
        ("c4", "t3code", "t3code", "same", PROJECT_CONFIG),
        ("c5", "claude", "copilot", "stays", PROJECT_CONFIG),
        ("c6", "copilot", "t3code", "stays", PROJECT_CONFIG),
        ("d1", "claude", "t3code", "moves", None),
        ("d2", "t3code", "claude", "moves", None),
    ]
    results = [cell(*c) for c in cells]
    out = [f"Head: {head}", "", "```yaml", PROJECT_CONFIG.rstrip(), "```", ""]
    for r in results:
        verdict = "PASS" if all(r["checks"].values()) else "FAIL"
        out += [
            f"## {r['number']}: {r['old']} -> {r['new']}, expected {r['expected']}: {verdict}",
            "",
            f"Judged SHA: {head}. Config: {r['config']}.",
            "",
            "Command (claiming session): `chantier foreman set s-typed-2 --epoch 2`",
            "",
            "```text",
            *r["out"],
            "```",
            "",
            f"batch.json before: `{json.dumps(r['before'])}`",
            "",
            f"batch.json after: `{json.dumps(r['after'])}`",
            "",
            f"Top-level keys changed by the claim: `{r['changed']}`",
            "",
            f"`host` events: `{json.dumps(r['events'])}`",
            "",
            f"Then `foreman transcript made-up-{r['new']}-2 --epoch 2`:",
            "",
            "```text",
            *r["transcript"],
            "```",
            "",
            f"batch.json after it: `{json.dumps(r['last'])}`",
            "",
            "Then `host start-driver`:",
            "",
            "```text",
            *r["driver"],
            "```",
            "",
            "Checks: " + "; ".join(f"{k}: {'ok' if v else 'NO'}" for k, v in r["checks"].items()),
            "",
        ]
        print(r["number"], r["old"], "->", r["new"], verdict, r["checks"])
    REPORT.write_text("\n".join(out), encoding="utf-8")


main()
