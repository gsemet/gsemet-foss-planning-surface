"""Call one op of a running Board (its link read from the server's output). The key is never printed.

usage: python -I call.py <server output> <op> [<json body>] [--events]

--events prints, for every list named `events` or `activity` in the answer, each actor with its count.
"""

import collections
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
args = [a for a in sys.argv[1:] if a != "--events"]
link = re.search(r"board on (\S+) over", Path(args[0]).read_text(encoding="utf-8")).group(1)
parts = urllib.parse.urlsplit(link)
key = urllib.parse.parse_qs(parts.query)["k"][0]
base = f"{parts.scheme}://{parts.netloc}"
body = (args[2] if len(args) > 2 else "{}").encode()
request = urllib.request.Request(
    f"{base}/api/v1/call/{args[1]}",
    data=body,
    headers={"X-Chantier-Board-Key": key, "Content-Type": "application/json"},
    method="POST",
)
try:
    with urllib.request.urlopen(request, timeout=30) as answer:
        status, text = answer.status, answer.read().decode()
except urllib.error.HTTPError as error:
    status, text = error.code, error.read().decode()
except urllib.error.URLError as error:
    print(f"no answer at {base}: {error.reason}")
    raise SystemExit(1) from None


def walk(value: object, path: str) -> None:
    if isinstance(value, dict):
        for name, inner in value.items():
            if name in {"events", "activity"} and isinstance(inner, list):
                actors = collections.Counter(e.get("actor") for e in inner if isinstance(e, dict))
                print(f"{path}/{name}: {dict(actors)}")
            walk(inner, f"{path}/{name}")
    elif isinstance(value, list):
        for i, inner in enumerate(value):
            walk(inner, f"{path}/{i}")


print(f"{args[1]} -> {status} at {base}")
if "--events" in sys.argv:
    data = json.loads(text)
    walk(data, "")
    print("'chief-of-staff' in answer:", "chief-of-staff" in text)
    print("'Chief of Staff' in answer:", "Chief of Staff" in text)
    for hit in re.finditer("chief-of-staff|Chief of Staff", text):
        print("  ...", text[max(0, hit.start() - 90) : hit.end() + 40].replace(key, "<key>"))
else:
    print(text[:600].replace(key, "<key>"))
