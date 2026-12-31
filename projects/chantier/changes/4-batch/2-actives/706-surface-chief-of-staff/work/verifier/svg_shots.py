# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright"]
# ///
"""Render each changed SVG of docs/ at two commits, at 2x, on white.

usage: uv run --script svg_shots.py <checkout> <base sha> <head sha> <out folder> <scratch folder>
"""

import re
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

checkout, base, head, out, scratch = sys.argv[1:]
out, scratch = Path(out), Path(scratch)
out.mkdir(parents=True, exist_ok=True)
scratch.mkdir(parents=True, exist_ok=True)


def git(*args: str) -> bytes:
    return subprocess.run(["git", "-C", checkout, *args], capture_output=True, check=True).stdout


names = git("diff", "--name-only", base, head, "--", "docs/*.svg").decode().split()
with sync_playwright() as play:
    browser = play.chromium.launch()
    page = browser.new_page(device_scale_factor=2)
    for name in names:
        for side, sha in (("before", base), ("after", head)):
            data = git("show", f"{sha}:{name}")
            copy = scratch / f"{Path(name).stem}-{side}.svg"
            copy.write_bytes(data)
            top = re.search(rb"<svg\b[^>]*>", data, re.S).group(0).decode()
            box = re.search(r'viewBox="([^"]+)"', top)
            width, height = (float(v) for v in box.group(1).split()[2:])
            page.set_viewport_size({"width": int(width), "height": int(height)})
            page.goto(copy.resolve().as_uri())
            target = out / f"{Path(name).stem}-{side}.png"
            page.screenshot(path=str(target))
            text = data.decode("utf-8")
            old = len(re.findall(r"(?i)chief[ \-]of[ \-]staff|\bCoS\b", text))
            print(f"{name} {side}: {int(width)}x{int(height)}, old name in its source: {old}")
    browser.close()
