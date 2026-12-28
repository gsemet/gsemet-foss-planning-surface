"""Read schemas.json: fault vs syntax error at head, clean and syntax cases head vs base."""

import json
import re

from lib import HERE

r = json.loads((HERE / "schemas.json").read_text(encoding="utf-8"))


def norm(s):
    return re.sub(r"s-[a-z0-9-]+?-(head|base)-[a-z-]+(?=[\\/])", "X", s)


cases = sorted({k.split("|")[0] for k in r}, key=lambda c: c)
names = [n for n in dict.fromkeys(k.split("|")[1] for k in r) if n != "validate-md"]


def cell(x):
    w17 = len(re.findall(r"\bW17\b", x["out"] + x["err"]))
    return f"{'TB ' if x['tb'] else ''}x{x['code']}/W17:{w17}/w{len(x['changed'])}"


tb_head = [k for k, v in r.items() if k.endswith("|head") and v["tb"]]
print("head tracebacks:", tb_head)
print("head schema files rewritten:",
      [k for k, v in r.items() if k.endswith("|head") and any("_schema" in c for c in v["changed"])])
for case in cases:
    kind, *rest = case.split("-")
    print(f"{case:18}", " ".join(f"{cell(r[case + '|' + n + '|head'])}" for n in names),
          "| base:", " ".join(sorted({cell(r[case + '|' + n + '|base']).split('/')[0] for n in names})))
print("columns:", names)
print()
for case in cases:
    if case.endswith(("good", "syntax")):
        d = [n for n in names
             if tuple(norm(str(r[f"{case}|{n}|head"][f])) for f in ("code", "out", "err", "changed"))
             != tuple(norm(str(r[f"{case}|{n}|base"][f])) for f in ("code", "out", "err", "changed"))]
        print(case, "head!=base:", d)
print()
for case in cases:
    if case.endswith(("latin1", "utf16", "date", "time", "syntax")):
        v = r[case + "|validate|head"]
        lines = [ln for ln in (v["out"] + v["err"]).splitlines() if "W17" in ln]
        print(case, "|", norm(lines[0]).split("X", 1)[-1][:200] if lines else "(no W17)")
