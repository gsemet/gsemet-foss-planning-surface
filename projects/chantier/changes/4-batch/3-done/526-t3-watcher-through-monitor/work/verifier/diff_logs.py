"""The base and head runs of `live_watch.py`, per host, with the tree, port and PID names erased;
and the in-process restart lines of `ways_and_lines.py`, base against head."""

import difflib
import re
from pathlib import Path

ev = Path(__file__).parent / "evidence"


def blocks(label: str) -> dict[str, list[str]]:
    text = (ev / f"watch-lines-{label}.log").read_text(encoding="utf-8")
    text = text.replace(f"<{label}>", "<tree>").replace(f"p-{label}", "p-x").replace(f"cfg-{label}", "cfg-x")
    text = text.replace(f"verify526-{label}-", "verify526-")
    out: dict[str, list[str]] = {}
    host, part = None, ""
    for line in text.split("\n"):
        if line.startswith("======== "):
            part, host = line[9], None
            continue
        if line.startswith("-- host "):
            host = line[8:]
            continue
        if line.startswith("my board") or line.startswith("server.json holds") or line.startswith("after: "):
            host = None
        if host:
            out.setdefault(f"{host} section {part}", []).append(line)
    return out


base, head = blocks("base"), blocks("head")
for key in base:
    a, b = base[key], head[key]
    changed = [ln for ln in difflib.unified_diff(a, b, n=0, lineterm="") if ln[:1] in "+-" and ln[:3] not in ("+++", "---")]
    print(f"{key}: lines base={len(a)} head={len(b)}", "IDENTICAL" if a == b else f"{len(changed) // 2} line(s) differ")
    minus = [ln[1:] for ln in changed if ln[0] == "-"]
    plus = [ln[1:] for ln in changed if ln[0] == "+"]
    for old, new in zip(minus, plus):
        only_flag = new.replace(" --stream", "") == old.replace(" --stream", "") and new.count(" --stream") == old.count(" --stream") + 1
        print(f"   only an added ` --stream`: {only_flag}; head line starts `{new[:60]}`")

text = (ev / "ways-briefs-lines.log").read_text(encoding="utf-8")
found = {
    (m[1], m[2]): m[3].split("\n")
    for m in re.finditer(r"## in-process, (\w+), host (\w+): [^\n]*\n(.*?)\nexit \d+", text, re.S)
}
for (tree, host), lines in found.items():
    mode = ""
    for flag in ("-- stream=True", "-- stream=False"):
        start = lines.index(flag) + 1
        end = next((i for i in range(start, len(lines)) if lines[i].startswith("-- ")), len(lines))
        own = [ln for ln in lines[start:end] if ln.startswith("watch: ")]
        flagged = sum(ln.rstrip(")").endswith(" --stream") for ln in own)
        print(f"in-process {tree} {host} {flag[3:]}: {flagged} of {len(own)} restart lines end with --stream")
print("in-process claude, base == head:", found[("base", "claude")] == found[("head", "claude")])
