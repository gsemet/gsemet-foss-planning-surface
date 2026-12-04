"""Evidence 2 (refusal) and 3 (flag) on T3 Code."""

import sqlite3

from w import CHIEF, TID, World, show

FULL = f"mcp:{TID}"
THREADS = [
    (FULL, "claudeAgent", "uuid-steer"),
    (CHIEF, "claudeAgent", "uuid-chief"),
]


def world(side, name, record_id=FULL):
    w = World(side, name, host="t3code")
    w.open("T3 one", "T3 two", steer=record_id, T3CODE_THREAD_ID=CHIEF)
    w.transcript("uuid-steer", 5)
    w.transcript("uuid-chief", 1)
    w.store(THREADS)
    w.merged([0.5, None])  # two CRs in 3-done, one with a recorded figure; batch paused
    return w


LOCKS = []


def gone(w):
    w.store(THREADS[1:])


def provider(w):
    w.store([(FULL, "codex", "native-x"), THREADS[1]])


def no_store(w):
    for f in w.t3.iterdir():
        f.unlink()


def not_as_read(w):
    w.store(THREADS, drop="payload_json")


def transcript_gone(w):
    (w.cp / "p" / "uuid-steer.jsonl").unlink()


def locked(w):
    path = next(p for p in w.t3.iterdir() if p.is_file())
    db = sqlite3.connect(path, isolation_level=None)
    db.execute("BEGIN EXCLUSIVE")
    LOCKS.append(db)


def replaced(w):
    d = w.record()
    w.write(
        foreman_transcripts=["mcp:old-foreman-made-up", FULL],
        foreman_claims=[
            {"transcript": "mcp:old-foreman-made-up", "since": d["created"]},
            {"transcript": FULL, "since": "2999-01-01T00:00:00Z"},
        ],
    )


CASES = [
    ("thread-gone", gone),
    ("provider", provider),
    ("store-missing", no_store),
    ("not-as-read", not_as_read),
    ("transcript-gone", transcript_gone),
    ("locked", locked),
    ("replaced-foreman", replaced),
]

for i, (name, change) in enumerate(CASES):
    print(f"\n########## case: {name}")
    b = world("base", name)
    change(b)
    code, out, err = b("close", "--yes")
    rec, _ = b.archived()
    print(
        f"[base] close --yes -> exit {code}; closed={rec is not None}"
        + (f"; cost_usd={rec['cost_usd']} cost_cause={rec.get('cost_cause')!r}" if rec else "")
        + (f"; err={b.clean(err)}" if err else "")
    )
    h = world("head", name)
    change(h)
    before, bdirs = h.snapshot(), h.dirs()
    for args in (("close",), ("close", "--yes")):
        code, out, err = h(*args)
        if i < 2:
            show(h, *args)
            code, out, err = h(*args)
        else:
            print(f"[head] {' '.join(args)} -> exit {code}: {h.clean(err.splitlines()[0])}")
    both = "`chantier close --unpriced` shows what goes, then `chantier close --unpriced --yes`" in err
    print(f"[head] both commands in the refusal: {both}; 'run `chantier close` again': "
          f"{'run `chantier close` again' in err}; 'Nothing was deleted': {'Nothing was deleted' in err}")
    print(f"[head] after close and close --yes: files unchanged={h.snapshot() == before} "
          f"({len(before)} files), folders unchanged={h.dirs() == bdirs}")
    code, out, err = h("close", "--unpriced")
    spent = [x for x in out.splitlines() if x.startswith("Spent:")]
    print(f"[head] close --unpriced -> exit {code}; {h.clean(spent)}; last line: {out.splitlines()[-1] if out else err!r}")
    print(f"[head]   files unchanged={h.snapshot() == before}, folders unchanged={h.dirs() == bdirs}")
    code, out, err = h("close", "--unpriced", "--yes")
    rec, md = h.archived()
    print(f"[head] close --unpriced --yes -> exit {code}; last line: {h.clean(out.splitlines()[-1] if out else err)}")
    if rec:
        print(f"[head]   cost_usd={rec['cost_usd']} cost_cause={rec.get('cost_cause')!r}")
        print(f"[head]   closed_unpriced={rec.get('closed_unpriced')}")
        print(f"[head]   cost_receipt.unknown={rec['cost_receipt'].get('unknown')}")
        cost = md.split("## Cost")[1].split("\n## ")[0].strip() if "## Cost" in md else md
        if i < 2:
            print("[head]   batch-01.md first line:", md.splitlines()[0])
            print("[head]   batch-01.md Cost section:\n" + h.clean(cost))
            print("[head]   receipt:", rec["cost_receipt"])
        else:
            print("[head]   line under Cost:", [x for x in cost.splitlines() if "unknown, on the user" in x])
    if name == "locked":
        for db in LOCKS:
            db.rollback()
            db.close()
        LOCKS.clear()

print("\n########## base: the flag does not exist")
b = world("base", "noflag")
show(b, "close", "--unpriced")
print("\n########## head: close --help names the flag")
code, out, err = b("close", "--help")
h = world("head", "help")
code, out, err = h("close", "--help")
print(h.clean(out))
