"""C8: what move, purge and retire do to the bytes of a log.md that cannot be read."""

import difflib

from lib import HERE, changed, fresh, run, snap, tb

P = "proj/.agents/requirements/"
BETA, GAMMA = "SwRS-default-001", "SwRS-default-002"


def diff(a, b):
    return [ln for ln in difflib.ndiff(a.split(b"\n").__repr__().split(", "),
                                       b.split(b"\n").__repr__().split(", ")) if ln[:1] in "+-"]


def one(case, label, *steps):
    for side in ("head", "base"):
        work = fresh("lb", HERE / "b" / f"rtpl-{case}")
        log = work / (P + "tiers/log.md")
        for step in steps[:-1]:
            assert run(side, work, "okfreq", *step)[0] == 0, step
        before, data = snap(work), log.read_bytes()
        code, out, err = run(side, work, "okfreq", *steps[-1])
        after = log.read_bytes()
        kept = all(ln in after.split(b"\n") for ln in data.split(b"\n"))
        print(f"{case:13} {label:8} {side} x{code} tb={tb(out, err)} log-changed={after != data}"
              f" every-old-line-kept={kept} bad-byte-kept={b'caf' + bytes([0xe9]) in after}"
              f" written={[c.removeprefix(P) for c in changed(before, snap(work))]}")
        if after != data:
            print("      " + " ".join(diff(data, after))[:300])


MOVE = ["move", GAMMA, "--scope", "other", "--path", "proj", "--yes"]
PURGE = ["purge", "--path", "proj", "--yes"]
for case in ("log-latin1", "log-utf16", "log-date"):
    one(case, "move", MOVE)
    one(case, "retire", ["retire", GAMMA, "--path", "proj", "--yes"])
# purge needs something to delete: supersede beta by gamma first (that step reads no log)
for case in ("log-latin1", "log-utf16"):
    one(case, "purge", ["supersede", BETA, GAMMA, "--path", "proj", "--yes"], PURGE)
