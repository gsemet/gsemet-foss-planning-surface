"""The two facts of the description's "Known gaps", on the real command at the head."""

from __future__ import annotations

import time

from probe_common import *  # noqa: F403

C = "SwRS-DEMO-CORE-{:03d}".format
TOTAL, RETIRED = 1336, 672
SWRS = TOTAL - 1
LIVE = list(range(RETIRED + 1, SWRS + 1))

# A list written with leading commas, the middle item purged.
p = new_project("description/comma")
write_req(p, "StRS-DEMO-CORE-001", tier="StRS")
write_req(p, C(1), "proposed")
write_req(p, C(2), "deprecated")
write_req(p, C(3), "proposed")
ok(p, "update-coverage", "requirements")
ok(p, "lint", "requirements")
upper = next((p / "requirements/tiers").rglob("StRS-DEMO-CORE-001.md"))
text = upper.read_text("utf-8")
block = f"derived_by:\n- {C(1)}\n- {C(2)}\n- {C(3)}\n"
check("comma setup: generated block list found", block in text, text)
upper.write_text(text.replace(block, f"derived_by: [ {C(1)}\n  , {C(2)}\n  , {C(3)}\n  ]\n"), encoding="utf-8")
ok(p, "purge", "--path", "requirements", "--yes")
after = upper.read_text("utf-8")
value = after[after.index("derived_by:"):].split("]")[0] + "]"
say(f"derived_by after the purge: {value!r}")
check("comma: one line holds only a comma", [line.strip() for line in value.splitlines()].count(",") == 1)
result = run(p, "validate", "requirements", show=False)
check("comma: okfreq validate exits 0 on the result", result.returncode == 0, result.stderr[-1000:])

# Duration of the real command, without the open-counting harness.
q = new_project("description/scale")
write_req(q, "StRS-DEMO-CORE-001", tier="StRS")
for n in range(1, SWRS + 1):
    if n <= RETIRED and n % 2:
        write_req(q, C(n), "superseded", f"superseded_by: ../core/{C(LIVE[n % len(LIVE)])}.md\n")
    elif n <= RETIRED:
        write_req(q, C(n), "deprecated")
    else:
        write_req(q, C(n), "proposed")
ok(q, "update-coverage", "requirements")
ok(q, "lint", "requirements")
for args in (("purge", "--path", "requirements"), ("purge", "--path", "requirements", "--yes")):
    start = time.time()
    result = run(q, *args, show=False)
    say(f"okfreq {' '.join(args)}: exit={result.returncode} in {time.time() - start:.0f} s")
    check(f"scale: exit 0 ({args[-1]})", result.returncode == 0, result.stderr[-1000:])
save("description-facts.log")
