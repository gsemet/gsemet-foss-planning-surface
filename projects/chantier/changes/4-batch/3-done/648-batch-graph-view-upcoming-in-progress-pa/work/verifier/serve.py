# Verifier's harness: the demo board of the head, up until a stop file appears.
# usage: uv run --script <repo>/scripts/docs_screenshots.py is not used; run this with the repo's
# python deps:  uv run --script serve.py <checkout> <state-file> <stop-file>
# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import json, shutil, sys, tempfile, time
from pathlib import Path

checkout, state, stop = Path(sys.argv[1]).resolve(), Path(sys.argv[2]), Path(sys.argv[3])
sys.path.insert(0, str(checkout / "scripts"))
import docs_screenshots as ds

ds.Cfg.root = checkout
ds.Cfg.demo = checkout / "docs" / "demo"
work = Path(tempfile.mkdtemp(prefix="chantier-docs-"))
proc = None
try:
    ds.set_scrub(work)
    surface = ds.make_surface(work)
    home = work / "home"
    home.mkdir()
    proc, url = ds.start_board(surface, home)
    state.write_text(json.dumps({"url": url, "surface": str(surface)}), encoding="utf-8")
    print("ready", url, flush=True)
    while not stop.exists():
        time.sleep(1)
finally:
    if proc is not None:
        ds.stop(proc)
    shutil.rmtree(work, ignore_errors=True)
    print("stopped", flush=True)
