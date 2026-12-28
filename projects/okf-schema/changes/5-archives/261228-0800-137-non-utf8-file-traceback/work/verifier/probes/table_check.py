"""C4 details from table-pending.json: stdout form, stderr text, content, show and yaml vs base."""

import json
import re

from lib import HERE

r = json.loads((HERE / "table-pending.json").read_text(encoding="utf-8"))
BAD = ("u8-fm", "u8-body", "utf16", "date", "time")


def got(v, c, s="head"):
    return r[f"{v}|{c}|{s}"]


print("show head==base (code,out,err):",
      {v: tuple(got(v, "show")[k] for k in ("code", "out", "err"))
          == tuple(got(v, "show", "base")[k] for k in ("code", "out", "err")) for v in BAD})
for v in BAD:
    t = got(v, "trust")
    print(f"trust {v:8} x{t['code']} out={t['out'].strip()[:90]!r} err-lines={len(t['err'].strip().splitlines())}"
          f" err={t['err'].strip()[:60]!r}")
for c in ("kb search json", "kb query json"):
    for v in BAD:
        x = got(v, c)
        data = json.loads(x["out"])
        print(f"{c:15} {v:8} stdout parses, {len(data)} item(s); stderr E1 lines="
              f"{sum('E1' in ln for ln in x['err'].splitlines())}")
for v in ("u8-body", "date"):
    for c in ("list", "stats", "backlinks", "kb search paths", "kb read", "kb get path", "kb get other",
              "okf-schema kb search"):
        x = got(v, c)
        print(f"--- {v} {c}: x{x['code']} stdout={x['out'].strip()[:230]!r}")
for v in BAD:
    for c in ("kb get path", "kb get stem"):
        x = got(v, c)
        assert x["out"] == "" and x["code"] == 1, (v, c, x["out"][:200])
print("kb get path/stem on the broken file: stdout empty, exit 1 in all five faults")
for v in ("clean", "yaml"):
    print(v, "commands with head!=base:",
          [c for c in dict.fromkeys(k.split("|")[1] for k in r)
           if tuple(str(got(v, c)[k]) for k in ("code", "out", "err", "changed"))
           != tuple(str(got(v, c, "base")[k]) for k in ("code", "out", "err", "changed"))])
