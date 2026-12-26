"""C1, C2, C4, C5, C6."""

import json

from common import *  # noqa: F403

say("\n=== C2")
root = project("c2")
strs = new(root, "strs", "A user reads reports", lifecycle="proposed")
ids = {}
for name in ["draft", "deprecated", "superseded", "exempt", "strsonly", "both", "approved", "shipped"]:
    if name == "strsonly":
        continue
    ids[name] = new(
        root,
        "swrs",
        f"Do {name} work",
        "--derives-from",
        strs,
        lifecycle="draft" if name == "draft" else "proposed",
    )
edit(doc(root, ids["deprecated"]), "req_lifecycle: proposed", "req_lifecycle: deprecated")
target = doc(root, ids["both"]).relative_to(root / "requirements/tiers").as_posix()
edit(
    doc(root, ids["superseded"]),
    "req_lifecycle: proposed",
    f"req_lifecycle: superseded\nsuperseded_by: /{target}",
)
edit(doc(root, ids["exempt"]), "annotation_exemption: false\nexemption_reason:\n", "annotation_exemption: true\nexemption_reason: Declarative only.\n")
edit(
    doc(root, ids["approved"]),
    "req_lifecycle: proposed",
    "req_lifecycle: approved\napproved_by: owner@example.com\napproved_at: 2026-12-01T09:00:00+01:00",
)
edit(doc(root, ids["shipped"]), "req_lifecycle: proposed", "req_lifecycle: shipped")
schema = root / "requirements/tiers/_schema/base.schema.yaml"
edit(schema, "    - superseded\n    description", "    - superseded\n    - shipped\n    description")
edit(schema, "      superseded: deprecated\n", "      superseded: deprecated\n      shipped: stable\n")
write(root / "src/both.py", marker("implements", ids["both"]))
write(root / "tests/test_both.py", marker("tests", ids["both"]))
say("ids:", ids, "StRS without marker:", strs)
_, out = run(["validate", root])
reported = {name for name, ident in ids.items() if any(f" {ident} " in l for l in w006(out))}
say("W006 for:", sorted(reported), "| lines:", len(w006(out)), "| StRS named:", any(strs in l for l in w006(out)))

