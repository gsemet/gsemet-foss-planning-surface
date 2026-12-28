"""C3, C5: a root index.md, a nested index.md and a log.md that cannot be read."""

import json
import re
import shutil
from concurrent.futures import ThreadPoolExecutor

from lib import HERE, changed, fresh, put, run, snap, tb

seed = HERE / "seed"
kb = seed / "kb"
FILES = {"root-index": "index.md", "sub-index": "concepts/sub/index.md", "log": "log.md"}


def date(data):
    if data.startswith(b"---\n"):
        return data.replace(b"---\n", b"---\nwhen: 2026-13-45\n", 1)
    return b"---\nwhen: 2026-13-45\n---\n\n" + data


FAULTS = {
    "latin1": lambda d: d + b"\ncaf\xe9\n",
    "utf16": lambda d: d.decode().replace("\n", "\r\n").encode("utf-16"),
    "date": date,
}
PENDING = ("---\ntype: Concept\ntitle: Pending\ndescription: About pending\nkb_status: active\n"
           "tags:\n  - probe\n---\n\n# Pending\n\n[good](good.md)\n")
S = ["okf-schema"]
K = ["okfkb"]
COMMANDS = {
    "validate": S + ["validate", "--path", "kb"],
    "validate-md": S + ["validate-md", "--input", "kb/**/*.md", "--schemas-dir", "kb/_schema",
                        "--bundle-root", "kb"],
    "validate-md other": S + ["validate-md", "--input", "kb/concepts/*.md", "--schemas-dir",
                              "kb/_schema", "--bundle-root", "kb"],
    "lint": S + ["lint", "--path", "kb"],
    "lint --check": S + ["lint", "--path", "kb", "--check"],
    "lint --diff": S + ["lint", "--path", "kb", "--diff"],
    "list": S + ["list", "--path", "kb"],
    "index": S + ["index", "--path", "kb"],
    "stats": S + ["stats", "--path", "kb"],
    "backlinks": S + ["backlinks", "--path", "kb", "concepts/target"],
    "trust": S + ["trust", "--path", "kb", "concepts/target"],
    "kb validate": K + ["validate", "kb"],
    "kb update": K + ["update", "kb"],
    "kb update --check": K + ["update", "--check", "kb"],
    "kb update --diff": K + ["update", "--diff", "kb"],
    "kb search": K + ["search", "About", "kb"],
    "kb read": K + ["read", "concepts", "kb"],
    "kb query": K + ["query", "type:concept", "kb"],
    "kb get": K + ["get", "target", "kb"],
}


def one(job):
    case, name, side = job
    work = fresh(f"v-{case}-{side}-{re.sub(r'[^a-z]+', '-', name)}", HERE / "b" / f"vtpl-{case}")
    before = snap(work)
    code, out, err = run(side, work, *COMMANDS[name])
    result = dict(code=code, out=out, err=err, tb=tb(out, err), changed=changed(before, snap(work)))
    shutil.rmtree(work, ignore_errors=True)
    return "|".join(job), result


jobs = []
for fname, rel in FILES.items():
    for fault, edit in FAULTS.items():
        case = f"{fname}-{fault}"
        template = HERE / "b" / f"vtpl-{case}"
        if template.exists():
            shutil.rmtree(template)
        shutil.copytree(seed, template)
        put(template / "kb" / rel, edit((kb / rel).read_bytes()))
        put(template / "kb/concepts/pending.md", PENDING)
        for name in COMMANDS:
            jobs.append((case, name, "head"))
            jobs.append((case, name, "base"))

with ThreadPoolExecutor(8) as pool:
    results = dict(pool.map(one, jobs))
(HERE / "reserved.json").write_text(json.dumps(results), encoding="utf-8")


def cell(x, rel):
    text = x["out"] + x["err"]
    codes = ",".join(f"{c}{len(re.findall(rf'\b{c}\b', text))}" for c in ("E1", "E3", "W25")
                     if re.search(rf"\b{c}\b", text))
    hit = "B!" if f"kb/{rel}" in x["changed"] else ""
    return f"{'TB ' if x['tb'] else ''}x{x['code']} {codes or '-'} w{len(x['changed'])}{hit}"


for fname, rel in FILES.items():
    for fault in FAULTS:
        case = f"{fname}-{fault}"
        print(f"\n## {case}")
        for name in COMMANDS:
            h, b = results[f"{case}|{name}|head"], results[f"{case}|{name}|base"]
            print(f"  {name:20} head {cell(h, rel):24} base {cell(b, rel)}")
