from probe_matrix import *

out: list[str] = []
r = Rig("l", out)
cr = paused(r)
folder = next((r.changes / "6-trash").iterdir())
for when in ("before close",):
    pass
r.where(NOW).unlink()
def root(tag):
    f = r.changes / "STATUS.json"
    if f.is_file():
        for n, ln in enumerate(f.read_text("utf-8").splitlines(), 1):
            if Path.home().name in ln:
                r.say(f"{tag}: root STATUS.json:{n}: {ln.strip()[:200]}")
    else:
        r.say(f"{tag}: no root STATUS.json")
def hits(tag):
    root(tag)
    d = next((r.changes / "6-trash").iterdir())
    for name in ("STATUS.md", "STATUS.json"):
        for n, ln in enumerate((d / name).read_text("utf-8").splitlines(), 1):
            if Path.home().name in ln:
                r.say(f"{tag}: {name}:{n}: {ln.strip()[:260]}")
hits("paused batch, before any close")
r.run("close", "--stopped", NOW, "--unpriced", "--yes", show=False, ok=True)
hits("after the forced close")
for f in r.changes.rglob("*"):
    if f.is_file():
        t = f.read_text("utf-8", "replace")
        for s in (NOW, CHIEF, ".jsonl"):
            if s in t:
                r.say(f"{f.relative_to(r.changes).as_posix()} holds {s}")
print("\n".join(out))
r.remove()
