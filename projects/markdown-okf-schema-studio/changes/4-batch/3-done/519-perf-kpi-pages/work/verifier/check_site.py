"""Checks on the extracted artifacts (untrusted data): python -I check_site.py <artifacts-run folder>."""
import hashlib
import os
import posixpath
import re
import statistics
import sys
import json

root = "\\\\?\\" + os.path.abspath(sys.argv[1])


def files(folder):
    found = {}
    base = os.path.join(root, *folder.split("/"))
    for current, _, names in os.walk(base):
        for name in names:
            path = os.path.join(current, name)
            with open(path, "rb") as reader:
                found[os.path.relpath(path, base).replace("\\", "/")] = hashlib.sha256(reader.read()).hexdigest()
    return found


produced, merged, published = files("perf/perf"), files("reports/perf"), files("site/reports/perf")
print(f"perf/ files: e2e-perf {len(produced)}, studio-reports {len(merged)}, studio-site {len(published)}; "
      f"same names and bytes: {produced == merged == published}")
print("studio-reports has a probe/ folder:", os.path.isdir(os.path.join(root, "reports", "probe")))
ps = "reports/e2e/hang-dumps/post-step/ps.txt"
print("studio-reports holds e2e/hang-dumps/post-step/ps.txt:", os.path.exists(os.path.join(root, *ps.split("/"))))

site = os.path.join(root, "site")
pages = []
for current, _, names in os.walk(site):
    relative = os.path.relpath(current, site).replace("\\", "/")
    if relative == "reports" or relative.startswith("reports/"):
        continue
    pages += [posixpath.normpath(posixpath.join(relative, n)) for n in names if n.endswith(".html")]
with_header, bad = 0, []
expected = ["Home", "Contributing", "How we ship", "How we test", "Gallery", "Videos", "Performance", "Requirements"]
without_header = []
for page in pages:
    with open(os.path.join(site, *page.split("/")), encoding="utf-8") as reader:
        html = reader.read()
    nav = re.search(r'<nav class="site" aria-label="Site">(.*?)</nav>', html, re.S)
    if not nav:
        without_header.append(page)
        continue
    with_header += 1
    links = re.findall(r'<a href="([^"]*)"[^>]*>([^<]*)</a>', nav.group(1))
    if [text for _, text in links] != expected:
        bad.append((page, "order", [text for _, text in links]))
        continue
    href = dict((text, target) for target, text in links)["Performance"]
    resolved = posixpath.normpath(posixpath.join(posixpath.dirname(page), href))
    if resolved != "performance.html":
        bad.append((page, "href", href))
print(f"pages (outside reports/): {len(pages)}; with the site header: {with_header}; "
      f"with a wrong header: {len(bad)} {bad[:5]}")
print("pages without the site header:", without_header[:10], len(without_header))

with open(os.path.join(site, "performance.html"), encoding="utf-8") as reader:
    body = reader.read()
for href in re.findall(r'<td><a href="([^"]+)"', body):
    target = os.path.join(site, *href.strip("/").split("/"), "index.html")
    with open(target, encoding="utf-8") as reader:
        text = reader.read()
    title = re.search(r"<title>(.*?)</title>", text)
    print("requirement link", href, "->", os.path.exists(target), title.group(1) if title else None)

with open(os.path.join(root, "reports", "perf", "kpi.json"), encoding="utf-8") as reader:
    report = json.load(reader)
for kpi in report["kpis"]:
    median = statistics.median(kpi["samples"])
    print(kpi["id"], "samples", len(kpi["samples"]), "median", round(median, 2), "file", kpi["medianMs"],
          "ratio", round(median / kpi["maximumMs"], 2), "file", kpi["ratio"], "met", kpi["met"])
