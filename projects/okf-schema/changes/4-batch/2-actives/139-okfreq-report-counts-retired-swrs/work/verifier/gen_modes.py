"""Write every report form of each mode bundle with one source tree: gen_modes.py SRC BUNDLES OUT."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, sys.argv[1])

from okf_schema.okfreq.cli import okfreq  # noqa: E402

bundles, out = Path(sys.argv[2]), Path(sys.argv[3])
for mode in ("linked", "validation", "acceptance"):
    for moment in ("before", "after"):
        dist = out / mode / moment
        dist.mkdir(parents=True)
        okfreq.main(
            [
                "generate-report", str(bundles / mode / moment / ".agents" / "requirements"),
                "--output-json", str(dist / "r.json"),
                "--output-summary-md", str(dist / "r.md"),
                "--html-single", str(dist / "one.html"),
                "--html-site", str(dist / "site"),
                "--html-chunks", str(dist / "chunks"),
            ],
            standalone_mode=False,
        )
        print("generated", mode, moment)
