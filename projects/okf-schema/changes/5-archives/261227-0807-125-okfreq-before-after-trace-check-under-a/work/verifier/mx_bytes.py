"""H2, H3, H4, H7: the H1 traces re-encoded, no real shell. Usage: python mx_bytes.py <okfreq>"""

from __future__ import annotations

import codecs
import subprocess
import sys
from pathlib import Path

M = Path(__file__).resolve().parents[1] / "scratch" / "v3" / "mx"
CELLS = {
    "h2": (b"", "utf-8", "\n"),
    "h3": (b"", "utf-8", "\n"),
    "h4": (b"", "utf-8", "\r\n"),
    "h7": (codecs.BOM_UTF16_BE, "utf-16-be", "\r\n"),
}
for cell, (mark, encoding, newline) in CELLS.items():
    for state in ("before", "after", "lost"):
        text = (M / "h1" / f"{state}.json").read_bytes().decode().replace("\r\n", "\n")
        (M / cell / f"{state}.json").write_bytes(mark + text.replace("\n", newline).encode(encoding))
    print(f"{cell}: written bytes (no shell), first bytes {(M / cell / 'before.json').read_bytes()[:4].hex(' ')}")
    for state in ("after", "lost"):
        done = subprocess.run(
            [sys.argv[1], "trace-compare", str(M / cell / "before.json"), str(M / cell / f"{state}.json"),
             "--mapping", str(M / "h1" / "map.yml")],
            capture_output=True, text=True, check=False)
        print(f"$ okfreq trace-compare {cell}/before.json {cell}/{state}.json --mapping h1/map.yml")
        print((done.stdout + done.stderr).rstrip())
        print(f"[exit {done.returncode}]")
