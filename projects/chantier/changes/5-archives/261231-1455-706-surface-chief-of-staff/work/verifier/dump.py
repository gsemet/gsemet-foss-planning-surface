"""Save the History, Costs and Dashboard answers of a running Board for one project, as JSON.

usage: python -I dump.py <server output> <project> <out.json>
"""

import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

out_file, project, target = sys.argv[1], sys.argv[2], Path(sys.argv[3])
link = re.search(r"board on (\S+) over", Path(out_file).read_text(encoding="utf-8")).group(1)
parts = urllib.parse.urlsplit(link)
key = urllib.parse.parse_qs(parts.query)["k"][0]


def call(op: str, body: dict) -> object:
    request = urllib.request.Request(
        f"{parts.scheme}://{parts.netloc}/api/v1/call/{op}",
        data=json.dumps(body).encode(),
        headers={"X-Chantier-Board-Key": key, "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=120) as answer:
        return json.load(answer)["data"]


got = {
    "costs": call("costs.get", {"project": project}),
    "dashboard": call("dashboard.get", {"project": project, "range": "all"}),
    "history-month": call("history.get", {"project": project, "period": "month", "tz": "UTC"}),
    "history-november": call(
        "history.get", {"project": project, "period": "month", "date": "2026-11-15", "tz": "UTC"}
    ),
}
target.write_text(json.dumps(got, indent=1, sort_keys=True, ensure_ascii=False), encoding="utf-8")
print(target.name, {name: len(json.dumps(value)) for name, value in got.items()})
