"""Which record keys hold the ids found in STATUS.md and STATUS.json; values masked.
Args: <CR folder> <changes folder>."""
import json, re, sys
from pathlib import Path
cr, changes = map(Path, sys.argv[1:3]); user = Path.home().name
exec((cr / "work/verifier/search_known.py").read_text(encoding="utf-8").split("texts = {}")[0].replace("cr, changes, code = map(Path, sys.argv[1:4])", ""))
def where(o, val, path=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from where(v, val, f"{path}.{k}")
    elif isinstance(o, list):
        for v in o: yield from where(v, val, path + "[]")
    elif isinstance(o, str) and val in o:
        yield path
for name in ("STATUS.md", "STATUS.json"):
    text = (cr / name).read_text(encoding="utf-8")
    present = [i for i in ids if i in text]
    for n, i in enumerate(present, 1):
        keys = set()
        for f in sources:
            chunks = [f.read_text(encoding="utf-8")] if f.suffix == ".json" else f.read_text(encoding="utf-8").splitlines()
            for c in chunks:
                if c.strip(): keys |= {f"{f.name}:{k}" for k in where(json.loads(c), i)}
        lines = [k for k, l in enumerate(text.splitlines(), 1) if i in l]
        shown = text.splitlines()[lines[0] - 1]
        for j in present: shown = shown.replace(j, "<value>")
        print(f"{name} value {n}: length {len(i)}, lines {lines}, record keys {sorted(keys)[:5]}\n    {shown.replace(user, '<user>').strip()[:160]}")
