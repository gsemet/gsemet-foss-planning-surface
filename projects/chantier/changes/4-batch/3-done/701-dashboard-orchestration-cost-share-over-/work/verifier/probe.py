"""Verifier probe (read only): C5/C7 render of the owner's real records, C6 base against head.
argv: <head checkout> <base checkout> <planning project folder>. Run with the head's venv."""

import html
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from chantier.board import state
from chantier.board.dashboard_page import answer
from chantier.core.repo import Repo

head, base, project = (Path(a) for a in sys.argv[1:4])
CLI = Path("skills/chantier/scripts/cli")
mjs = head / CLI / "tests/web_dashboard_share_render.mjs"
READING = re.compile(r'aria-label="([^"]*)" data-key="chart-([\w-]+?)-\d+"')


def render(root, fixtures):
    done = subprocess.run(
        [shutil.which("node"), str(mjs), str(root / CLI / "src/chantier/clients/web")],
        input=json.dumps(fixtures),
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return {k: html.unescape(v) for k, v in json.loads(done.stdout).items()}


def tiles(page):
    return page.split('<section class="dtop">')[0].split('<div class="kpi ')[1:]


repo = Repo.find(project=str(project), readonly=True)
history = state._history(repo.store, repo.changes)
print("records read:", len(history), "closed:", sum(r.get("state") == "closed" for r in history))
got = answer(history, "all")
o = got["spending"]["orchestration"]
print("C7 covered", o["covered"], "headline", o["pct"], "floor", o["floor"])
for p, v, f in zip(got["points"], o["values"], o["floors"]):
    if v is not None or p["n"] >= 33:
        print("  ", p["batch"], v, f)
print("C7 points with a value:", [p["batch"] for p, v in zip(got["points"], o["values"]) if v is not None])
for r in history:
    share = (r.get("cost_receipt") or {}).get("shares", {}).get("orchestration")
    if share:
        print("   recorded", r["batch"], share["pct"], "floor", share["floor"], "cost", r.get("cost_usd"))

fixtures = {
    f"{rng}-{lang}": {"lang": lang, "answer": answer(history, rng)}
    for rng in ("10", "20", "all")
    for lang in ("en", "fr")
}
before, after = render(base, fixtures), render(head, fixtures)
for name in fixtures:
    third = tiles(after[name])[2]
    top = re.search(r"</span><b>([^<]*)</b>", third)[1]
    text = [t for t, c in READING.findall(third) if c == "orchestration"]
    sub = re.search(r"(Foreman \+ [^<]*)<", third)
    print(f"render {name}: headline={top!r} sub={sub[1] if sub else None!r}")
    print("   last readings:", text[-4:])
    b, a = tiles(before[name]), tiles(after[name])
    print(f"C6 {name}: per-cr same={b[0] == a[0]} spend same={b[1] == a[1]} tiles base={len(b)} head={len(a)}")
