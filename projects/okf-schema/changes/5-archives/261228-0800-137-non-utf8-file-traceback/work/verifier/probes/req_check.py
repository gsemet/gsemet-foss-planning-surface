"""Read req.json: broken file rewritten, exit and line count of the refusals, message samples."""

import json

from lib import HERE

r = json.loads((HERE / "req.json").read_text(encoding="utf-8"))
P = "proj/.agents/requirements/"
TARGET = {
    "doc": P + "tiers/swrs/SwRS-default-001.md",
    "log": P + "tiers/log.md",
    "index": P + "tiers/index.md",
    "subindex": P + "tiers/swrs/index.md",
    "guideline": P + "guidelines/requirements.guidelines.md",
    "config": P + "config.yml",
    "typeschema": P + "tiers/_schema/swrs.schema.yaml",
    "baseschema": P + "tiers/_schema/base.schema.yaml",
}
rewritten, odd, refusals = [], [], {}
for key, v in r.items():
    case, name, side = key.split("|")
    if side != "head" or case == "clean":
        continue
    kind, fault = case.split(":")
    if TARGET[kind] in v["changed"]:
        rewritten.append(f"{case}|{name}")
    text = v["out"] + v["err"]
    if v["tb"]:
        odd.append(f"TB {case}|{name}")
    errors = [ln for ln in text.splitlines() if ln.startswith("Error:")]
    if errors:
        if len(errors) != 1 or v["code"] != 1 or v["changed"]:
            odd.append(f"{case}|{name} x{v['code']} n{len(errors)} changed={v['changed']}")
        refusals.setdefault(case, {})[name] = (errors[0], v["out"], v["err"])
print("unreadable/broken file rewritten at head:", rewritten)
print("refusals that are not one Error line, exit 1, nothing written:", odd)
for case, by_name in refusals.items():
    print(f"\n## {case}: {len(by_name)} commands refuse")
    seen = {}
    for name, (line, out, err) in by_name.items():
        seen.setdefault((line.replace(str(HERE), "<scratch>"), bool(out.strip())), []).append(name)
    for (line, has_out), names in seen.items():
        print(f"  [{', '.join(names[:3])}{' ...' if len(names) > 3 else ''}] stdout={'yes' if has_out else 'empty'}")
        print("    " + line[:520])
