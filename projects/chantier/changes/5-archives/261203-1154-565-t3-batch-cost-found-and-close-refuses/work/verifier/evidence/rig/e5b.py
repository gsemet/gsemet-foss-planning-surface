"""T3 Code: pricing errors that are not T3Unknown (corrupt transcripts) keep no path or id; the
Chief of Staff's session never refuses the close; a bare id audit through the eval kit's reader."""

import json

from w import CHIEF, TID, World

FULL = f"mcp:{TID}"


def t3(name, broken=()):
    w = World("head", name, host="t3code")
    w.open("T3 one", steer=FULL, T3CODE_THREAD_ID=CHIEF)
    w.transcript("uuid-steer", 5)
    w.transcript("uuid-chief", 1)
    w.transcript("uuid-drv", 2)
    for s in broken:
        w.transcript(s, 0, raw="{broken\n")
    w.store([(FULL, "claudeAgent", "uuid-steer"), (CHIEF, "claudeAgent", "uuid-chief"),
             ("th-drv", "claudeAgent", "uuid-drv")], [("task-drv", FULL, "th-drv", "Drive one")])
    w.merged([0.5])
    return w


NEEDLES = ["uuid-", TID, "mcp:", "th-drv", "task-drv", "chief-made-up", Path.home().name, "cp\\\\", "\\cp\\"]
for label, broken in (("steering corrupt", ("uuid-steer", "uuid-chief")),
                      ("a Driver's corrupt", ("uuid-drv",))):
    w = t3(f"h-{label.split()[0]}", broken)
    code, out, err = w("close", "--yes")
    print(f"[{label}] close --yes -> exit {code}: {w.clean(err.splitlines()[0])[:220] if err else ''}")
    code, out, err = w("close", "--unpriced", "--yes")
    rec, md = w.archived()
    raw = (w.changes / "5-archives" / "batches" / "batch-01.json").read_text("utf-8")
    print(f"[{label}] --unpriced --yes -> exit {code}; cost_cause={rec['cost_cause']!r}; "
          f"outside_unknown={rec['cost_receipt'].get('outside_unknown')!r}")
    print(f"[{label}]   private strings in json: {[n for n in NEEDLES if n in raw]}; "
          f"in md: {[w.clean(n) for n in NEEDLES if n in md]}")

print("--- Chief of Staff's thread unreadable on a priced T3 batch: not a refusal")
w = t3("h-chiefgone")
w.store([(FULL, "claudeAgent", "uuid-steer"), ("th-drv", "claudeAgent", "uuid-drv")],
        [("task-drv", FULL, "th-drv", "Drive one")])
code, out, err = w("close", "--yes")
rec, md = w.archived()
print(f"close --yes -> exit {code}; cost_usd={rec['cost_usd']}; outside_unknown={rec['cost_receipt'].get('outside_unknown')!r}")
