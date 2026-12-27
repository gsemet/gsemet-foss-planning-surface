"""Second pass at dbe32e4: the probes of h.py, with C4 compared to the new base 8a57c23."""

import h


def compare(project, label):
    head = h.snapshot(project, "-")
    base = h.snapshot(project, h.BASE)
    differ = sorted(k for k in set(head) | set(base) if k != "r.schema.json" and head.get(k) != base.get(k))
    h.say(f"{label} vs 8a57c23: published JSON Schema differs (excluded by C4):",
          head.get("r.schema.json") != base.get("r.schema.json"))
    h.say(f"{label} vs 8a57c23: {len(head)} outputs head, {len(base)} base, differing: {differ}")
    h.check(f"C4 {label}: identical to 8a57c23", not differ, differ)
    h.say(f"{label} head exit lines:", [v.splitlines()[0] for k, v in head.items() if k.startswith("cli ")])


h.compare = compare

for fn in (h.c1, h.c2, h.c3, h.c4, h.c5, h.c6, h.c7, h.c8, h.c10, h.c11):
    try:
        fn()
    except Exception as exc:  # report and go on
        import traceback

        h.say(traceback.format_exc())
        h.FAILS.append(f"{fn.__name__} crashed: {exc}")
h.say("\nFAILS:", len(h.FAILS))
for item in h.FAILS:
    h.say(" -", item)
