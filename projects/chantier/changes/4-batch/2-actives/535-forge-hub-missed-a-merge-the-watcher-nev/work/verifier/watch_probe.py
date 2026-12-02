"""Verifier probe for CR-535 Part 2: a real `serve` (throwaway, scratch repo, --port 0) with a stub `gh`
on its PATH (offline: no forge call), and a real `watch --stream` against it.
Run with the worktree's python: watch_probe.py <scratch-root> <worktree>"""
import json, os, subprocess, sys, shutil, time, urllib.request
from pathlib import Path

scratch = Path(sys.argv[1]); wt = Path(sys.argv[2])
proj = scratch / "proj"; stub = scratch / "stub"; home = scratch / "home"
if scratch.exists():
    shutil.rmtree(scratch, ignore_errors=True)
for p in (proj, stub, home):
    p.mkdir(parents=True)
(stub / "gh.cmd").write_text(
    '@echo off\r\nset /p MODE=<"%~dp0mode.txt"\r\n'
    'echo %date% %time% %MODE% >> "%~dp0calls.log"\r\n'
    'if "%MODE%"=="fail" (echo gh: stub forge is down 1>&2 & exit /b 1)\r\n'
    'type "%~dp0merged.json"\r\n')
(stub / "merged.json").write_text(json.dumps({"data": {"repository": {"p7": {
    "state": "MERGED", "baseRefName": "main", "headRefOid": "a" * 40, "mergeable": "UNKNOWN", "mergedAt": "2026-12-01T10:00:00Z"}}}}))
def mode(m): (stub / "mode.txt").write_text(m + "\n")
mode("fail")
base = {k: v for k, v in os.environ.items() if not k.startswith(("CHANTIER_", "CLAUDE_CODE", "T3CODE", "COPILOT", "AI_AGENT"))}
env = dict(base, HOME=str(home), USERPROFILE=str(home), APPDATA=str(home), CHANTIER_CONFIG_HOME=str(home / "cfg"),
           CHANTIER_HOST="claude", CLAUDE_CODE_ENTRYPOINT="claude-desktop", CLAUDE_CODE_SESSION_ID="uuid-chief",
           PATH=str(stub) + os.pathsep + base["PATH"])

def sh(*a, cwd=proj):
    return subprocess.run(a, cwd=cwd, env=env, capture_output=True, text=True, check=True)
UV = ["uv", "run", "--no-sync", "--project", str(wt), "chantier"]
def chantier(*a, batch=None, extra=None):
    e = dict(env, **(extra or {}))
    if batch: e["CHANTIER_BATCH"] = batch
    r = subprocess.run([*UV, *a], cwd=proj, env=e, capture_output=True, text=True)
    return r.returncode, r.stdout.splitlines(), r.stderr

sh("git", "init", "--quiet", "-b", "main", ".")
(proj / "README.md").write_text("demo\n"); (proj / "AGENTS.md").write_text("# p\n\nRun `just check`.\n")
sh("git", "add", "."); sh("git", "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "--quiet", "-m", "init")
sh("git", "remote", "add", "origin", "git@gitlab.example.com:acme/demo.git")
code, out, err = chantier("file", "Alpha"); assert code == 0, err
folder = proj / out[0].removeprefix("filed ").split(";")[0]
(folder / "03-change-spec.md").write_text("# Alpha\n\nDo it.\n")
code, out, err = chantier("open", str(folder), "--default-branch", "main"); assert code == 0, err
bp = proj / ".agents" / "changes" / "4-batch" / "batch.json"
data = json.loads(bp.read_text()); batch = data["id"]; cr = data["crs"][0]["id"]
code, out, err = chantier("seat", "take", "uuid-chief", "--env", "Remote", "--title", "probe"); print("seat take:", code, out, err.strip())
code, out, err = chantier("foreman", "set", "local_foreman_t", "--epoch", "1", batch=batch); assert code == 0, err
link = "https://github.com/o/r/pull/7"
d = json.loads(bp.read_text()); d["crs"][0].update(pr=link, status="ready"); bp.write_text(json.dumps(d))
sh("git", "remote", "remove", "origin")  # nothing may reach a remote
print("batch", batch, cr, "record: CR ready, PR recorded, not held merged")

srv = subprocess.Popen([*UV, "serve", "--port", "0", "--stop-idle"], cwd=proj, env=env, stdout=open(scratch / "serve.out", "w"), stderr=subprocess.STDOUT)
sj = proj / ".git" / "chantier" / "server.json"
for _ in range(60):
    time.sleep(1)
    try:
        s = json.loads(sj.read_text()); ent = s.get("server")
        if ent and ent.get("port"): break
    except Exception: pass
else:
    raise SystemExit("board did not start: " + (scratch / "serve.out").read_text())
host, port = ent["host"], ent["port"]; key = s["key"]
print(f"board up: pid {ent['pid']} at {host}:{port} (key not printed)")

def stop():
    req = urllib.request.Request(f"http://{host}:{port}/api/v1/call/server.stop", data=b"{}", method="POST",
                                 headers={"X-Chantier-Board-Key": key, "Content-Type": "application/json"})
    try:
        print("server.stop:", urllib.request.urlopen(req, timeout=30).read().decode()[:200])
    except Exception as e:
        print("server.stop failed:", e)

wlog = scratch / "watch.out"
t0 = time.time()
w = subprocess.Popen([*UV, "watch", "--stream", "--after", "0"], cwd=proj,
                     env=dict(env, CHANTIER_HUB_TEST_TIMES="1:1:7200", CHANTIER_BATCH=batch), stdout=open(wlog, "w"), stderr=subprocess.STDOUT)
try:
    time.sleep(12)
    print("\n--- watcher output after 12 s with the forge failing (stub mode fail)")
    print(wlog.read_text())
    mode("merged"); t1 = time.time()
    time.sleep(12)
    print("\n--- watcher output after flipping the forge to 'PR merged' (12 s)")
    print(wlog.read_text())
    print("\n--- journal (types)")
    jp = proj / ".agents" / "changes" / "forge-journal.jsonl"
    for l in jp.read_text().splitlines():
        e = json.loads(l); print(e["seq"], e["type"], e.get("source"), e.get("cr"), e.get("pr"))
    print("\n--- stub gh calls:"); print((stub / "calls.log").read_text())
    ent2 = json.loads(sj.read_text()).get("hub", {})
    print("hub entry projects:", json.dumps(ent2.get("projects"), indent=1)[:1500])
finally:
    if w.poll() is None:
        w.terminate()   # own child handle, not by name
    try: w.wait(15)
    except Exception: pass
    stop()
    time.sleep(5)
    s = json.loads(sj.read_text()) if sj.exists() else {}
    print("server entry after stop:", s.get("server"))
    try:
        urllib.request.urlopen(f"http://{host}:{port}/", timeout=3); print("address still answers")
    except Exception as e:
        print("address no longer answers:", type(e).__name__)
    print("serve exit:", srv.poll())
