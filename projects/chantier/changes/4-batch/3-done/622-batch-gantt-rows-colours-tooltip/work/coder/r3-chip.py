# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Line 1 of a Gantt row with long ids and state words, measured on a scratch demo board.

Run in the foreground: `uv run --script r3-chip.py`. It copies this checkout's demo under
`work/scratch/c`, starts a board on it, measures, stops that board and removes the copy (the
pictures stay in `work/scratch/shots`).
"""

import os
import shutil
import stat
import sys
from pathlib import Path

sys.dont_write_bytecode = True
WORK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WORK / "verifier"))
import common as c  # noqa: E402  (the Verifier's page helpers; it adds scripts/ to the path)
import docs_screenshots as ds  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

WORDS = {
    "en": ["ready to merge", "ready locally", "findings ready", "PR in draft", "working"],
    "fr": ["prête localement", "prête à merger", "constats prêts", "PR en draft", "en cours"],
}
IDS = [("CR-622", "#648"), ("CR-1234", "#1234")]

# One row given an id, a state word and a PR number; what each part of line 1 shows.
MEASURE = """([id, word, n]) => {
  const r = document.querySelector('.gt-row[data-id="CR-142"]');
  const head = r.querySelector('.gt-head'), chip = head.querySelector('.tag.cr'),
    sb = head.querySelector('.sb'), w = head.querySelector('.sbw'), pr = head.querySelector('.gt-pr');
  chip.textContent = id; w.textContent = word; sb.title = word; pr.textContent = n;
  const cut = (e) => { const g = document.createRange(); g.selectNodeContents(e);
    return Math.max(0, Math.round((g.getBoundingClientRect().width - e.getBoundingClientRect().width) * 10) / 10); };
  const box = (e) => e.getBoundingClientRect();
  const parts = [chip, sb, pr].map(box);
  return {
    idCut: cut(chip), prCut: cut(pr), wordCut: w.scrollWidth - w.clientWidth,
    headOver: head.scrollWidth - head.clientWidth,
    pastRow: Math.round(Math.max(...parts.map((p) => p.right)) - box(r).right),
    lines: Math.max(...parts.map((p) => p.height)), head: box(head).height,
    row: box(r).height,
    pageOver: document.documentElement.scrollWidth - window.innerWidth,
    column: Math.round(box(r.parentElement).width),
  };
}"""


def writable(func, path, _error):
    os.chmod(path, stat.S_IWRITE)
    func(path)


where = WORK / "scratch" / "c"
shots = WORK / "scratch" / "shots"
shots.mkdir(parents=True, exist_ok=True)
surface, home = where / "s", where / "h"
shutil.copytree(c.CHECKOUT / "docs" / "demo", surface)
git = ("git", "-c", "core.autocrlf=false", "-c", "user.name=demo", "-c", "user.email=demo@example.com")
(surface / "projects" / "shop-api" / ".repo").mkdir()
ds.run(*git, "init", "-q", "-b", "main", cwd=surface)
ds.run(*git, "add", "-A", cwd=surface)
ds.run(*git, "commit", "-q", "-m", "demo", cwd=surface)
for key in [k for k in os.environ if k.startswith("CHANTIER")]:
    del os.environ[key]
os.environ["CHANTIER_CONFIG_HOME"] = str(home / "cfg")
ds.Cfg.root = c.CHECKOUT
proc, url = ds.start_board(surface, home)
try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for size_name, size in (("phone", c.PHONE), ("pc", c.PC)):
            for lang, words in WORDS.items():
                ctx, page = c.open_page(browser, url, size=size, lang=lang)
                for cr, number in IDS:
                    for word in words:
                        print(size_name, lang, cr, word, page.evaluate(MEASURE, [cr, word, number]))
                        if cr == "CR-1234" and word in ("ready to merge", "prête localement"):
                            page.locator(".gt-labels").screenshot(path=str(shots / f"{size_name}-{lang}.png"))
                ctx.close()
        print("errors", c.errors)
        browser.close()
finally:
    ds.stop(proc)
    shutil.rmtree(where, onexc=writable)
