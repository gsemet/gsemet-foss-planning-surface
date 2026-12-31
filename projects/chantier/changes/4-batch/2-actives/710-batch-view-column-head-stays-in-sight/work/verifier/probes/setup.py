# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""setup.py <checkout> <work>: a throwaway copy of the checkout's demo under <work>/surface."""
import sys
from pathlib import Path

checkout, work = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
sys.path.insert(0, str(checkout / "scripts"))
import docs_screenshots as ds

ds.Cfg.root = checkout
ds.Cfg.demo = checkout / "docs" / "demo"
work.mkdir(parents=True, exist_ok=True)
surface = ds.make_surface(work)
(work / "home" / "no-transcripts").mkdir(parents=True, exist_ok=True)
print("surface", surface)
