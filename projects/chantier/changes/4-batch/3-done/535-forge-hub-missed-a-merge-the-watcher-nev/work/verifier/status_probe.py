"""Verifier probe for CR-535 Part 3: the head's real `chantier status`, offline, on a scratch repo.
Run with the worktree's python: status_probe.py <scratch-root> <worktree>"""
import json, os, subprocess, sys, shutil, time
from pathlib import Path

scratch = Path(sys.argv[1]); wt = Path(sys.argv[2])
proj = scratch / "proj"
if scratch.exists():
    shutil.rmtree(scratch, ignore_errors=True)
proj.mkdir(parents=True)
home = scratch / "home"; home.mkdir()
env = {k: v for k, v in os.environ.items() if not k.startswith(("CHANTIER_", "CLAUDE_CODE", "T3CODE", "COPILOT", "AI_AGENT"))}
env.update(HOME=str(home), USERPROFILE=str(home), APPDATA=str(home), CHANTIER_CONFIG_HOME=str(home / "cfg"),
           CHANTIER_HOST="claude", CLAUDE_CODE_ENTRYPOINT="claude-desktop")

def sh(*a, cwd=proj, check=True):
    return subprocess.run(a, cwd=cwd, env=env, capture_output=True, text=True, check=check)

def chantier(*a, batch=None):
    e = dict(env)
    if batch:
        e["CHANTIER_BATCH"] = batch
    r = subprocess.run(["uv", "run", "--no-sync", "--project", str(wt), "chantier", *a], cwd=proj, env=e, capture_output=True, text=True)
    return r.returncode, r.stdout.splitlines(), r.stderr

sh("git", "init", "--quiet", "-b", "main", ".")
(proj / "README.md").write_text("demo\n"); (proj / "AGENTS.md").write_text("# p\n\nRun `just check`.\n")
sh("git", "add", ".")
sh("git", "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "--quiet", "-m", "init")
sh("git", "remote", "add", "origin", "git@gitlab.example.com:acme/demo.git")
code, out, err = chantier("file", "Alpha"); assert code == 0, err
folder = proj / out[0].removeprefix("filed ").split(";")[0]
(folder / "03-change-spec.md").write_text("# Alpha\n\nDo it.\n")
code, out, err = chantier("open", str(folder), "--default-branch", "main"); assert code == 0, err
bp = proj / ".agents" / "changes" / "4-batch" / "batch.json"
data = json.loads(bp.read_text()); batch = data["id"]; cr = data["crs"][0]["id"]
code, out, err = chantier("foreman", "set", "local_foreman_t", "--epoch", "1", batch=batch); assert code == 0, err
link = "https://github.com/o/r/pull/7"
def set_record(status="ready", pr=link):
    d = json.loads(bp.read_text()); d["crs"][0].update(pr=pr, status=status); bp.write_text(json.dumps(d))
set_record()

sys.path.insert(0, str(wt / "skills/chantier/scripts/cli/src"))
from chantier.hub import state, times as hub_times  # noqa: E402
from chantier.core import clock  # noqa: E402
from chantier import __version__  # noqa: E402
git_dir = proj / ".git"
sleeper = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(900)"])
time.sleep(1)
cycle = hub_times.cycle_s()
print(f"# cycle_s = {cycle}; stale bound = {3 * cycle}s; batch={batch} cr={cr}")
T = "2026-12-01T10:00:00Z"
def iso_ago(s):
    from datetime import datetime, timedelta, timezone
    return (datetime.now(timezone.utc) - timedelta(seconds=s)).strftime("%Y-%m-%dT%H:%M:%SZ")
print("# clock format sample:", clock.now())

def set_hub(live=True, idle=False, entry=None, merged=None):
    def mod(d):
        d.pop(state.HUB, None)
        if not live:
            return
        rec = {**state.hub_record(__version__), "pid": sleeper.pid, "started": clock.real_now() if hasattr(clock, "real_now") else clock.now()}
        if idle:
            rec["idle"] = True
        if entry is not None:
            e = {"error": None, "error_at": None, "waits_unseen": [], **entry}
            if merged is not None:
                e["merged"] = merged
            rec["projects"] = {proj.name: e}
        d[state.HUB] = rec
    state.modify(git_dir, mod)

def show(title):
    code, out, err = chantier("status", batch=batch)
    print(f"\n## {title}  (exit {code})")
    for x in out:
        if x.startswith(("forge hub:", "watch:")) or "no batch" in x:
            print(x)
    if err.strip():
        print("stderr:", err.strip())
    return out, err

def merged_item(**kw):
    return {"batch": batch, "cr": cr, "pr": link, "merged_at": T, "into_cr": None, "landed_with": None, **kw}

jp = proj / ".agents" / "changes" / "forge-journal.jsonl"
fresh = lambda s=0: {"read_at": iso_ago(s)}

print("\n===== (c) the stale clause")
set_hub(live=False); show("c1 no hub")
set_hub(idle=True, entry=fresh(5)); show("c2 idle hub, recent read_at in entry")
set_hub(entry={}); show("c3 hub, no read_at")
set_hub(entry=fresh(4 * cycle)); show("c4 read 4 cycles old (older than 3)")
set_hub(entry=fresh(2 * cycle)); show("c4b read 2 cycles old (inside 3)")
set_hub(entry=fresh(5)); show("c5 recent read")

print("\n===== (a) hub merged list holds a CR the journal lacks")
set_hub(entry=fresh(5), merged=[merged_item()]); show("a  merged list, journal empty")
set_hub(entry=fresh(5), merged=[merged_item(into_cr="CR-9")]); show("a2 merged into another CR, not landed")
set_hub(entry=fresh(5), merged=[merged_item(pr="https://github.com/o/r/pull/8")]); show("a3 merged item for a PR that is not the CR's recorded link (no line)")
set_hub(entry=fresh(5), merged=None); show("a4 entry with no merged field (an older hub): no line")

print("\n===== (b) line absent when the journal has merged@1")
line = {"v": 2, "seq": 1, "t": T, "audience": ["project"], "source": "hub", "type": "merged@1", "batch": batch, "cr": cr, "pr": link, "into": "main", "into_cr": None, "merged_at": T}
set_hub(entry=fresh(5), merged=[merged_item()])
backup = jp.read_text() if jp.exists() else None
with jp.open("a") as f: f.write(json.dumps(line) + "\n")
show("b1 journal has merged@1 for the CR")
if backup is None: jp.unlink()
else: jp.write_text(backup)
show("b0 (control) journal restored: the line is back")
set_record(status="merged"); show("b2 record holds the CR merged")
set_record()

print("\n===== (d) unreadable batch.json")
good = bp.read_text()
bp.write_text("{not json"); show("d1 batch.json not valid JSON")
bp.write_text(good)
sleeper.terminate()
sleeper.wait()
