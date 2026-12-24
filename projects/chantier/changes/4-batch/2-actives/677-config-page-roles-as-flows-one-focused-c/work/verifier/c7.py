"""C7: the families `config.get` offers per host against an independent reading of the catalogue
(copilot-models.json), MODELS["claude"] and the shipped defaults."""

import json
import re
from pathlib import Path

import yaml

from lib import Board

HEAD = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-677")
catalog = json.loads((HEAD / "skills/chantier/scripts/cli/src/chantier/playbook/copilot-models.json").read_text(encoding="utf-8"))
models = catalog["models"] if isinstance(catalog, dict) else catalog
print("catalogue keys of one entry:", sorted(models[0]))
CLAUDE = {"opus": "claude-opus-5-6", "sonnet": "claude-sonnet-5-6", "haiku": "claude-haiku-5-5", "fable": "claude-fable-5-2"}

SHAPES = (r"^claude-(?P<f>[a-z]+)-(?P<v>\d+(?:[.-]\d+)?)$", r"^gemini-(?P<v>\d+(?:\.\d+)?)-(?P<f>[a-z]+)$",
          r"^gpt-(?P<v>\d+(?:\.\d+)?)-(?P<f>[a-z]+)$")


def parse(word):
    for shape in SHAPES:
        m = re.match(shape, word)
        if m:
            return m["f"], tuple(int(x) for x in re.split(r"[.-]", m["v"])), word


ga = {}
for m in models:
    status = str(m.get("status", m.get("release_status", ""))).upper()
    if status and status != "GA":
        continue
    found = parse(m["id"])
    if found and found[1] >= ga.get(found[0], ((), ""))[0]:
        ga[found[0]] = (found[1], found[2])

b = Board()
b.open()
view = b.view()
b.close()
got = {h: {f["alias"].removeprefix("newest-"): f["id"] for f in view["hosts"][h]["families"]} for h in view["hosts"]}
for h, fams in got.items():
    print(h, len(fams), fams)
print("claude matches MODELS:", got["claude"] == CLAUDE)
want = {f: i for f, (_, i) in ga.items()}
print("copilot expected:", want)
print("copilot matches the highest GA per family:", got["copilot"] == want, "| newest-opus:", got["copilot"].get("opus"), "| newest-sol:", got["copilot"].get("sol"))

defaults = yaml.safe_load((HEAD / "config/chantier.defaults.yml").read_text(encoding="utf-8"))
shipped = {}
for role in defaults["hosts"]["t3code"]["roles"].values():
    for key in ("model", "escalation"):
        value = role.get(key) or []
        for word in [value] if isinstance(value, str) else value:
            found = parse(word.split("/")[-1])
            shipped.setdefault(found[0] if found else word, []).append(found[1] if found else None)
short = []
for family, versions in shipped.items():
    offered = got["t3code"].get(family)
    ok = offered and parse(offered)[1] >= max(versions)
    print(f"  t3code shipped family {family}: highest shipped {max(versions)} -> newest {offered}", "" if ok else "  <-- MISSING/OLDER")
    ok or short.append(family)
print("t3code: every shipped family has a newest alias not older:", not short)
other = {f: i for f, i in got["t3code"].items() if not i.startswith("claude-")}
print("t3code GPT/Gemini same as Copilot:", all(got["copilot"].get(f) == i for f, i in other.items()), len(other),
      "| copilot non-Claude missing on t3code:", sorted(f for f, i in got["copilot"].items() if not i.startswith("claude-") and f not in got["t3code"]))
