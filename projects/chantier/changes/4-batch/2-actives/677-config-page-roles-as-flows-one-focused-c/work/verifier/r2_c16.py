"""Second pass, C16: the first record is told to no one; a newer model's line is told.

Two readers of the `events` topic are open before the starts: the web page's Home ("Recent
activity") and `chantier live`'s own Link, Model and plain renderer (the command wants a terminal).
Then a first record (Fable), then a newer model (patched catalogue, Opus 5.7). Run with the head's
environment plus Playwright; argument: the board's address."""

from __future__ import annotations

import io
import json
import subprocess
import sys
import threading
import time
from pathlib import Path

from chantier.commands import live
from chantier.clients.tui import screen
from chantier.clients.tui.link import Link
from chantier.clients.tui.model import Model
from lib import KEY, ORIGIN, Board

HERE = Path(__file__).resolve().parent
JOURNAL = HERE.parent / "scratch" / "s" / "projects" / "shop-api" / "changes" / "forge-journal.jsonl"


def cli(*args, what="cli"):
    done = subprocess.run(
        [sys.executable, "-I", str(HERE / "scratch.py"), what, *args],
        capture_output=True, text=True, encoding="utf-8",
    )
    keep = [x for x in (done.stdout + done.stderr).splitlines()
            if x.startswith(("model:", "newer model", "warning", "wrote", "coder:", "inspector:"))]
    print(f"$ {what} {' '.join(args)} -> exit {done.returncode}", *keep, sep="\n  ")


def journal():
    rows = [json.loads(x) for x in JOURNAL.read_text("utf-8").splitlines()]
    return [(e["seq"], e["host"], e["family"], e["old"], e["new"], e["wakes"]) for e in rows if e["type"] == "newest@1"]


b = Board()
b.page.goto(f"{ORIGIN}/?k={KEY}&p=shop-api&v=inbox&lang=en&transport=http")
b.page.wait_for_timeout(4000)

base = ORIGIN + "/"
link = Link(base, KEY, "auto", proxies=False)
model = Model(only=["shop-api"], label="", base=base)
lock, stop = threading.Lock(), threading.Event()
live._start([link], [model], lock, stop)
time.sleep(5)


def told(where):
    page = [x[:200] for x in b.page.locator("body").inner_text().splitlines() if "newer model" in x.lower() or "None" in x]
    card = [x for x in b.page.locator("body").inner_text().splitlines() if "Recent activity" in x]
    print("  card title     :", card)
    with lock:
        out = io.StringIO()
        screen.plain([model], 220, 60, out)
    term = [x.strip() for x in out.getvalue().splitlines() if "newer mo" in x.lower() or "None" in x]
    print(f"--- {where}\n  web Home lines : {page}\n  live lines     : {term}")


print("journal before:", journal())
cli("models", "set", "inspector", "newest-haiku", "--host", "t3code")
cli("brief", "inspector", "142", "--batch", "batch-03")
cli("models", "set", "coder", "newest-sonnet", "--host", "t3code")
cli("brief", "coder", "142", "--batch", "batch-03")
print("journal:", journal())
b.page.wait_for_timeout(8000)
told("after a first record (newest-haiku, newest-sonnet)")

cli("brief", "coder", "142", "--batch", "batch-03", what="patched")
print("journal:", journal())
b.page.wait_for_timeout(8000)
told("after a newer model (newest-sonnet 5.7)")
cli("brief", "coder", "142", "--batch", "batch-03", what="patched")
cli("brief", "coder", "142", "--batch", "batch-03")
print("journal after a second and an older start:", journal())

res = b.page.request.post(
    ORIGIN + "/api/v1/poll",
    headers={"X-Chantier-Board-Key": KEY, "Origin": ORIGIN},
    data={"subs": [{"key": "e", "topic": "events", "args": {"project": "shop-api", "after": 0}, "rev": None}]},
)
for event in res.json()["events"]:
    lines = event["data"]["lines"]
    print("events topic after 0: rev", event["rev"], "| lines", len(lines), "| newest@1:",
          [(x["seq"], x["wakes"], x.get("text", "")[:110]) for x in lines if x["type"] == "newest@1"])

b.open(host="t3code")
print("banner:", [x for x in b.page.locator("body").inner_text().splitlines() if "newer model" in x.lower()])
print("page errors:", b.errors)
stop.set()
b.close()
