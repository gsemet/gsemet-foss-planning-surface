"""Verifier host: builds many small host sites (own header, table, links, heading, colours) around the chunks."""
import json, shutil, sys
from pathlib import Path
HERE = Path(__file__).parent
CH = HERE / "run" / "chunks"
OUT = HERE / "run" / "hosts"
man = json.loads((CH / "manifest.json").read_text(encoding="utf-8"))

HOST_CSS = """
body{font-family:Georgia,serif;background:#fdf6e3;color:#073642;margin:0}
.site-header{background:#002b36;color:#eee8d5;padding:12px 20px;display:flex;gap:16px;align-items:center}
.site-header a{color:#b58900;font-weight:bold}
.hostbox{margin:10px 20px}
.hostbox table{border-collapse:collapse;width:60%}
.hostbox td,.hostbox th{border:2px solid #268bd2;padding:6px}
.hostbox h2{color:#d33682;font-size:30px}
.hostbox ul{padding-left:40px}
.hostbox li a{color:#cb4b16}
.content{margin:0 20px}
.site-footer{background:#002b36;color:#93a1a1;padding:10px 20px}
"""
GENERAL = """
*{margin:0;padding:0;box-sizing:content-box;font-family:Arial,sans-serif}
ul{margin:0;list-style:none}
a{color:#ff0000;text-decoration:underline overline}
h2{font-style:italic;font-size:44px;font-weight:300}
html body ul li a{color:#00ff00;font-size:30px}
body{line-height:3;letter-spacing:3px;text-transform:uppercase;text-indent:10px;word-spacing:9px;color:#123456}
p{margin:50px;line-height:3}
b,strong,em,code,small{font-style:italic;text-decoration:underline}
"""
TOKENS = ".okfreq-report{--okfreq-bg:#123456;--okfreq-paper:#654321;--okfreq-area-1:#00ff00;--okfreq-link:#ff00ff}\n"
CLASSRULES = """
.brow{padding:30px}
.okfreq-report .eyebrow{font-size:40px}
.okfreq-report .lead{font-size:33px}
.hint{border:5px solid red}
.okfreq-report .btn:hover{background:#0f0}
@media (max-width:760px){.okfreq-report .brow{padding:31px}.hint{font-size:35px}}
@media print{.okfreq-report .hint{font-size:36px}.okfreq-report .brow{padding:32px}}
"""
LIMIT = ".content h2{font-size:55px;color:#f00}\na:visited{color:#0f0;font-size:21px}\na:hover{color:#0f0;font-size:21px}\n"
CORR = ".content .okfreq-report h2{font-size:1.5rem;color:#abcdef}\n.okfreq-report a:visited{color:#fedcba;font-size:inherit}\n.okfreq-report a:hover{color:#fedcba;font-size:inherit}\n"
DISPLAY = ".brow{display:grid}\n.okfreq-report .brow{display:grid}\n.search{display:flex}\n.okfreq-report .search{display:flex}\n"
HIDE = ".okfreq-report .hint,.okfreq-report .mapread,.okfreq-report .legend{display:none}\n"
NOVIEWER_RULES = """
[hidden]{display:none}
:root:not(:has(#history:checked)) .retired{display:none}
svg.metro{display:block}.metro-list{display:none}
@media (max-width:760px){svg.metro{display:none}.metro-list{display:block}}
.hit{stroke:transparent;fill:none}
"""

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>@TITLE@ | Host</title>
@LINKS@
</head><body>
<header class="site-header"><a href="@ROOT@index.html">Host site</a><nav>@CRUMBS@</nav>
@HIST@@SEARCHBTN@</header>
<div class="hostbox"><h2>Host heading</h2><table><tr><th>A</th><th>B</th></tr><tr><td>1</td><td>2</td></tr></table>
<ul><li><a href="#x">host link one</a></li><li><a href="#y">two</a></li></ul><p id="hostp">host paragraph <a href="#z">link</a></p></div>
<main class="content">
@BODY@
</main>
<footer class="site-footer">Host footer</footer>
@SEARCH@
@SCRIPTS@
@EXTRA@
</body></html>
"""
HIST = '<input type="checkbox" id="history" aria-label="History"><label for="history">History</label>\n'
SBTN = '<button type="button" id="search-open">Search</button>\n'
SEARCH = '<div class="search okfreq-report" id="search" hidden@SLASH@ role="dialog"><div class="box"><div class="bar"><input id="q" type="search" placeholder="Search" aria-label="Search"><button type="button" id="search-close">Close</button></div><div id="results" class="results"></div></div></div>'
PARTIAL = {"nobox": "", "noresults": '<div class="search okfreq-report" id="search" hidden><div class="box"><input id="q"></div></div>'}
SLASH_PROBE = '<script>window.hostSlash=0;addEventListener("keydown",e=>{if(e.key==="/")window.hostSlash++})</script>'

def build(name, extra_css="", order="after", viewer=True, hist=True, search=True, slash_off=False, wrap=False, scripts=True, body_tweak=None, js_off_note=False, partial=None):
    root = OUT / name / "deep" / "dir"
    if root.parent.parent.exists():
        shutil.rmtree(root.parent.parent)
    root.mkdir(parents=True)
    for f in ("viewer.css", "viewer.js", "search-index.js"):
        shutil.copy(CH / f, root / f)
    (root / "host.css").write_text(HOST_CSS + extra_css, encoding="utf-8")
    for page in man["pages"]:
        r = "../" * page["body"].count("/")
        crumbs = " / ".join(
            c["text"] if c["target"] is None else f'<a href="{r}{c["target"] + "/" if c["target"] else ""}index.html">{c["text"]}</a>'
            for c in page["breadcrumb"])
        v = f'<link rel="stylesheet" href="{r}viewer.css">' if viewer else ""
        h = f'<link rel="stylesheet" href="{r}host.css">'
        links = (v + h) if order == "after" else (h + v)
        body = (CH / page["body"]).read_text(encoding="utf-8")
        if wrap:
            body = '<section class="hostwrap"><div class="inner"><aside>moved</aside>' + body + "</div></section>"
        if body_tweak: body = body_tweak(body)
        sc = ""
        if scripts:
            sc = f'<script src="{r}search-index.js"></script><script src="{r}viewer.js"></script>'
        html = (PAGE.replace("@TITLE@", page["title"]).replace("@LINKS@", links).replace("@ROOT@", r)
                .replace("@CRUMBS@", crumbs).replace("@HIST@", HIST if hist else "")
                .replace("@SEARCHBTN@", SBTN if search else "")
                .replace("@SEARCH@", (SEARCH.replace("@SLASH@", ' data-okfreq-slash="off"' if slash_off else "") if partial is None else PARTIAL[partial]) if search else "")
                .replace("@SCRIPTS@", sc).replace("@EXTRA@", SLASH_PROBE)
                .replace("@BODY@", body))
        t = root / page["body"]; t.parent.mkdir(parents=True, exist_ok=True); t.write_text(html, encoding="utf-8")

for order in ("after", "before"):
    build(f"base_{order}", order=order)
    build(f"noview_{order}", order=order, viewer=False)
    build(f"gen_{order}", GENERAL, order)
    build(f"tok_{order}", TOKENS, order)
    build(f"cls_{order}", CLASSRULES, order)
    build(f"limit_{order}", LIMIT, order)
    build(f"corr_{order}", LIMIT + CORR, order)
    build(f"disp_{order}", DISPLAY, order)
    build(f"hide_{order}", HIDE, order)
    build(f"wrap_{order}", "", order, wrap=True)
    build(f"gen_noview_{order}", GENERAL, order, viewer=False)
build("nocss", NOVIEWER_RULES, "after", viewer=False)
build("nocss_gen", NOVIEWER_RULES + GENERAL, "after", viewer=False)
build("noctl", "", hist=False, search=False)
build("somectl_hist", "", search=False)
build("somectl_btn", "", hist=False)
build("slashoff", "", slash_off=True)
build("some_nobox", "", partial="nobox")
build("some_noresults", "", partial="noresults")
build("noscript", "", scripts=False)
print("ok", sorted(p.name for p in OUT.iterdir()))
