"""Build the static site in this folder from ../chunks (not edited). Run: python build.py"""
import json
import re
import shutil
import sys
from html import escape
from pathlib import Path

SUPPORTED = 1
here = Path(__file__).resolve().parent
chunks = here.parent / "chunks"
out = here

manifest = json.loads((chunks / "manifest.json").read_text(encoding="utf-8"))
if manifest.get("manifest_format") != "okfreq-report-manifest" or manifest.get("format_version") != SUPPORTED:
    sys.exit(
        f"okfreq report manifest: format {manifest.get('format_version')} "
        f"is not supported by this site (supported: {SUPPORTED})."
    )

PAGE = """<!doctype html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>@TITLE@ | Requirements site</title>
<meta name="description" content="@DESCRIPTION@">
<link rel="icon" href="data:,">
<script src="@ROOT@theme-init.js"></script>
<link rel="stylesheet" href="@ROOT@viewer.css">
<link rel="stylesheet" href="@ROOT@site.css">
</head>
<body>
<header class="site-header">
  <a class="site-brand" href="@ROOT@index.html">@SITE@</a>
  <nav class="site-crumbs" aria-label="Breadcrumb">@CRUMBS@</nav>
  <div class="site-tools">
    <label><input type="checkbox" id="history" aria-label="Show retired requirements">History</label>
    <button type="button" id="search-open">Search</button>
    <details class="site-menu" id="site-menu">
      <summary>Pages <kbd>/</kbd></summary>
      <ul>
@MENU@
      </ul>
    </details>
    <button type="button" id="theme-toggle">Light theme</button>
  </div>
</header>
<main>
@BODY@
</main>
<footer class="site-footer">@SITE@ &middot; requirements generated @DATE@ by @TOOL@ &middot; <a href="@ROOT@index.html">Home</a></footer>
<div class="search okfreq-report" id="search" data-okfreq-slash="off" hidden role="dialog" aria-label="Search the requirements">
  <div class="box">
    <div class="bar">
      <input id="q" type="search" placeholder="Search" autocomplete="off" aria-label="Search">
      <button type="button" id="search-close" class="btn">Close</button>
    </div>
    <div id="results" class="results"></div>
  </div>
</div>
<script src="@ROOT@search-index.js"></script>
<script src="@ROOT@viewer.js"></script>
<script src="@ROOT@vendor/mermaid.min.js"></script>
<script src="@ROOT@site.js"></script>
</body>
</html>
"""

SITE = escape(manifest["title"])

# Own copies of the delivered assets, so relative paths work from this folder.
assets = manifest["assets"]
for name in (assets["stylesheet"], assets["script"], assets["search_index"]):
    (out / name).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(chunks / name, out / name)

# The blocks that list test files: no class tells them from the source lists, so mark them by heading.
TESTS = re.compile(r'<section>(<h[23]>(?:Tested|Accepted) by\b)')

written = set()
for page in manifest["pages"]:
    root = "../" * page["body"].count("/")
    crumbs = " / ".join(
        escape(c["text"]) if c["target"] is None
        else f'<a href="{root}{c["target"] + "/" if c["target"] else ""}index.html">{escape(c["text"])}</a>'
        for c in page["breadcrumb"]
    )
    menu = "\n".join(
        '        <li><a href="{root}{body}"{cur}>{label}</a></li>'.format(
            root=root, body=p["body"], cur=' aria-current="page"' if p is page else "",
            label=escape((p["id"] + ": " if p["id"] else "") + p["title"]))
        for p in manifest["pages"]
    )
    body = TESTS.sub(r'<section class="site-tests">\1', (chunks / page["body"]).read_text(encoding="utf-8"))
    html = (PAGE
        .replace("@TITLE@", escape(page["title"]))
        .replace("@DESCRIPTION@", escape(page["description"] or "", quote=True))
        .replace("@ROOT@", root)
        .replace("@SITE@", SITE)
        .replace("@CRUMBS@", crumbs)
        .replace("@MENU@", menu)
        .replace("@DATE@", escape(manifest["generated_at"][:10]))
        .replace("@TOOL@", escape(f'{manifest["generated_by"]["tool"]} {manifest["generated_by"]["version"]}'))
        .replace("@BODY@", body))
    target = out / page["body"]
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")
    written.add(page["body"])
print(f"{len(written)} pages written")
