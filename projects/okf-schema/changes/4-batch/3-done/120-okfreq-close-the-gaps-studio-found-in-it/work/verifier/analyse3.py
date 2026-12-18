import json, re, sys, posixpath
from pathlib import Path
S = Path(sys.argv[1])
STAMP = re.compile(r"\d{4}-\d\d-\d\dT[\d:.]+\+00:00")
def files(d): return {p.relative_to(S/d).as_posix(): p.read_bytes() for p in (S/d).rglob("*") if p.is_file()}
def norm(b): return STAMP.sub("<time>", b.decode("utf-8"))
dflt, fold = files("out-head-chunks"), files("out-head-folder")
print("same file set:", set(dflt) == set(fold), len(dflt))
mf = json.loads(fold["manifest.json"]); md = json.loads(dflt["manifest.json"])
print("manifest links:", md["links"], "->", mf["links"], "| pages[].body unchanged:", [p["body"] for p in md["pages"]] == [p["body"] for p in mf["pages"]], "| body sample", mf["pages"][1]["body"])
# every link of every body
bad = 0; total = 0; unresolved = 0
for name, data in fold.items():
    if not name.endswith(".html"): continue
    t = data.decode("utf-8")
    for target in re.findall(r'href="([^"]+)"', t):
        if target.startswith(("http://", "https://", "#")): continue
        total += 1
        if target.split("#")[0].endswith("index.html"): bad += 1
        joined = posixpath.normpath(posixpath.join(posixpath.dirname(name), target.split("#")[0]))
        if joined + "/index.html" not in fold and joined != "." : unresolved += 1; print("UNRESOLVED", name, target)
        if joined == "." and "index.html" not in fold: unresolved += 1
print("body links:", total, "ending index.html:", bad, "unresolved:", unresolved)
si = fold["search-index.js"].decode("utf-8")
hs = re.findall(r'"h":"([^"]*)"', si)
print("search-index hrefs:", len(hs), "ending index.html:", sum(h.endswith("index.html") for h in hs), "sample:", hs[:4])
sd = dflt["search-index.js"].decode("utf-8")
print("default search-index sample:", re.findall(r'"h":"([^"]*)"', sd)[:3], "any 'index.html' left in folder search-index:", "index.html" in si)
# default chunks with folder links mapped == folder chunks?
def fold_map(t):
    t = re.sub(r'(href="[^"#]*?)/index\.html', r'\1/', t)
    t = re.sub(r'href="index\.html', 'href="./', t)
    return t
same = all(norm(fold[n]) == fold_map(norm(dflt[n])) for n in dflt if n.endswith(".html"))
print("folder bodies == default bodies with index.html stripped from links:", same)
for n in dflt:
    if n.endswith(".html") and norm(fold[n]) != fold_map(norm(dflt[n])):
        a, b = norm(fold[n]), fold_map(norm(dflt[n])); i = next(k for k in range(min(len(a), len(b))) if a[k] != b[k]); print("DIFF", n, a[i-60:i+60], "|||", b[i-60:i+60]); break
print("non-html files equal besides search-index/manifest:", all(dflt[n] == fold[n] for n in dflt if not n.endswith((".html",)) and n not in ("search-index.js", "manifest.json")))
# both: site + chunks with folder-links
both_site, plain_site = files("out-head-both-site"), files("out-head-site")
print("site written with chunks+folder-links == site without:", set(both_site) == set(plain_site) and all(norm(both_site[n]) == norm(plain_site[n]) for n in plain_site if n.endswith((".html", ".js", ".css"))))
site_links = [t for n, d in both_site.items() if n.endswith(".html") for t in re.findall(r'href="([^"]+)"', d.decode("utf-8")) if not t.startswith(("http", "#"))]
print("site links:", len(site_links), "ending index.html:", sum(t.endswith("index.html") for t in site_links), "not ending:", [t for t in site_links if not t.endswith("index.html")][:5])
sp_a, sp_b = (S/"out-head-both-single.html").read_bytes(), (S/"out-head-single.html").read_bytes()
print("single page equal (time normalised):", norm(sp_a) == norm(sp_b))
bc = files("out-head-both-chunks")
print("both-run chunks bodies are folder links:", json.loads(bc["manifest.json"])["links"], sum(1 for n,d in bc.items() if n.endswith(".html") and re.search(r'href="[^"]*index\.html"', d.decode())), "bodies with index.html links")
print("both-run chunks == folder-run chunks:", all(norm(bc[n]) == norm(fold[n]) for n in fold if n != "manifest.json"))
