"""Run `cost` on the scratch t3code batch against prepared stores (made-up ids): missing, changed
(no column provider), not a database, locked (another connection holds BEGIN EXCLUSIVE)."""
import os, sqlite3, subprocess, sys
from pathlib import Path
sys.path.insert(0, sys.argv[3])  # the worktree's tests folder, for write_store
from t3_world import write_store  # noqa: E402
scratch, worktree = Path(sys.argv[1]), sys.argv[2]
proj = scratch / "t3c"
def run(case, folder):
    env = {**os.environ, "CHANTIER_T3CODE_DATA": str(folder)}
    p = subprocess.run(["uv", "run", "--no-sync", "--project", worktree, "chantier", "cost", "--batch", "batch-33"],
                       cwd=proj, env=env, capture_output=True, text=True, encoding="utf-8")
    print(f"{case}: chantier cost -> exit={p.returncode}")
    print((p.stdout + p.stderr).strip())
run("missing", scratch / "no-store")
changed = scratch / "store-changed"; write_store(changed, [("t-made-up", "claudeAgent", "u-made-up")], [], drop="provider")
run("changed", changed)
junk = scratch / "store-junk"; junk.mkdir(exist_ok=True); (junk / "statev2.sqlite").write_bytes(b"not a database at all" * 50)
run("not a database", junk)
locked = scratch / "store-locked"; write_store(locked, [("t-made-up", "claudeAgent", "u-made-up")], [])
db = sqlite3.connect(locked / "statev2.sqlite", isolation_level=None); db.execute("BEGIN EXCLUSIVE")
try:
    run("locked", locked)
finally:
    db.execute("ROLLBACK"); db.close()
