"""Build a Claude-recorded twin of the live batch-33 record: each T3 steering thread replaced by
the Claude session uuid T3's store names (read here with sqlite3, read-only, independently of the
CR's reader), duplicates dropped. Prints no id."""
import json, shutil, sqlite3, subprocess, sys
from pathlib import Path

live = Path(sys.argv[1])  # <planning>/projects/chantier
out = Path(sys.argv[2])   # scratch project folder
store = Path.home() / ".t3" / "userdata" / "statev2.sqlite"
db = sqlite3.connect(f"{store.resolve().as_uri()}?mode=ro", uri=True)
def native(tid):
    rows = db.execute("select provider, payload_json from orchestration_v2_projection_provider_threads where thread_id=?", (tid,)).fetchall()
    return [(p, json.loads(j).get("nativeThreadRef", {}).get("nativeId")) for p, j in rows]
d = json.loads((live / "changes/4-batch/batch.json").read_text(encoding="utf-8"))
def claude(tid):
    return [u for p, u in native(tid) if p == "claudeAgent" and u]
fts = []
for t in d["foreman_transcripts"]:
    for u in claude(t):
        if u not in fts: fts.append(u)
print("foreman threads:", len(d["foreman_transcripts"]), "distinct Claude sessions:", len(fts))
chief = []
for t in d["chief_transcripts"]:
    for u in claude(t):
        if u not in chief: chief.append(u)
print("chief threads:", len(d["chief_transcripts"]), "Claude parts:", len(chief))
claims = []
seen = set()
for c in d["foreman_claims"]:
    for u in claude(c["transcript"]):
        if u not in seen:
            seen.add(u); claims.append({**c, "transcript": u})
d.update(host="claude", foreman_transcripts=fts, foreman_transcript=fts[-1], foreman=fts[-1],
         foreman_claims=claims, chief_transcripts=chief, chief_transcript=chief[-1])
if out.exists(): shutil.rmtree(out)
(out / "changes").mkdir(parents=True)
shutil.copytree(live / "changes/4-batch", out / "changes/4-batch", ignore=shutil.ignore_patterns("2-actives", "3-done", "1-pending"))
(out / "changes/4-batch/batch.json").write_text(json.dumps(d, indent=2), encoding="utf-8")
subprocess.run(["git", "init", "-q", str(out)], check=True)
print("twin written")
