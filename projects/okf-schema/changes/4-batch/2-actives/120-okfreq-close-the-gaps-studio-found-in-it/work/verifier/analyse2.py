import json, re, sys, posixpath, difflib
from pathlib import Path
S = Path(sys.argv[1])
m = json.loads((S/"out-head-chunks/manifest.json").read_text(encoding="utf-8"))
def body(d, rel): return (S/d/rel).read_text(encoding="utf-8")
print("== page lists vs manifest (active requirements)")
for rid, r in m["requirements"].items():
    if not r["active"]: continue
    t = body("out-head-chunks", r["path"] + "/index.html")
    def lst(h):
        b = re.search(rf"<h2>{h} <small>.*?</h2>(.*?)(?:</section>|<h2>)", t, re.DOTALL)
        return [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<li>(.*?)</li>", b[1])] if b else None
    known = re.search(r'<details class="known"><summary>Known limits \((\d+)\)</summary><ul>(.*?)</ul>', t, re.DOTALL)
    kn = [re.sub(r"<[^>]+>","",x) for x in re.findall(r"<li>(.*?)</li>", known[2])] if known else []
    print(rid, "impl page", lst("Implemented in"), "man", r["implemented_in_files"], "| test page", lst("Tested by"), "man", r["tested_in_files"], "| known page", kn, "man", r["known_issues"], "n=", known[1] if known else 0)
print("== classes")
home = body("out-head-chunks", "index.html")
for name, rel in [(r["path"], r["path"]+"/index.html") for r in m["requirements"].values() if r["active"]] + [(sc["path"], sc["path"]+"/index.html") for sc in m["scopes"]]:
    t = body("out-head-chunks", rel)
    if 'paths-hint' in t: print("paths-hint in", name, re.search(r'<p class="hint paths-hint">', t) is not None, "h2 Paths before:", re.search(r"<h2>Paths <small>\d+</small></h2>\s*<p class=\"hint paths-hint\">", t) is not None)
    if 'scope-id' in t: print("scope-id in", name, re.findall(r'<code class="scope-id">[^<]*</code>', t))
print("== retired notes (head) / (base)")
for d in ("out-head-chunks", "out-base-chunks"):
    for p in sorted((S/d).rglob("index.html")):
        t = p.read_text(encoding="utf-8")
        for mm in re.findall(r'<span class="tag">(?:superseded|deprecated|archived)</span>.*?(?=</li>|</div>|</p>|</a>)', t):
            print(d, p.relative_to(S/d).as_posix(), "::", mm[:400])
