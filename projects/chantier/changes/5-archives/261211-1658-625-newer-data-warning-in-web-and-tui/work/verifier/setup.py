# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""A fresh scratch surface from the checkout's docs/demo, made as
scripts/docs_screenshots.py `make_surface` does.   setup.py <checkout> <parent folder>"""

import sys
from pathlib import Path

sys.dont_write_bytecode = True
checkout, parent = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
sys.path.insert(0, str(checkout / "scripts"))
import docs_screenshots as ds  # noqa: E402

ds.Cfg.root, ds.Cfg.demo = checkout, checkout / "docs" / "demo"
parent.mkdir(parents=True, exist_ok=True)
surface = ds.make_surface(parent)
print("surface made:", surface.name, "in", parent.name)
