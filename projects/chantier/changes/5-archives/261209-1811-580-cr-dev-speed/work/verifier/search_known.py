"""Two checks, no value printed. (1) every id the host's batch records hold, searched in the CR
folder; (2) every id-shaped string of a log, searched in the tracked sources of the code.
Args: <CR folder> <changes folder> <code checkout>."""
import json, os, re, subprocess, sys
from pathlib import Path

cr, changes, code = map(Path, sys.argv[1:4])
ids: set[str] = set()

def walk(o, key=""):
    if isinstance(o, dict):
        for k, v in o.items():
            walk(v, k)
    elif isinstance(o, list):
        for v in o:
            walk(v, key)
    elif isinstance(o, str) and re.search(r"(?i)agent|session|transcript|thread|foreman|driver|seat|^by$|^id$", key):
        tail = o.replace("\\", "/").rsplit("/", 1)[-1].removesuffix(".jsonl")
        for v in {o, tail, *re.split(r"[:\s]", tail)}:
            if len(v) >= 12 and re.search(r"\d", v) and re.search(r"[0-9a-f]{8}", v):
                ids.add(v)

sources = [*changes.glob("4-batch/*.json*"), *changes.glob("5-archives/batches/*.json"), *changes.glob("4-batch/*/*/STATUS.json")]
for f in sources:
    for chunk in ([f.read_text(encoding="utf-8")] if f.suffix == ".json" else f.read_text(encoding="utf-8").splitlines()):
        if chunk.strip():
            walk(json.loads(chunk))
texts = {}
for d, _, names in os.walk(cr):
    for n in names:
        f = Path(d) / n
        texts[f.relative_to(cr).as_posix()] = f.read_bytes().decode("utf-8", "replace").replace("\x00", "")
found = {rel: sum(i in t for i in ids) for rel, t in texts.items()}
print(f"known ids from {len(sources)} record files: {len(ids)}; CR files holding one: " + str({k: v for k, v in found.items() if v}))
name = subprocess.run(["git", "config", "user.name"], cwd=code, capture_output=True, text=True).stdout.strip()
parts = [p for p in name.split() if len(p) > 3]
print(f"user's git name, {len(parts)} parts; CR files holding one:", [r for r, t in texts.items() if any(p.lower() in t.lower() for p in parts)])
log = texts["work/gates/test-132e222b.log"]
shaped = set(re.findall(r"(?i)(?<![0-9a-f])(?=[0-9a-f]*[a-f])(?=[0-9a-f]*\d)[0-9a-f]{32}(?![0-9a-f])", log))
shaped |= set(re.findall(r"(?<![0-9a-zA-Z])a[0-9a-f]{16}(?![0-9a-zA-Z])", log))
shaped |= set(re.findall(r"[\w.+-]+@[\w-]+\.com", log))
tracked = subprocess.run(["git", "ls-files"], cwd=code, capture_output=True, text=True).stdout.split()
blob = "\n".join((code / p).read_text(encoding="utf-8", errors="replace") for p in tracked if p.endswith((".py", ".json", ".yaml", ".yml", ".md", ".txt", ".js", ".ts", ".tsx")))
absent = sorted(s for s in shaped if s not in blob)
print(f"id-shaped or address strings in the test log: {len(shaped)} distinct; found in the tracked sources: {len(shaped) - len(absent)}; not found: {len(absent)}")
for s in absent:
    line = next(l for l in log.splitlines() if s in l)
    print("  not in sources:", line.replace(s, "<value>")[:200])
