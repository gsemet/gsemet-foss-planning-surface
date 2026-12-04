"""Evidence 3: where --unpriced is refused, and what it does not pass."""

import json

from w import CHIEF, TID, World, msg

FULL = f"mcp:{TID}"


def head_line(w, text):
    return w.clean(text.splitlines()[0]) if text else ""


def refused_flag(w, label):
    before, bdirs = w.snapshot(), w.dirs()
    for args in (("close", "--unpriced"), ("close", "--unpriced", "--yes")):
        code, out, err = w(*args)
        print(f"[{label}] {' '.join(args)} -> exit {code}: {head_line(w, err or out)}")
    print(f"[{label}] files unchanged={w.snapshot() == before}, folders unchanged={w.dirs() == bdirs}")


def then_close(w, label):
    code, out, err = w("close", "--yes")
    rec, md = w.archived()
    print(f"[{label}] close --yes -> exit {code}; cost_usd={rec and rec['cost_usd']}; "
          f"closed_unpriced in record: {bool(rec) and 'closed_unpriced' in rec}; "
          f"'unknown, on the user' in md: {bool(md) and 'unknown, on the user' in md}")
    print("   ", [w.clean(x) for x in out.splitlines() if x.startswith(("Total", "Spent"))])


def t3(name, threads=None, tasks=(), steer_model="claude-sonnet-5-5", agent=None):
    w = World("head", name, host="t3code")
    w.open("T3 one", "T3 two", steer=FULL, T3CODE_THREAD_ID=CHIEF)
    if agent:
        w.ok("agents", "set", w.ids[0], agent, "--epoch", 1)
    w.transcript("uuid-steer", 5, model=steer_model)
    w.transcript("uuid-chief", 1)
    w.store(threads or [(FULL, "claudeAgent", "uuid-steer"), (CHIEF, "claudeAgent", "uuid-chief")], tasks)
    w.merged([0.5, None])
    return w


print("--- priced batch (T3 Code)")
w = t3("f-priced")
refused_flag(w, "priced")
then_close(w, "priced")

print("\n--- floor: a Driver's thread that cannot be read")
w = t3("f-floor", tasks=[("task-tied", FULL, "thread-gone", "Drive T3 one")])
code, out, err = w("cost")
print([w.clean(x) for x in out.splitlines()[:4]])
refused_flag(w, "floor-driver")
then_close(w, "floor-driver")

print("\n--- floor: calls of a model with no price (T3 Code)")
w = t3("f-floor2")
(w.cp / "p" / "uuid-steer.jsonl").write_text(
    msg("a", ended=True) + msg("b", model="mystery-model", ended=True), encoding="utf-8"
)
refused_flag(w, "floor-model")
then_close(w, "floor-model")

print("\n--- never steered (empty batch, no session)")
w = World("head", "f-never")
w.ok("open", "--default-branch", "main", "--mode", "parallel", CLAUDE_CODE_SESSION_ID="uuid-chief")
w.env["CHANTIER_BATCH"] = w.record()["id"]
w.transcript("uuid-chief", 1)
refused_flag(w, "never-steered")
then_close(w, "never-steered")


def cc(name, steer_ended=True, steer_file=True, agent_state=None, bare=False):
    """Claude Code, one merged CR, no priced call anywhere in the steering (unpriceable)."""
    w = World("head", name)
    w.open("Held", steer="uuid-fore")
    if agent_state:
        w.ok("agents", "set", w.ids[0], "agent-drv", "--epoch", 1)
        sub = w.cp / "p" / "uuid-fore" / "subagents"
        sub.mkdir(parents=True)
        (sub / "agent-drv.jsonl").write_text(msg("d0", ended=agent_state == "ended"), encoding="utf-8")
    # an unpriceable batch: the steering transcript has no priced call
    last = {"role": "assistant", "stop_reason": "end_turn", "content": [{"type": "text"}], "id": "z",
            "model": "<synthetic>"}
    if steer_file:
        (w.cp / "p" / "uuid-fore.jsonl").write_text(
            json.dumps({"type": "assistant", "message": last}) + "\n", encoding="utf-8")
    w.merged([None])
    d = w.record()
    if agent_state:
        d["crs"][0]["agent"] = "agent-drv"
        w.write(crs=d["crs"])
    return w


print("\n--- Claude Code, unpriceable, a held agent's transcript still running")
w = cc("f-run", agent_state="running")
before = w.snapshot()
for args in (("close",), ("close", "--unpriced"), ("close", "--unpriced", "--yes")):
    code, out, err = w(*args)
    print(f"[running] {' '.join(args)} -> exit {code}: {w.clean(err)[:330]}")
print("[running] files unchanged:", w.snapshot() == before)
for args in (("close", "--stopped", "agent-drv", "--yes"),
             ("close", "--stopped", "agent-drv", "--unpriced"),
             ("close", "--stopped", "agent-drv", "--unpriced", "--yes")):
    code, out, err = w(*args)
    print(f"[running] {' '.join(args)} -> exit {code}: {head_line(w, err or out)}"
          + (f" ... last: {w.clean(out.splitlines()[-1])}" if out else ""))
rec, md = w.archived()
if rec:
    print("[running] closed_unpriced:", rec.get("closed_unpriced"))
    print("[running] stopped_agents transcript recorded as:",
          [w.clean(s.get("transcript")) for s in rec.get("stopped_agents", [])])

print("\n--- stack agent recorded, unpriceable")
w = cc("f-stack")
w.write(stack_agent="agent-stack-made-up")
refused_flag(w, "stack-agent")

print("\n--- batch not paused")
w = cc("f-notpaused")
w.write(status="running")
refused_flag(w, "not-paused")

print("\n--- a CR still held (2-actives)")
w = World("head", "f-held")
w.open("Held", seat=False)
refused_flag(w, "held")

print("\n--- Claude Code: current Foreman's transcript file gone (Known gap 1)")
w = cc("f-curgone", steer_file=False)
for args in (("close",), ("close", "--yes"), ("close", "--unpriced", "--yes")):
    code, out, err = w(*args)
    print(f"[current-gone] {' '.join(args)} -> exit {code}: {w.clean(err)[:300]}")
