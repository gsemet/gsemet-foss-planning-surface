"""Evidence 1: the T3 Code lookup."""

from w import CHIEF, TID, World, show


def t3(side, name, record_id, store_id, extra_threads=(), task_parent=None):
    w = World(side, name, host="t3code")
    w.open("T3 one", "T3 two", steer=record_id, T3CODE_THREAD_ID=CHIEF)
    w.ok("agents", "set", w.ids[0], "task-tied", "--epoch", 1)
    r = w.record()
    print(f"  record: host={r['host']} chief={r['chief_transcripts']} foreman={r['foreman_transcripts']}")
    for s, n in (("uuid-steer", 5), ("uuid-chief", 1), ("uuid-tied", 3), ("uuid-untied", 2),
                 ("uuid-other", 11)):
        w.transcript(s, n, ended=False)
    threads = [
        (store_id, "claudeAgent", "uuid-steer"),
        (CHIEF, "claudeAgent", "uuid-chief"),
        ("thread-tied", "claudeAgent", "uuid-tied"),
        ("thread-untied", "claudeAgent", "uuid-untied"),
        *extra_threads,
    ]
    parent = task_parent or store_id
    w.store(threads, [("task-tied", parent, "thread-tied", "Drive T3 one"),
                      ("task-untied", parent, "thread-untied", "Drive T3 two")])
    return w


FULL = f"mcp:{TID}"
for side in ("base", "head"):
    print(f"\n===== {side}: full id recorded, `mcp:` stored")
    w = t3(side, "l-full", FULL, FULL)
    show(w, "cost")
    print(f"\n===== {side}: BARE id recorded, `mcp:` stored (the run 7 case)")
    w = t3(side, "l-bare", TID, FULL)
    show(w, "cost")
    show(w, "status", "--refresh", head=4)
    print("  record spent_usd:", w.record().get("spent_usd"),
          " foreman_transcripts unchanged:", w.record()["foreman_transcripts"])

for name, stored in (
    ("launch", f"mcp:launch:{TID}"),
    ("import", f"import:claudeAgent:{TID}"),
    ("acp", f"acp:{TID}"),
    ("suffix", f"mcp:{TID}-2"),
    ("tail", f"{TID}-2"),
    ("front", f"x{TID}"),
    ("upper", f"MCP:{TID}"),
):
    print(f"\n===== head: bare id recorded, stored only as {stored!r}")
    w = t3("head", f"l-{name}", TID, stored)
    show(w, "cost", head=3)

print("\n===== head: exact thread id wins over mcp: (exact has 11 calls, mcp: has 5)")
w = t3("head", "l-exact", TID, FULL, extra_threads=[(TID, "claudeAgent", "uuid-other")], task_parent="none")
show(w, "cost", head=8)
print("\n===== head: Claude session uuid wins over mcp: (session thread has the 11-call session)")
w = World("head", "l-sess", host="t3code")
w.open("T3 one", steer=TID, T3CODE_THREAD_ID=CHIEF)
w.transcript(TID, 11, ended=False)
w.transcript("uuid-steer", 5, ended=False)
w.transcript("uuid-chief", 1, ended=False)
w.store([(FULL, "claudeAgent", "uuid-steer"), ("other-thread", "claudeAgent", TID),
         (CHIEF, "claudeAgent", "uuid-chief")])
show(w, "cost", head=8)

print("\n===== head: an id already `mcp:`-prefixed, only `mcp:mcp:` stored")
w = t3("head", "l-double", FULL, f"mcp:{FULL}")
show(w, "cost", head=3)
print("\n===== head: recorded `mcp:<id>`, only bare `<id>` stored (no stripping)")
w = t3("head", "l-strip", FULL, TID)
show(w, "cost", head=3)

for side in ("base", "head"):
    print(f"\n===== {side}: BARE id, whole path to close (pause, then close --yes)")
    w = t3(side, "l-close", TID, FULL)
    w.drop_all()
    show(w, "close", "--yes")
    rec, _ = w.archived()
    if rec:
        print("  archived cost_usd:", rec["cost_usd"], "cost_cause:", rec.get("cost_cause"),
              "closed_unpriced:" , rec.get("closed_unpriced"))

for side in ("base", "head"):
    print(f"\n===== {side}: the Chief of Staff's id recorded bare too")
    w = t3(side, "l-chief", FULL, FULL)
    w.write(chief_transcripts=[CHIEF.removeprefix("mcp:")])
    code, out, err = w("cost")
    print("\n".join("  " + w.clean(x) for x in out.splitlines() if "Chief" in x))
