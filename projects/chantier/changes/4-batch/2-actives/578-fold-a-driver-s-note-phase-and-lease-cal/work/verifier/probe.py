"""Verifier probe of CR-578: the head's CLI, as subprocesses, on a scratch repository.

Run from the head worktree's environment; the argument is the scratch folder (must not exist).
"""

import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

WT = "C:/Users/gaeta/Projets/chantier.worktrees/batch-33-CR-578"
ROOT = Path(sys.argv[1])
REPO, REMOTE = ROOT / "p", ROOT / "r.git"
FOLDER = REPO / ".agents" / "changes" / "4-batch"
PR = "https://example.invalid/acme/demo/pull/7"

ENV = {
    k: v
    for k, v in os.environ.items()
    if not k.startswith(("CHANTIER_", "CLAUDE", "T3CODE", "COPILOT", "AI_AGENT", "VIRTUAL_ENV"))
}
ENV.update(
    CHANTIER_HOST="claude",
    CLAUDE_CODE_ENTRYPOINT="claude-desktop",
    CHANTIER_CONFIG_HOME=str(ROOT / "cfg"),
    CHANTIER_SKILL_DIR=WT + "/skills/chantier",
    CHANTIER_PLUGIN_ROOT=WT,
    PYTHONUTF8="1",
)
CLI = ["uv", "run", "--no-sync", "--project", WT, "chantier"]


def short(text):
    return text.replace(str(ROOT), "<scratch>").replace(ROOT.as_posix(), "<scratch>")


def sh(*args, cwd=REPO):
    p = subprocess.run(args, cwd=cwd, env=ENV, capture_output=True, text=True, check=True)
    return p.stdout.strip()


def run(*args, show=True, keep=3):
    p = subprocess.run(
        [*CLI, *map(str, args)], cwd=REPO, env=ENV, capture_output=True, text=True, encoding="utf-8"
    )
    out, err = p.stdout.strip().splitlines(), p.stderr.strip().splitlines()
    if show:
        print(short(f"$ chantier {' '.join(map(str, args))}\n  exit {p.returncode}"))
        for line in out[:keep] + err[:4]:
            print(short("  | " + line))
    return p.returncode, out, err


def record():
    return json.loads((FOLDER / "batch.json").read_text("utf-8"))


def events():
    return [json.loads(x) for x in (FOLDER / "events.jsonl").read_text("utf-8").splitlines()]


def cr(i):
    return record()["crs"][i]


def facts(i):
    c = cr(i)
    out = {k: c.get(k) for k in ("status", "phase", "phase_detail", "phase_at", "notes")}
    out["lease_n_renewed_expires"] = [
        (c.get("lease") or {}).get(k) for k in ("n", "renewed", "expires", "ended")
    ]
    return out


def new(since):
    return [{k: v for k, v in e.items() if k != "t"} for e in events()[since:]]


def step(i, *args, keep=3):
    seen = len(events())
    got = run(*args, keep=keep)
    print("  record:", json.dumps(facts(i)))
    for e in new(seen):
        print(short("  event: " + json.dumps(e)))
    return got


def unchanged(*args):
    before = (FOLDER / "batch.json").read_bytes(), (FOLDER / "events.jsonl").read_bytes()
    run(*args)
    after = (FOLDER / "batch.json").read_bytes(), (FOLDER / "events.jsonl").read_bytes()
    print("  batch.json and events.jsonl byte-identical:", before == after)


# --- prepare
REPO.mkdir(parents=True)
sh("git", "init", "-q", "-b", "main")
for k, v in (("user.name", "probe"), ("user.email", "probe@example.invalid"), ("core.longpaths", "true")):
    sh("git", "config", k, v)
(REPO / "chantier.yaml").write_text(
    "long_gate:\n  parallel: 1\n  commands:\n    ok: python -c pass\n"
    '    slow: python -c "import time; time.sleep(30)"\n',
    encoding="utf-8",
)
(REPO / ".gitignore").write_text(".agents/\n", encoding="utf-8")
sh("git", "add", "-A")
sh("git", "commit", "-q", "-m", "init")
sh("git", "init", "-q", "--bare", "-b", "main", str(REMOTE), cwd=ROOT)
sh("git", "remote", "add", "origin", str(REMOTE))
sh("git", "push", "-q", "origin", "main")
folders = []
for title in ("a", "b"):
    _, out, _ = run("file", title, show=False)
    folder = REPO / out[0].removeprefix("filed ").split(";")[0]
    (folder / "03-change-spec.md").write_text(f"# {title}\n\nDo it.\n", encoding="utf-8")
    folders.append(folder)
code, out, err = run("open", *folders, "--default-branch", "main", "--mode", "stack", show=False)
assert code == 0, err
ENV["CHANTIER_BATCH"] = record()["id"]
assert run("foreman", "set", "local_foreman_t", "--epoch", 1, show=False)[0] == 0
for i in (0, 1):
    code, _, err = run("take", cr(i)["id"], "--epoch", 1, show=False)
    assert code == 0, err
for i in (0, 1):
    c = cr(i)
    sh("git", "worktree", "add", "-q", "-b", c["branch"], c["worktree"], "main")
    (Path(c["worktree"]) / f"{i}.txt").write_text("x\n", encoding="utf-8")
    sh("git", "add", "-A", cwd=c["worktree"])
    sh("git", "commit", "-q", "-m", f"c{i}", cwd=c["worktree"])
one, two = cr(0)["id"], cr(1)["id"]
n, m = cr(0)["lease"]["n"], cr(1)["lease"]["n"]
sh_help = subprocess.run([*CLI, "phase", "--help"], cwd=REPO, env=ENV, capture_output=True, text=True)
print("CRs", one, two, "leases", n, m)
print(sh_help.stdout)

print("\n=== (b) phase --note")
step(0, "phase", one, "inspector", "--note", "round 1 done", "--lease", n)
print("\n=== (c) phase --hold (default 45) and with N")
step(0, "phase", one, "verifier", "--hold", "--lease", n)
step(0, "phase", one, "review", "docs", "--hold", "30", "--note", "approve at abc", "--lease", n)
print("--- option placed before the positionals")
step(0, "phase", "--note", "n2", "--hold", "20", one, "rebase", "--lease", n)
print("--- standalone lease hold, for comparison")
step(0, "lease", one, "hold", "--lease", n, "--minutes", 30)

print("\n=== (a) gate, push, ship record their phase")
step(0, "gate", one, "ok", "--lease", n, keep=4)
step(0, "push", one, "--lease", n)
step(0, "ship", one, PR, "--lease", n, keep=5)
step(0, "ship", one, PR, "--hold", "60", "--lease", n, keep=5)

print("\n=== same facts: fold vs standalone from one saved state (timestamps aside)")
kept = {p: p.read_bytes() for p in (FOLDER / "batch.json", FOLDER / "events.jsonl")}
sh_head = None


def strip(i):
    c = cr(i)
    c.pop("updated", None)
    c.pop("phase_at", None)
    lease = c.pop("lease")
    minutes = None
    from datetime import datetime

    f = "%Y-%m-%dT%H:%M:%SZ"
    minutes = round(
        (datetime.strptime(lease["expires"], f) - datetime.strptime(lease["renewed"], f)).total_seconds() / 60
    )
    c["lease"] = (lease["n"], lease.get("ended"), minutes)
    return c


def compare(name, folded, standalone, phase_only=False):
    results = []
    for calls in ([folded], standalone):
        for p, data in kept.items():
            p.write_bytes(data)
        seen = len(events())
        for call in calls:
            code, _, err = run(*call, "--lease", n, show=False)
            assert code == 0, (call, err)
        found = new(seen)
        if phase_only:
            c = cr(0)
            results.append(
                ({k: c.get(k) for k in ("phase", "phase_detail")}, [e for e in found if e["kind"] == "phase"])
            )
        else:
            results.append((strip(0), found))
    print(f"{name}: equal={results[0] == results[1]}  events={json.dumps(results[0][1])[:400]}")
    if results[0] != results[1]:
        print("   folded    ", results[0])
        print("   standalone", results[1])


compare("phase --note", ("phase", one, "inspector", "r1", "--note", "z"), [("note", one, "z"), ("phase", one, "inspector", "r1")])
compare("phase --hold", ("phase", one, "verifier", "--hold"), [("phase", one, "verifier"), ("lease", one, "hold")])
compare("ship --hold", ("ship", one, PR, "--hold", "60"), [("ship", one, PR), ("lease", one, "hold", "--minutes", "60")])
compare("gate", ("gate", one, "ok"), [("phase", one, "gate", "ok")], True)
compare("push", ("push", one), [("phase", one, "pr")], True)
compare("ship", ("ship", one, PR), [("phase", one, "ci")], True)

print("\n=== (d) refusals record nothing")
unchanged("phase", one, "verifier", "--note", "x", "--hold", "--lease", 99)
unchanged("ship", one, PR, "--hold", "--lease", 99)
unchanged("ship", one, PR, "--lease", 99)
unchanged("gate", one, "ok", "--lease", 99)
unchanged("push", one, "--lease", 99)
unchanged("phase", one, "verifier", "--hold")
unchanged("ship", one, PR, "--hold")
unchanged("phase", one, "verifier", "--hold", "0", "--lease", n)
unchanged("phase", one, "verifier", "--note", "x", "--hold", "91", "--lease", n)
unchanged("ship", one, PR, "--hold", "0", "--lease", n)
unchanged("ship", one, PR, "--hold", "91", "--lease", n)
unchanged("lease", one, "hold", "--minutes", "91", "--lease", n)
unchanged("phase", one, "verifier", "--note", "  ", "--lease", n)
unchanged("gate", one, "nosuch", "--lease", n)
(Path(cr(0)["worktree"]) / "loose.txt").write_text("x", encoding="utf-8")
print("--- dirty worktree: gate refused; phase must stay")
before = facts(0)["phase"]
run("gate", one, "ok", "--lease", n)
run("push", one, "--lease", n)
print("  phase before/after:", before, facts(0)["phase"])
(Path(cr(0)["worktree"]) / "loose.txt").unlink()

print("\n=== Q8: git refuses the push after the claim")
run("phase", one, "rebase", "--lease", n, show=False)
sh("git", "remote", "set-url", "origin", str(ROOT / "gone.git"))
step(0, "push", one, "--lease", n)
sh("git", "remote", "set-url", "origin", str(REMOTE))

print("\n=== Q5: a queued gate has its phase (CR one's slow gate holds the one slot)")
holder = subprocess.Popen([*CLI, "gate", one, "slow", "--lease", str(n)], cwd=REPO, env=ENV, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(8)
queued = subprocess.Popen([*CLI, "gate", two, "ok", "--lease", str(m)], cwd=REPO, env=ENV, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
time.sleep(8)
print("  while waiting: holder running", holder.poll() is None, "| queued running", queued.poll() is None)
print("  CR two:", facts(1)["phase"], facts(1)["phase_detail"])
run("lease", two, show=False)
print(" ", run("lease", two, show=False)[1])
out, _ = queued.communicate(timeout=180)
holder.wait(timeout=180)
print("  queued gate exit", queued.returncode, "holder exit", holder.returncode)
for line in out.splitlines()[:6]:
    print(short("  | " + line))

print("\n=== (e) no phase for the stack's push; gate --first/--stop; a handed-back ship")
code, out, err = run("take", "stack", "--epoch", 1, keep=8)
s = record()["stack_lease"]["n"]
before = [(c.get("phase"), c.get("phase_detail"), c.get("phase_at")) for c in record()["crs"]]


def same():
    now = [(c.get("phase"), c.get("phase_detail"), c.get("phase_at")) for c in record()["crs"]]
    print("  phases unchanged:", now == before, [x[:2] for x in now])


run("phase", two, "rebase", "--lease", m, show=False)
before = [(c.get("phase"), c.get("phase_detail"), c.get("phase_at")) for c in record()["crs"]]
step(1, "push", two, "--unit", "stack", "--lease", s)
same()
run("gate", one, "ok", "--first", "--epoch", 1)
same()
run("gate", one, "--stop", "--lease", n)
same()
run("handback", one, "blocked", "why")
before = [(c.get("phase"), c.get("phase_detail"), c.get("phase_at")) for c in record()["crs"]]
step(0, "ship", one, PR, keep=5)
same()
print("--- ship --hold with the ended lease")
unchanged("ship", one, PR, "--hold", "--lease", n)
unchanged("ship", one, PR, "--hold")

print("\n=== a late lease is logged lease-late (test TTL of 2 s)")
ENV["CHANTIER_LEASE_TEST_TTL"] = "2"
run("lease", two, "renew", "--lease", m, show=False)
data = record()
data["crs"][1]["lease"]["expires"] = "2000-01-01T00:00:00Z"
(FOLDER / "batch.json").write_text(json.dumps(data), encoding="utf-8")
step(1, "phase", two, "debugger", "--note", "late", "--lease", m)
del ENV["CHANTIER_LEASE_TEST_TTL"]

print("\n=== a unit with no lease: --hold refused, nothing recorded")
data = record()
data["crs"][1]["lease"] = None
(FOLDER / "batch.json").write_text(json.dumps(data), encoding="utf-8")
unchanged("phase", two, "verifier", "--note", "x", "--hold", "--lease", 1)

print("\n=== take lines and facts")
