import json, shutil, sys
from pathlib import Path
src = Path(sys.argv[1]); dst = Path(sys.argv[2]); mock = Path(sys.argv[3])
if dst.exists(): shutil.rmtree(dst)
shutil.copytree(src, dst)
text = mock.read_text(encoding="utf-8")
import re
C = re.search(r"const C=\[(.*?)\n\];", text, re.S).group(1)
crs = re.findall(r"\[(\d+),'(\w+)','([^']+)','([^']+)'\]", C)
E = re.findall(r"\[(\d+),(\d+)\]", re.search(r"const E=\[(.*?)\];", text).group(1))
after = {}
for a, b in E: after.setdefault(b, []).append("CR-" + a)
bdir = dst / "projects/shop-api/changes/4-batch"
for sub in ("1-pending", "2-actives", "3-done"):
    shutil.rmtree(bdir / sub); (bdir / sub).mkdir()
rec = json.loads((bdir / "batch.json").read_text(encoding="utf-8"))
rec["id"] = "batch-36"; rec["crs"] = []
tpl = {"kind": "change", "specification": "03-change-spec.md", "round": 1, "agent": None, "pr": None,
       "head": None, "notes": [], "updated": "2026-06-18T10:00:00Z", "blocked_reason": None, "cost_usd": 1.0}
for i, (n, st, slug, title) in enumerate(crs, 1):
    sub = {"merged": "3-done", "working": "2-actives", "queued": "1-pending"}[st]
    path = f"4-batch/{sub}/{n}-{slug}"
    (dst / "projects/shop-api/changes" / path).mkdir(parents=True)
    (dst / "projects/shop-api/changes" / path / "03-change-spec.md").write_text(f"# {title}\n", encoding="utf-8")
    c = dict(tpl, id=f"CR-{n}", title=title, status=st, order=i, path=path,
             branch=f"chantier/batch-36/cr-{n}-{slug}", worktree=f"/work/shop-api.worktrees/batch-36-CR-{n}",
             after=after.get(n, []))
    if st == "merged": c["merged_at"] = "2026-06-18T09:00:00Z"
    if st == "working": c["agent"] = "a1b2"
    rec["crs"].append(c)
(bdir / "batch.json").write_text(json.dumps(rec, indent=2), encoding="utf-8")
ev = [{"t": "2026-06-18T07:42:10Z", "actor": "chief-of-staff", "kind": "open", "cr": None, "crs": [c["id"] for c in rec["crs"]]}]
(bdir / "events.jsonl").write_text("\n".join(json.dumps(e) for e in ev) + "\n", encoding="utf-8")
print(len(crs), len(E))
