# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Probe (CR-624, from CR-620's): does a scratch board exit after server.stop, once pages were opened and
closed? argv[1]: the checkout served (the head's worktree, or the detached base)."""

import json
import os
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

import probe_lib as lib

tree = Path(sys.argv[1]).resolve()
lib.TREE = tree
lib.UV = ["uv", "run", "--no-sync", "--project", str(tree), "chantier"]

left = 0
for turn in range(5):
    lib.surface()
    board = lib.Board()
    board.start()
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for project, lang in (("shop-api", "fr"), ("shop-api", "en"), ("*", "en"), ("shop-api", "fr")):
            page = browser.new_context().new_page()
            sep = "&" if "?" in board.url else "?"
            page.goto(f"{board.url.split('#')[0]}{sep}p={project}&v=inbox&lang={lang}")
            page.wait_for_timeout(2500)
            page.context.close()
        browser.close()
    pid = json.loads((lib.LIVE / ".git" / "chantier" / "server.json").read_text(encoding="utf-8"))["server"]["pid"]
    board.call("server.stop", {})
    try:
        code = board.proc.wait(timeout=30)
        print(f"turn {turn}: exited {code}", flush=True)
    except subprocess.TimeoutExpired:
        left += 1
        print(f"turn {turn}: still running 30 s after server.stop; ending my own tree", flush=True)
        out = lib.CR / "work" / f"stack-{tree.name}-turn{turn}.txt"
        if not out.exists():
            done = subprocess.run(
                ["uv", "run", "--no-sync", "--project", str(tree), "python", "-m", "asyncio", "pstree", str(pid)],
                capture_output=True, text=True, encoding="utf-8", errors="replace",
            )
            text = done.stdout + done.stderr
            home = os.path.expanduser("~")
            out.write_text(text.replace(home, "~").replace(home.replace(chr(92), "/"), "~"), encoding="utf-8")
        subprocess.run(["taskkill", "/PID", str(board.proc.pid), "/T", "/F"], capture_output=True)
        board.proc.wait(timeout=30)
print(f"{left} of 5 still running", flush=True)
