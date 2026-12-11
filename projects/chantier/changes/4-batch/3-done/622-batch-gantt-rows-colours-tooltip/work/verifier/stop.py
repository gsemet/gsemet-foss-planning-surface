"""Stop my scratch boards with server.stop. Usage: python stop.py <task output>...

Reads the address and private key from each board's own output and prints neither
the key nor the link that holds it.
"""

import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

for path in sys.argv[1:]:
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="replace")
    line = next(l for l in text.splitlines() if "board on" in l)
    match = re.search(r"https?://[^/\s]+:(\d+)/\S*?[?#&]k=([A-Za-z0-9_\-]+)", line)
    port, key = match.group(1), match.group(2)
    base = f"http://127.0.0.1:{port}"
    request = urllib.request.Request(
        f"{base}/api/v1/call/server.stop",
        data=json.dumps({}).encode(),
        headers={"X-Chantier-Board-Key": key, "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as answer:
            body = answer.read().decode(errors="replace").replace(key, "<key>")
            print(port, "stop:", answer.status, body[:300])
    except urllib.error.HTTPError as error:
        print(port, "stop:", error.code, error.read().decode(errors="replace").replace(key, "<key>")[:300])
    except OSError as error:
        print(port, "stop:", error)
