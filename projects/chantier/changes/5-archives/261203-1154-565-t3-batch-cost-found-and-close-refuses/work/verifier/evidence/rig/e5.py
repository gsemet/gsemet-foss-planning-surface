"""Evidence 5 (archived pages), the direct batch's gone transcript, and the Known gaps."""

import json
import re

from w import CHIEF, TID, World, msg

FULL = f"mcp:{TID}"


def pages_world(side, name, model="claude-sonnet-5-5", extra_unpriced=False):
    """T3 batch of 3 CRs: figures come from the CLI's own `status --refresh` (a real
    heartbeat figure), one CR with none."""
    w = World(side, name, host="t3code")
    w.open("T3 one", "T3 two", "T3 three", steer=FULL, T3CODE_THREAD_ID=CHIEF)
    w.ok("agents", "set", w.ids[0], "task-one", "--epoch", 1)
    w.ok("agents", "set", w.ids[1], "task-two", "--epoch", 1)
    w.transcript("uuid-steer", 5)
    w.transcript("uuid-chief", 1)
    w.transcript("uuid-one", 3)
    (w.cp / "p" / "uuid-two.jsonl").write_text(
        msg("t1", ended=True) + msg("t2", model="mystery-model", ended=True), encoding="utf-8")
    threads = [(FULL, "claudeAgent", "uuid-steer"), (CHIEF, "claudeAgent", "uuid-chief"),
               ("th-one", "claudeAgent", "uuid-one"), ("th-two", "claudeAgent", "uuid-two")]
    tasks = [("task-one", FULL, "th-one", "Drive one"), ("task-two", FULL, "th-two", "Drive two")]
    w.store(threads, tasks)
    code, out, err = w("status", "--refresh")
    figs = [(c["id"], c.get("cost_usd"), c.get("cost_unpriced")) for c in w.record()["crs"]]
    print(f"[{side}] status --refresh -> exit {code}; recorded figures: {figs}")
    d = w.record()
    for c in d["crs"]:
        c["agent"] = None
        c["lease"] = None
    w.write(crs=d["crs"])
    w.merged(["keep", "keep", "keep"])
    w.threads = threads
    return w


def dump(w, label):
    for name, (md, js) in w.pages().items():
        cost = md.split("## Cost")[1].strip() if "## Cost" in md else "(no cost section)"
        print(f"[{label}] {name}: final_cost={js.get('final_cost')} "
              f"final_cost_unknown={js.get('final_cost_unknown', '<absent>')} cost_usd={js.get('cost_usd')}")
        print(f"        STATUS.md Cost: {cost}")


def normal(text, w):
    text = re.sub(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", "<time>", text)
    text = re.sub(r"\b\d\d:\d\d(:\d\d)?\b", "<hm>", text)
    for p in (str(w.root), w.root.as_posix(), json.dumps(str(w.root))[1:-1]):
        text = text.replace(p, "<world>")
    for p in (str(w.env["CHANTIER_PLUGIN_ROOT"]), w.env["CHANTIER_PLUGIN_ROOT"].replace("\\", "/")):
        text = text.replace(p, "<plugin>")
    return text


print("===== head: unpriced close (steering thread gone after the figures were recorded)")
w = pages_world("head", "g-unpriced")
w.store(w.threads[1:], ())
code, out, err = w("close", "--unpriced", "--yes")
print(f"close --unpriced --yes -> exit {code} {w.clean(err)}")
dump(w, "unpriced")

print("\n===== priced close, base and head")
got = {}
for side in ("base", "head"):
    w = pages_world(side, "g-priced")
    code, out, err = w("close", "--yes")
    print(f"[{side}] close --yes -> exit {code} {w.clean(err)}")
    dump(w, side)
    got[side] = {re.sub(r"^\d{6}-\d{4}-", "", n): (normal(m, w), normal(json.dumps(j, sort_keys=True), w)) for n, (m, j) in w.pages().items()}
    rec, md = w.archived()
    got[side]["record-keys"] = sorted(rec)
    got[side]["record-md"] = normal(md, w)
print("priced close, base == head (times masked): pages",
      {n: got["base"][n] == got["head"][n] for n in got["base"] if not n.startswith("record")},
      "record keys", got["base"]["record-keys"] == got["head"]["record-keys"],
      "batch-01.md", got["base"]["record-md"] == got["head"]["record-md"])

print("\n===== base: unreadable steering thread, `close --yes` (the page the CR changes)")
w = pages_world("base", "g-baseunk")
w.store(w.threads[1:], ())
code, out, err = w("close", "--yes")
print(f"[base] close --yes -> exit {code}")
dump(w, "base-unknown")


# --- direct batch whose recorded steering transcript is gone
print("\n===== direct batch, recorded steering transcript gone (record edited by hand)")
for side in ("base", "head"):
    w = World(side, "g-direct")
    w.open("Held", seat=False, extra=("--direct", "--mode", "series"), CLAUDE_CODE_SESSION_ID="uuid-direct")
    w.write(foreman_transcripts=["uuid-direct"])
    w.merged([None])
    for args in (("close", "--yes"), ("close", "--unpriced", "--yes")):
        code, out, err = w(*args)
        print(f"[{side}] {' '.join(args)} -> exit {code}: {w.clean((err or out.splitlines()[-1]).splitlines()[0])[:230]}")
    rec, md = w.archived()
    if rec:
        raw = json.dumps(rec) + md
        print(f"[{side}]   cost_cause={rec['cost_cause']!r}; 'uuid-direct' in record or md: {'uuid-direct' in raw}; "
              f"projects folder in them: {'cp' + chr(92) * 2 in raw}")


# --- Known gap: priced close, Chief of Staff session unreadable
print("\n===== Known gap: priced close whose Chief of Staff transcript is gone")
for side in ("base", "head"):
    w = World(side, "g-chief")
    w.open("Held", seat=False, CLAUDE_CODE_SESSION_ID="uuid-chief")
    w.transcript("uuid-fore", 2)
    w.write(foreman_transcripts=["uuid-fore"], foreman_claims=[])
    w.merged([None])
    code, out, err = w("close", "--yes")
    rec, md = w.archived()
    why = rec["cost_receipt"].get("outside_unknown")
    line = next(x for x in md.splitlines() if "whole session" in x)
    print(f"[{side}] close --yes -> exit {code}; cost_usd={rec['cost_usd']}")
    print(f"[{side}]   receipt outside_unknown={w.clean(why)}")
    print(f"[{side}]   md: {w.clean(line)}")


# --- Known gaps: subagent meta.json not an object; "a Explore"
def sub_world(side, name, meta):
    w = World(side, name)
    w.open("Held", seat=False, CLAUDE_CODE_SESSION_ID="uuid-chief")
    w.transcript("uuid-chief", 1)
    w.transcript("uuid-fore", 2)
    sub = w.cp / "p" / "uuid-fore" / "subagents"
    sub.mkdir(parents=True)
    (sub / "agent-x1.jsonl").write_text("{broken\n", "utf-8")
    (sub / "agent-x1.meta.json").write_text(meta, "utf-8")
    w.write(foreman_transcripts=["uuid-fore"], foreman_claims=[])
    w.merged([None])
    return w


for label, meta in (("meta is a list", "[1]"), ("agent type Explore", '{"agentType": "Explore"}')):
    for side in ("base", "head"):
        print(f"\n===== Known gap: {label} [{side}]")
        w = sub_world(side, f"g-meta{len(meta)}", meta)
        code, out, err = w("close", "--yes")
        lines = w.clean(err).splitlines()
        print(f"close --yes -> exit {code}: " + (lines[-1] if "Traceback" in err else " ".join(lines)[:220]))
        code, out, err = w("close", "--unpriced")
        lines = w.clean(err).splitlines()
        spent = [x for x in out.splitlines() if x.startswith("Spent")]
        print(f"close --unpriced -> exit {code}: " + (str(spent) if spent else (lines[-1] if lines else "")))
