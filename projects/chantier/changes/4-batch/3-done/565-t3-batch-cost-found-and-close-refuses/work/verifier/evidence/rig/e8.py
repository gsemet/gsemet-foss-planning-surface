"""Real flow: the batch paused by the CLI (so the pause summary holds the raw pricing error),
then closed with --unpriced --yes. Does anything private reach what is archived?"""
import json

from w import World

LAST = {"role": "assistant", "stop_reason": "end_turn", "content": [{"type": "text"}], "id": "z",
        "model": "<synthetic>"}
NEEDLES = ["uuid-", Path.home().name, ".jsonl\"", "\cp\\", "/cp/", "cp\\\\"]

for host_case, kind in (("claude", "no-priced-call"), ("claude", "gone"), ("claude", "none-recorded")):
    for side in ("base", "head"):
        w = World(side, f"h-{kind}")
        w.open("Held", seat=True, steer=None if kind == "none-recorded" else "uuid-fore")
        if kind == "no-priced-call":
            (w.cp / "p" / "uuid-fore.jsonl").write_text(
                json.dumps({"type": "assistant", "message": LAST}) + "\n", encoding="utf-8")
        w.env["CHANTIER_BATCH"] = w.record()["id"]
        code, out, err = w.drop_all()
        summary = w.record().get("summary")
        spent = [x for x in (summary or []) if x.startswith("Spent")]
        print(f"[{side}] {kind}: pause -> exit {code}; recorded batch.json summary: {w.clean(spent)[:200]}")
        args = ("close", "--yes") if side == "base" else ("close", "--unpriced", "--yes")
        code, out, err = w(*args)
        print(f"[{side}]   {' '.join(args)} -> exit {code}: {w.clean((err or out).splitlines()[0])[:160]}")
        base = w.changes / "5-archives"
        hits = {}
        n = 0
        for f in base.rglob("*"):
            if f.is_file():
                n += 1
                t = f.read_text("utf-8")
                found = [w.clean(x) for x in NEEDLES + [str(w.root), w.root.as_posix()] if x in t]
                if found:
                    hits[f.relative_to(base).as_posix()[-45:]] = found
        print(f"[{side}]   archived files scanned: {n}; with private strings: {hits}")
