import re, pathlib
ROOT = pathlib.Path(__file__).parent
def parts(tree, name):
    text = (ROOT / tree / "requirements/tiers/swrs/editing" / name).read_text(encoding="utf-8")
    out, head = {}, None
    front = text.split("\n---\n", 1)
    body = front[1] if len(front) > 1 else text
    for block in re.split(r"(?m)^(?=#{2,3} )", body):
        title = block.split("\n", 1)[0].strip()
        out[title[:40] if title.startswith("#") else "(statement)"] = " ".join(block.split())
    return out
changed = {}
for path in sorted((ROOT / "head/requirements/tiers/swrs/editing").glob("SwRS-*.md")):
    base, head = parts("base", path.name), parts("head", path.name)
    keys = [k for k in {**base, **head} if base.get(k) != head.get(k) and not re.match(r"#+ (Notes|Verification|Rationale|Coverage|Traceab|Implementation|Test)", k)]
    if keys:
        changed[path.stem[-3:]] = keys
log = (ROOT / "head/requirements/tiers/log.md").read_text(encoding="utf-8")
entry = log[log.index("2026-12-28"):]
entry = entry[: entry.find("\n## ", 10) if "\n## " in entry[10:] else len(entry)]
for k, v in changed.items():
    print(k, "logged" if re.search(rf"EDIT-{k}\b", entry) else "NOT-IN-LOG", v)
print(len(changed))
