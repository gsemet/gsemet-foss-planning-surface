# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Verifier screenshots: the project's scripts/docs_screenshots.py, with closed records holding
shares added to its own temporary copy of the demo (never docs/demo/).
argv: <head checkout> <out folder> [<base checkout>: serve that checkout's package (the before)]."""

import json
import os
import sys
from pathlib import Path

head, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
if len(sys.argv) > 3:
    os.environ["PYTHONPATH"] = str(
        Path(sys.argv[3]).resolve() / "skills/chantier/scripts/cli/src"
    )
sys.dont_write_bytecode = True
sys.path.insert(0, str(head / "scripts"))
import docs_screenshots as d  # noqa: E402

VIEWS = ["dashboard-spending", "dashboard-all-spending"]
# project -> number -> (orchestration pct or None for no shares, floor, cost)
RECORDS = {
    "shop-api": {1: (30, True, 42.0), 2: (None, False, 30.0), 4: (33, False, 55.0), 5: (28, False, 61.0)},
    "mobile-app": {1: (40, False, 15.95), 2: (25, False, 22.0)},
}
TALL = {"pc": {"width": 1400, "height": 1500}, "phone": {"width": 375, "height": 2000}}


def add_shares(surface: Path) -> None:
    template = json.loads(
        (surface / "projects/mobile-app/changes/5-archives/batches/batch-01.json").read_text(
            encoding="utf-8-sig"
        )
    )
    for project, numbers in RECORDS.items():
        folder = surface / "projects" / project / "changes/5-archives/batches"
        folder.mkdir(parents=True, exist_ok=True)
        for n, (pct, floor, cost) in numbers.items():
            path = folder / f"batch-{n:02d}.json"
            if path.exists():
                rec = json.loads(path.read_text(encoding="utf-8-sig"))
            else:
                rec = {
                    **template,
                    "batch": f"batch-{n:02d}",
                    "number": n,
                    "opened": f"2026-06-{n + 2:02d}T09:00:00Z",
                    "closed": f"2026-06-{n + 3:02d}T16:00:00Z",
                }
            rec["cost_usd"] = cost
            if pct is not None:
                rec["cost_receipt"] = {
                    "shares": {
                        "orchestration": {"pct": pct, "floor": floor, "cause": "c" if floor else None},
                        "chief": {"pct": 12, "floor": False, "cause": None},
                    }
                }
            path.write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")


original = d.make_surface


def make_surface(parent: Path) -> Path:
    surface = original(parent)
    add_shares(surface)
    git = ("git", "-c", "core.autocrlf=false", "-c", "user.name=demo", "-c", "user.email=demo@example.com")
    d.run(*git, "add", "-A", cwd=surface)
    d.run(*git, "commit", "-q", "-m", "shares", cwd=surface)
    d.run(*git, "push", "-q", "origin", "main", cwd=surface)
    return surface


def hook(page, name: str, size: str) -> None:
    page.set_viewport_size(TALL[size])
    page.wait_for_timeout(400)
    facts = page.evaluate(
        """() => ({
          over: document.documentElement.scrollWidth - window.innerWidth,
          tiles: [...document.querySelectorAll('.kpi')].map(k => {
            const r = k.getBoundingClientRect();
            return [k.querySelector('span')?.textContent, k.querySelector('b')?.textContent,
                    Math.round(r.left), Math.round(r.right), k.scrollWidth - k.clientWidth];
          })})"""
    )
    print(name, size, "width", page.viewport_size["width"], json.dumps(facts))


d.make_surface = make_surface
d.Cfg.hook = hook
sys.argv = ["docs_screenshots.py", "--out", str(out), "--views", ",".join(VIEWS)]
d.main()
