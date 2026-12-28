"""Stop the scratch board with its own `board.stop` call; prints the status only, never the key.
Usage: python stop_board.py <file holding the board's printed address>."""

import re
import sys
import urllib.request
from pathlib import Path

text = Path(sys.argv[1]).read_text(encoding="utf-8")
address, key = re.search(r"board on (http://[^/]+)/\?k=(\S+) over", text).groups()
request = urllib.request.Request(
    f"{address}/api/v1/call/board.stop",
    data=b"{}",
    headers={"X-Chantier-Board-Key": key, "Content-Type": "application/json"},
    method="POST",
)
with urllib.request.urlopen(request, timeout=30) as response:
    print("POST board.stop with <key> ->", response.status)
