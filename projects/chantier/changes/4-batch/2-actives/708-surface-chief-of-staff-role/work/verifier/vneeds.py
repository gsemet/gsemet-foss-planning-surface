"""What the board of the scratch surface `v` serves for "All projects": `python vneeds.py <out>`
writes each project's `needs_you` (what the Notifications page draws) to `<out>` and prints it, with
the kinds of `surface_events`, and whether the read key sees an ask's text."""

import json
import sys
import urllib.request
from pathlib import Path

here = Path(__file__).resolve().parent
data = json.loads((here / "v" / ".git" / "chantier" / "board.json").read_text(encoding="utf-8"))
base = f"http://127.0.0.1:{data['board']['port']}"


def board_get(key):
    request = urllib.request.Request(
        f"{base}/api/v1/call/board.get",
        data=b"{}",
        method="POST",
        headers={"X-Chantier-Board-Key": key, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        body = json.loads(response.read().decode("utf-8"))
    return body.get("data", body)


full = board_get(data["key"])
needs = {
    p["id"]: sorted((n["kind"], n["cr"], n["key"].split(":")[0]) for n in p["needs_you"])
    for p in full["projects"]
}
Path(sys.argv[1]).write_text(json.dumps(needs, indent=1), encoding="utf-8")
print("source of the board:", data["board"]["source"].split("Projets/")[-1])
print("needs_you:", json.dumps(needs))
for p in full["projects"]:
    print(p["id"], "surface_events kinds:", [e["kind"] for e in p.get("surface_events", [])] or "no field")
read = board_get(data["read_key"])
print("read key sees an ask text:", any("text" in e for p in read["projects"] for e in p.get("surface_events", [])))
