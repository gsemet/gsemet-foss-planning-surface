# /// script
# requires-python = ">=3.12"
# dependencies = ["playwright>=1.49"]
# ///
"""Serve one throwaway world with one build and capture its Batch page.

usage: shot.py <head worktree> <source root holding skills/chantier> <world dir> <out dir> <label>
"""

import json
import os
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

wt, src, world, out, label = (Path(a) for a in sys.argv[1:6])
label = str(label)
skill = src / "skills" / "chantier"
code = skill / "scripts" / "cli" / "src"
py = wt / ".venv" / "Scripts" / "python.exe"
env = {**os.environ, "PYTHONPATH": str(code), "CHANTIER_SKILL_DIR": str(skill),
       "CHANTIER_HOST": "claude", "CHANTIER_CONFIG_HOME": str(world / "config"),
       "FAKE_GH_STATE": str(next(world.rglob("*gh*state*"), world / "gh.json")),
       "CHANTIER_CLAUDE_PROJECTS": str(world / "claude-projects"), "PYTHONDONTWRITEBYTECODE": "1"}
for var in ("CHANTIER_ROOT", "CHANTIER_BATCH", "CHANTIER_PLUGIN_ROOT", "CHANTIER_SESSION_ID"):
    env.pop(var, None)
proj = world / "proj"
where = subprocess.run([py, "-c", "import chantier;print(chantier.__file__)"], env=env, cwd=proj,
                       capture_output=True, text=True).stdout.strip()
print(label, "code from:", Path(where).relative_to(src.resolve()).as_posix())
record_file = proj / ".git" / "chantier" / "server.json"
record_file.unlink(missing_ok=True)  # a scratch record: the entry below is this run's
server = subprocess.Popen([py, "-m", "chantier", "serve", "--port", "0", "--stop-idle"], cwd=proj,
                          env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
url = None
try:
    deadline = time.time() + 60
    while url is None:
        if time.time() > deadline or server.poll() is not None:
            raise SystemExit("no server")
        try:
            d = json.loads(record_file.read_text("utf-8"))
            url = f"http://127.0.0.1:{d['server']['port']}/?k={d['read_key']}"
            private, port, pid = d["key"], d["server"]["port"], d["server"]["pid"]
        except (OSError, KeyError, ValueError):
            time.sleep(0.5)
    print(label, "board pid", pid, "port", port, flush=True)
    time.sleep(1)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for size, vp in (("pc", {"width": 1400, "height": 860}), ("phone", {"width": 375, "height": 812})):
            page = browser.new_page(viewport=vp)
            base = url.split("#", 1)[0]
            frag = "#" + url.split("#", 1)[1] if "#" in url else ""
            sep = "&" if "?" in base else "?"
            page.goto(f"{base}{sep}p=proj&v=batch&t=kanban&lang=en{frag}", timeout=45000)
            page.wait_for_selector("[data-key]", state="attached", timeout=45000)
            time.sleep(3)
            gates = page.get_by_text("Long gate", exact=False).all_inner_texts()
            texts = page.evaluate(
                "() => [...document.querySelectorAll('*')].filter(e => /carried from|exempt:|passed /"
                ".test(e.textContent) && e.children.length === 0).map(e => [e.textContent,"
                " e.scrollWidth > e.clientWidth + 1])")
            print(label, "gate texts [text, cut]:", json.dumps(texts))
            if size == "phone":  # the PR list is below the fold: bring the first carried cell up
                cell = page.get_by_text("carried from", exact=False).first
                cell.evaluate("e => e.scrollIntoView({block: 'start', inline: 'center'})")
                time.sleep(1)
            page.screenshot(path=str(out / f"gate-{label}-{size}.png"), full_page=size == "pc")
        browser.close()
finally:
    if url:
        req = urllib.request.Request(f"http://127.0.0.1:{port}/api/v1/call/server.stop", data=b"{}",
                                     headers={"X-Chantier-Board-Key": private,
                                              "Content-Type": "application/json"}, method="POST")
        try:
            print(label, "server.stop:", urllib.request.urlopen(req, timeout=30).status)
        except Exception as e:
            print(label, "server.stop failed:", type(e).__name__, str(e)[:200])
    try:
        print(label, "server exit:", server.wait(timeout=45))
    except subprocess.TimeoutExpired:
        print(label, "server STILL RUNNING pid", server.pid, "port", port)
