"""C10: schema files that cannot be read, four extensions, with a syntax error as reference."""

import json
import re
import shutil
from concurrent.futures import ThreadPoolExecutor

from lib import HERE, changed, fresh, put, run, snap, tb

seed = HERE / "seed"
NOTE = "---\ntype: Note\ntitle: A note\ndescription: About a note\n---\n\n# A note\n"
GOOD = {
    "json": b'{"type": "object", "required": ["title"]}\n',
    "json5": b'{type: "object", required: ["title"]}\n',
    "yaml": b"type: object\nrequired: [title]\n",
    "yml": b"type: object\nrequired: [title]\n",
}
SYNTAX = {"json": b'{"type": \n', "json5": b"{type: \n", "yaml": b"type: [\n", "yml": b"type: [\n"}
LATIN = {k: v.replace(b"object", b"obj\xe9ct") for k, v in GOOD.items()}
UTF16 = {k: v.decode().encode("utf-16") for k, v in GOOD.items()}
DATE = {k: GOOD[k] + b"when: 2026-13-45\n" for k in ("yaml", "yml")}
TIME = {k: GOOD[k] + b"when: 2026-01-01T25:00:00\n" for k in ("yaml", "yml")}

S = ["okf-schema"]
COMMANDS = {
    "validate": S + ["validate", "--path", "kb"],
    "validate --strict": S + ["validate", "--path", "kb", "--strict"],
    "validate-md": S + ["validate-md", "--input", "kb/concepts/*.md", "--schemas-dir",
                        "kb/_schema", "--bundle-root", "kb"],
    "lint": S + ["lint", "--path", "kb"],
    "lint --check": S + ["lint", "--path", "kb", "--check"],
    "index": S + ["index", "--path", "kb"],
    "list": S + ["list", "--path", "kb"],
    "kb validate": ["okfkb", "validate", "kb"],
    "kb update": ["okfkb", "update", "kb"],
    "kb update --check": ["okfkb", "update", "--check", "kb"],
}

cases = {}
for ext in GOOD:
    for fault, table in (("good", GOOD), ("syntax", SYNTAX), ("latin1", LATIN), ("utf16", UTF16),
                         ("date", DATE), ("time", TIME)):
        if ext in table:
            cases[f"type-{ext}-{fault}"] = {
                f"kb/_schema/Note.schema.{ext}": table[ext], "kb/concepts/note.md": NOTE.encode()}
base_schema = (seed / "kb/_schema/Base.schema.yaml").read_bytes()
for fault, data in (("syntax", base_schema + b"\nzzz: [\n"), ("latin1", base_schema + b"\n# \xe9\n"),
                    ("utf16", base_schema.decode().encode("utf-16")),
                    ("date", base_schema + b"\nzzz: 2026-13-45\n"),
                    ("time", base_schema + b"\nzzz: 2026-01-01T25:00:00\n")):
    cases[f"base-{fault}"] = {"kb/_schema/Base.schema.yaml": data}
# a file reached by $ref that is not a *.schema.* file
ref = b"type: object\nrequired: [title]\n"
for ext in ("yaml", "json"):
    body = GOOD[ext]
    for fault, data in (("good", body), ("syntax", SYNTAX[ext]), ("latin1", LATIN[ext]),
                        ("utf16", UTF16[ext]), ("date", DATE.get(ext))):
        if data is not None:
            cases[f"ref-{ext}-{fault}"] = {
                "kb/_schema/Note.schema.yaml": f"allOf:\n  - $ref: common.{ext}\n".encode(),
                f"kb/_schema/common.{ext}": data, "kb/concepts/note.md": NOTE.encode()}


def one(job):
    case, name, side = job
    work = fresh(f"s-{case}-{side}-{re.sub(r'[^a-z]+', '-', name)}", HERE / "b" / f"stpl-{case}")
    before = snap(work)
    code, out, err = run(side, work, *COMMANDS[name])
    result = dict(code=code, out=out, err=err, tb=tb(out, err), changed=changed(before, snap(work)))
    shutil.rmtree(work, ignore_errors=True)
    return "|".join(job), result


jobs = []
for case, files in cases.items():
    template = HERE / "b" / f"stpl-{case}"
    if template.exists():
        shutil.rmtree(template)
    shutil.copytree(seed, template)
    for rel, data in files.items():
        put(template / rel, data)
    for name in COMMANDS:
        jobs.append((case, name, "head"))
        jobs.append((case, name, "base"))

with ThreadPoolExecutor(8) as pool:
    results = dict(pool.map(one, jobs))
(HERE / "schemas.json").write_text(json.dumps(results), encoding="utf-8")


def cell(x):
    text = x["out"] + x["err"]
    w17 = len(re.findall(r"\bW17\b", text))
    bad = "schema!" if any("_schema" in c for c in x["changed"]) else ""
    return f"{'TB ' if x['tb'] else ''}x{x['code']} W17:{w17} w{len(x['changed'])}{bad}"


for case in cases:
    print(f"\n## {case}")
    for name in COMMANDS:
        h, b = results[f"{case}|{name}|head"], results[f"{case}|{name}|base"]
        same = ""
        if case.endswith(("good", "syntax")):
            same = "SAME" if (h["code"], h["out"], h["err"], h["changed"]) == (
                b["code"], b["out"], b["err"], b["changed"]) else "DIFF"
        print(f"  {name:20} head {cell(h):22} base {cell(b):22}{same}")
