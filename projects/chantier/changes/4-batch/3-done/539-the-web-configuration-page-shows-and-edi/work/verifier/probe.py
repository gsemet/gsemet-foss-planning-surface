"""The Verifier's probe of CR-539 through a real board served from the head, on a scratch surface.

Run: python probe.py <scratch surface root> <worktree>. Prints one line per check, `ok` or `FAIL`,
with the evidence; ends with the count. Writes only in the scratch surface."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(sys.argv[1])
WORKTREE = Path(sys.argv[2])
PROJECT = ROOT / "projects" / "demo"
CLONE = PROJECT / ".repo"
FILE = PROJECT / "chantier.yaml"
FORGE = PROJECT / "changes" / "forge-journal.jsonl"
SERVER = json.loads((ROOT / ".git" / "chantier" / "server.json").read_text("utf-8"))
BASE = f"http://127.0.0.1:{SERVER['server']['port']}/api/v1/call/"
KEY = SERVER["key"]
FAILS: list[str] = []
FB = "fallback applies from the next agent start (a running agent keeps its model)"
APPLIES = "applies at the next batch"


def call(op: str, args: dict) -> tuple[int, dict]:
    req = urllib.request.Request(
        BASE + op,
        data=json.dumps(args).encode(),
        headers={"Content-Type": "application/json", "X-Chantier-Board-Key": KEY},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read())


def check(name: str, cond: bool, shown: object = "") -> None:
    print(("ok   " if cond else "FAIL ") + name + (f"  | {shown}" if shown != "" else ""))
    if not cond:
        FAILS.append(name)


_, board = call("board.get", {})
PID = board["data"]["projects"][0]["id"]
print("project id:", PID, "| server version:", board["data"]["version"])


def get() -> dict:
    code, body = call("config.get", {"project": PID})
    assert code == 200, body
    return body["data"]


def put(changes: list, dry: bool = False, sha: str | None = None) -> tuple[int, dict]:
    args = {"project": PID, "changes": changes, "base_sha256": sha or get()["sha256"]}
    if dry:
        args["dry_run"] = True
    return call("config.put", args)


def forge_lines() -> list[dict]:
    if not FORGE.is_file():
        return []
    return [json.loads(x) for x in FORGE.read_text("utf-8").splitlines() if x.strip()]


def raw() -> bytes:
    return FILE.read_bytes() if FILE.is_file() else b"<no file>"


def fb(host: str, change: object) -> dict:
    return {"host": host, "key": "fallback", "value": change}


def playbook(host: str) -> str:
    env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE_CODE", "T3CODE"))}
    env |= {"CHANTIER_HOST": host, "CLAUDE_CODE_ENTRYPOINT": "claude-desktop"}
    out = subprocess.run(
        ["uv", "run", "--no-sync", "--project", str(WORKTREE), "chantier", "--project",
         str(PROJECT), "playbook"],
        capture_output=True, text=True, env=env, cwd=ROOT, encoding="utf-8",
    )  # fmt: skip
    return next((x for x in out.stdout.splitlines() if x.startswith("fallback:")), f"<none> {out.returncode} {out.stderr[-300:]}")


# ---- 1. the view, shipped default -------------------------------------------------------------
print("\n== 1. the view (shipped default)")
v = get()
for host in ("claude", "copilot", "t3code"):
    f = v["hosts"][host].get("fallback")
    check(f"view {host}: fallback keys", f is not None and set(f) == {"layers", "effective", "layer", "overridden_by"}, f)
    check(f"view {host}: shipped default empty, layer null, not overridden",
          f["effective"] == [] and f["layer"] is None and f["overridden_by"] is None
          and set(f["layers"]) == {"defaults", "surface", "surface project", "repository"}, f)  # fmt: skip
check("no project file holds a fallback key", b"fallback" not in raw(), raw()[:80])
check("others lists no hosts.<host>.fallback", not any(o["path"].endswith(".fallback") for o in v["others"]),
      [o["path"] for o in v["others"] if "fallback" in o["path"]])  # fmt: skip
check("limits holds exactly the two limits", set(v["limits"]) == {"specifying.parallel", "batch.slots"}, sorted(v["limits"]))
check("no context key anywhere in the view", "context" not in json.dumps(v).lower())

# ---- 2. writes per host -----------------------------------------------------------------------
print("\n== 2. writes per host (dry run, then save), the view and playbook")
LISTS = {
    "claude": (["claude-sonnet-5-5"], ["claude-sonnet-5-5", "claude-haiku-5-5"]),
    "copilot": (["gpt-6.1-terra"], ["gpt-6.1-sol", "gpt-6.1-terra"]),
    "t3code": (["openai/gpt-6"], ["openai/gpt-6", "anthropic/claude-sonnet"]),
}
START = "﻿# my project file\nspecifying:\n  parallel: 3 # mine\n"
for host, (one, two) in LISTS.items():
    FILE.write_bytes(START.encode())
    before_forge = len(forge_lines())
    before = raw()
    code, dry = put([fb(host, one)], dry=True)
    check(f"{host}: dry run of one model is 200 and writes nothing", code == 200 and raw() == before, (code, dry.get("error")))
    code, ans = put([fb(host, one)])
    want = START + f"hosts:\n  {host}:\n    fallback:\n      - {one[0]}\n"
    check(f"{host}: list of one written, BOM, comments, other keys, LF", code == 200 and raw() == want.encode(), raw())
    check(f"{host}: answer lines", ans["data"]["lines"] == [f"wrote {ans['data']['view']['file']}", FB], ans["data"]["lines"])
    check(f"{host}: board journal word", ans["data"]["journal"][0]["text"] == f"fallback = {one[0]} ({host})", ans["data"]["journal"][0]["text"])
    new = forge_lines()[before_forge:]
    check(f"{host}: one config@1 for hosts.{host}.fallback, old null, new text",
          len(new) == 1 and new[0]["type"] == "config@1" and new[0]["key"] == f"hosts.{host}.fallback"
          and new[0]["old"] is None and new[0]["new"] == one[0] and "skipped" not in json.dumps(ans), new)  # fmt: skip
    before_forge = len(forge_lines())
    code, ans = put([fb(host, two)])
    want = START + f"hosts:\n  {host}:\n    fallback:\n      - {two[0]}\n      - {two[1]}\n"
    check(f"{host}: list of two replaces the list of one", code == 200 and raw() == want.encode(), raw())
    new = forge_lines()[before_forge:]
    check(f"{host}: config@1 old/new joined texts", len(new) == 1 and new[0]["old"] == one[0]
          and new[0]["new"] == ", ".join(two) and not ans.get("error"), (new, ans.get("error")))  # fmt: skip
    check(f"{host}: board word for two", ans["data"]["journal"][0]["text"] == f"fallback = {', '.join(two)} ({host})", ans["data"]["journal"][0]["text"])
    held = get()["hosts"][host]["fallback"]
    check(f"{host}: view effective and layer", [m["id"] for m in held["effective"]] == two and held["layer"] == "surface project"
          and held["layers"]["surface project"] == two, held)  # fmt: skip
    line = playbook(host)
    at = [line.find(i) for i in two]
    check(f"{host}: playbook fallback line same models same order", all(a >= 0 for a in at) and at == sorted(at) and "[surface project]" in line, line)
    before_forge = len(forge_lines())
    code, ans = put([fb(host, two)])
    check(f"{host}: a save that moves nothing appends no config@1", code == 200 and len(forge_lines()) == before_forge, (code, forge_lines()[before_forge:]))
    before_forge = len(forge_lines())
    code, ans = put([fb(host, None)])
    check(f"{host}: null removes the key and the maps it empties", code == 200 and raw() == START.encode(), raw())
    new = forge_lines()[before_forge:]
    check(f"{host}: null's config@1 new null", len(new) == 1 and new[0]["new"] is None and new[0]["old"] == ", ".join(two), new)

print("\n== 2b. replace a plain default; null keeps a role reset")
FILE.write_bytes(b"hosts:\n  copilot:\n    fallback: default\n")
code, ans = put([fb("copilot", ["gpt-6.1-sol"])])
check("a list replaces a plain default", code == 200 and raw() == b"hosts:\n  copilot:\n    fallback:\n      - gpt-6.1-sol\n", raw())
FILE.write_bytes(b"hosts:\n  copilot:\n    fallback: [gpt-6.1-sol]\n    roles:\n      coder:\n        model: default\n")
code, ans = put([fb("copilot", None)])
check("null keeps a role's own reset", code == 200 and raw() == b"hosts:\n  copilot:\n    roles:\n      coder:\n        model: default\n", raw())

print("\n== 2c. refusals: nothing written, the CLI's text")
FILE.write_bytes(START.encode())
REFUSED = [
    ("empty list", "copilot", []), ("scalar", "copilot", "gpt-6.1-sol"), ("non-text item", "copilot", [1]),
    ("duplicate", "copilot", ["gpt-6.1-sol", "gpt-6.1-sol"]), ("item default", "copilot", ["default"]),
    ("unknown model", "copilot", ["gpt-nope"]), ("inherit on t3code", "t3code", ["inherit"]),
]  # fmt: skip
for name, host, value in REFUSED:
    before_forge = len(forge_lines())
    c1, dry = put([fb(host, value)], dry=True)
    c2, ans = put([fb(host, value)])
    check(f"refused {name}: dry {c1}, save {c2}, nothing written",
          c1 == c2 and c1 in (400, 409) and raw() == START.encode() and len(forge_lines()) == before_forge,
          f"{c2}: {ans.get('error')!r}")  # fmt: skip
sha = get()["sha256"]
FILE.write_bytes(START.encode() + b"# touched\n")
code, ans = put([fb("copilot", ["gpt-6.1-sol"])], sha=sha)
check("a stale hash writes nothing", code == 409 and raw() == START.encode() + b"# touched\n", (code, ans.get("error"), ans.get("data")))

# ---- 1b. layers and override -----------------------------------------------------------------
print("\n== 1b. layers, reset, the repository's override")
(ROOT / "chantier.yaml").write_bytes(b"hosts:\n  claude:\n    fallback: [sonnet]\n  copilot:\n    fallback: default\n")
FILE.write_bytes(b"hosts:\n  claude:\n    fallback: [haiku]\n")
(CLONE / "chantier.yaml").write_bytes(b"hosts:\n  claude:\n    fallback: [opus, sonnet]\n")
v = get()
c, p = v["hosts"]["claude"]["fallback"], v["hosts"]["copilot"]["fallback"]
print("claude fallback:", json.dumps(c))
print("copilot fallback:", json.dumps(p))
check("layers list / reset / null", c["layers"] == {"defaults": None, "surface": ["sonnet"], "surface project": ["haiku"], "repository": ["opus", "sonnet"]}
      and p["layers"]["surface"] == "reset" and p["layers"]["surface project"] is None)  # fmt: skip
check("repository's list overrides, shown with overridden_by", c["layer"] == "repository" and c["overridden_by"] is not None
      and [m["id"] for m in c["effective"]] == ["claude-opus-5-5", "claude-sonnet-5-5"], (c["layer"], c["overridden_by"]))  # fmt: skip
check("effective entries are {id, name}", all(set(m) == {"id", "name"} for m in c["effective"]))
code, ans = put([fb("claude", ["claude-haiku-5-5"])])
check("a list save under a repository override says overridden by", code == 200 and ans["data"]["journal"][0]["text"].endswith(f", overridden by {c['overridden_by']}"), ans["data"]["journal"][0]["text"])
(CLONE / "chantier.yaml").unlink()
(ROOT / "chantier.yaml").unlink()

# ---- 3. effect lines ---------------------------------------------------------------------------
print("\n== 3. the answer's effect lines")
FILE.write_bytes(START.encode())
code, ans = put([{"host": "copilot", "role": "coder", "key": "model", "value": "gpt-6.1-terra"}, fb("copilot", ["gpt-6.1-sol"])])
check("role + list: both lines, the role line last", code == 200 and ans["data"]["lines"][-2:] == [FB, APPLIES], ans["data"]["lines"])
code, ans = put([{"host": "copilot", "role": "coder", "key": "model", "value": "gpt-6.1-sol"}])
check("role only: applies at the next batch, no fallback line", code == 200 and ans["data"]["lines"][-1] == APPLIES and FB not in ans["data"]["lines"], ans["data"]["lines"])
code, ans = put([{"key": "batch.slots", "value": 2}])
check("limits only: neither line", code == 200 and FB not in ans["data"]["lines"] and APPLIES not in ans["data"]["lines"], ans["data"]["lines"])
code, j = call("journal.get", {"project": PID})
print("board journal tail:", json.dumps(j["data"])[-600:])

print(f"\n{len(FAILS)} failed: {FAILS}")
