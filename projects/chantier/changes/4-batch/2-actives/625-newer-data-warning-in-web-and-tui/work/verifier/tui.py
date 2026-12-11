# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49", "rich>=13"]
# ///
"""`chantier live --once` of a checkout against the scratch board: prints its first lines as
text and, with a third argument, writes an image of the terminal. The served folder's real path is
replaced by a made-up one before anything is printed or drawn.
    tui.py <checkout> <surface> [image.png]"""

import io
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import common  # noqa: E402
from rich.console import Console  # noqa: E402
from rich.text import Text  # noqa: E402

checkout, surface = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
common.ready(surface)
env = common.env(surface, surface.parent / "home")
env.update(COLUMNS="120", FORCE_COLOR="1", TERM="xterm-256color")
done = subprocess.run(
    ["uv", "run", "--no-sync", "--project", str(checkout), "chantier", "live", "--once",
     "--url", f"{common.base(surface)}/?k={common.record(surface)['key']}"],
    cwd=surface, env=env, capture_output=True, text=True, encoding="utf-8", timeout=120, check=False,
)
# the served path, whole or cut with an ellipsis
shown = re.sub(r"[A-Za-z]:[\\/]Users[\\/][^\s│]*", "/home/demo/planning-surface", done.stdout)
plain = Text.from_ansi(shown).plain
print("exit", done.returncode, done.stderr.strip()[-400:])
print("\n".join(plain.split("\n")[:9]))
user = Path.home().name.lower()
print("lines with the newer words:", [i + 1 for i, x in enumerate(plain.split("\n")) if "newer data:" in x],
      "| username or home in the text:", user in plain.lower())
if len(sys.argv) > 3:
    from playwright.sync_api import sync_playwright

    console = Console(record=True, width=120, file=io.StringIO(), force_terminal=True)
    console.print(Text.from_ansi(shown.rstrip("\n")), soft_wrap=True)
    page_html = console.export_html(inline_styles=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1300, "height": 600}, device_scale_factor=1)
        page.set_content(page_html)
        page.add_style_tag(content="body{margin:12px} pre{margin:0;line-height:1.2}")
        page.locator("pre").first.screenshot(path=sys.argv[3])
        browser.close()
    print("wrote", Path(sys.argv[3]).name)
