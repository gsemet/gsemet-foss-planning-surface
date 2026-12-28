"""C9, C10: okfreq import / config-merge SOURCE and in-file FILE that cannot be read."""

from lib import HERE, changed, fresh, put, run, snap, tb

seed = HERE / "seed-req"
P = "proj/.agents/requirements/"
good = (seed / (P + "config.yml")).read_bytes()
FAULTS = {
    "clean": good,
    "syntax": good + b"\nwhen: [\n",
    "latin1": good + b"\n# caf\xe9\n",
    "utf16": good.decode().encode("utf-16"),
    "date": good + b"\nwhen: 2026-13-45\n",
    "time": good + b"\nwhen: 2026-01-01T25:00:00\n",
}


def show(label, work, *argv):
    for side in ("head", "base"):
        before = snap(work)
        code, out, err = run(side, work, "okfreq", *argv)
        errs = [ln for ln in err.splitlines() if ln.startswith("Error:")]
        print(f"  {label:20} {side} x{code} tb={tb(out, err)} Error-lines={len(errs)} stdout={'yes' if out else 'empty'}"
              f" written={[c.removeprefix(P) for c in changed(before, snap(work))]}")
        if side == "head" and errs:
            print("      " + errs[0].replace(str(work), "<w>")[:300])


for command in ("import", "config-merge"):
    for fault, data in FAULTS.items():
        work = fresh("src", seed)
        put(work / "other.yml", data)
        show(f"{command} {fault}", work, command, "other.yml", "--path", "proj")

req = (seed / (P + "tiers/swrs/SwRS-default-001.md")).read_bytes()
for fault, data in (("clean", req), ("latin1", req + b"\ncaf\xe9\n"),
                    ("utf16", req.decode().encode("utf-16")),
                    ("date", req.replace(b"\n---\n", b"\nwhen: 2026-13-45\n---\n", 1))):
    work = fresh("src", seed)
    put(work / "req.md", data)
    show(f"in-file {fault}", work, "in-file", "req.md")
