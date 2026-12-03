"""What holds the pricing error's own text (a full transcript path) after the CLI's own `pause`
and `status --refresh` on a batch that cannot be priced, before any close."""
import json

from w import World

LAST = {"role": "assistant", "stop_reason": "end_turn", "content": [{"type": "text"}], "id": "z",
        "model": "<synthetic>"}


def world(side, name):
    w = World(side, name)
    w.open("Held", steer="uuid-fore")
    (w.cp / "p" / "uuid-fore.jsonl").write_text(
        json.dumps({"type": "assistant", "message": LAST}) + "\n", encoding="utf-8")
    return w


def holders(w):
    forms = (str(w.cp), w.cp.as_posix(), json.dumps(str(w.cp))[1:-1])
    return sorted(f.relative_to(w.changes).as_posix() for f in w.changes.rglob("*")
                  if f.is_file() and any(x in f.read_text("utf-8", "replace") for x in forms))


for side in ("base", "head") if __name__ == "__main__" else ():
    w = world(side, "i-pause")
    code, out, err = w.drop_all()
    print(f"[{side}] pause -> exit {code}; planning files holding the transcript's full path: {holders(w)}")
    print(f"[{side}]   batch.json summary[0]: {w.clean(w.record()['summary'][0])}")
    w2 = world(side, "i-refresh")
    code, out, err = w2("status", "--refresh")
    print(f"[{side}] status --refresh -> exit {code}; files holding it: {holders(w2)}; "
          f"summary: {w2.clean(w2.record().get('summary'))[:220]}")
    line = [x for x in (out + err).splitlines() if "uuid-fore" in x]
    print(f"[{side}]   printed: {[w2.clean(x)[:200] for x in line[:2]]}")
