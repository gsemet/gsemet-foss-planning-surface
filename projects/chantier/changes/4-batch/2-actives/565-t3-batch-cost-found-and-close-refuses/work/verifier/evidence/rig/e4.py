"""Evidence 4: Claude Code (and Copilot) unpriceable batches; nothing private in what is kept."""

import json
import subprocess
import sys

from w import V, World, msg

ENDED_NO_PRICE = json.dumps({"type": "assistant", "message": {
    "id": "z", "model": "<synthetic>", "role": "assistant", "stop_reason": "end_turn",
    "content": [{"type": "text"}]}}) + "\n"
SESSIONS = ["uuid-chief", "uuid-fore", "uuid-gone", "uuid-now", "uuid-direct", "local_foreman_t",
            "cp-sess-made-up", "SECRETHELPER"]


def private(w, text):
    root = str(w.root)
    needles = [str(w.cp), w.cp.as_posix(), json.dumps(str(w.cp))[1:-1], root, w.root.as_posix(),
               json.dumps(root)[1:-1], Path.home().name, ".jsonl\"", *SESSIONS]
    found = [n for n in needles if n in text]
    return [w.clean(f) for f in found]


def cc(side, name, kind):
    w = World(side, name)
    if kind == "no-transcript":
        w.open("Held", "Bare", seat=False, CLAUDE_CODE_SESSION_ID="uuid-chief")
    elif kind == "direct-gone":
        w.open("Held", "Bare", seat=False, extra=("--direct", "--mode", "series"),
               CLAUDE_CODE_SESSION_ID="uuid-direct")
        r = w.record()
        print(f"  (direct record: steering={r['steering']} foreman_transcripts={r['foreman_transcripts']} "
              f"chief={r['chief_transcripts']})")
    elif kind == "direct-recorded-gone":
        w.open("Held", "Bare", seat=False, extra=("--direct", "--mode", "series"),
               CLAUDE_CODE_SESSION_ID="uuid-direct")
    else:
        w.open("Held", "Bare", seat=False, CLAUDE_CODE_SESSION_ID="uuid-chief")
    if kind == "direct-recorded-gone":
        w.open("Held", "Bare", seat=False, extra=("--direct", "--mode", "series"),
               CLAUDE_CODE_SESSION_ID="uuid-direct") if False else None
        code, out, err = w("foreman", "transcript", "uuid-direct", "--epoch", 1,
                           CLAUDE_CODE_SESSION_ID="uuid-direct")
        print(f"  ({side} foreman transcript on a direct batch -> exit {code} {w.clean(err)}; "
              f"record {w.record()['foreman_transcripts']}; its file is never written)")
    else:
        w.transcript("uuid-chief", 1)
    if kind == "replaced-gone":
        w.transcript("uuid-now", 2)
        d = w.record()
        w.write(foreman_transcripts=["uuid-gone", "uuid-now"], foreman_claims=[
            {"transcript": "uuid-gone", "since": d["created"]},
            {"transcript": "uuid-now", "since": "2999-01-01T00:00:00Z"}])
    if kind in ("current-gone",):
        w.write(foreman_transcripts=["uuid-fore"], foreman_claims=[])
    w.merged([0.5, None])
    return w


def run_case(label, make, **env):
    print(f"\n########## {label}")
    b = make("base")
    for args in (("close",), ("close", "--yes")):
        code, out, err = b(*args, **env)
        print(f"[base] {' '.join(args)} -> exit {code}: {b.clean(err or out)[:260]}")
    h = make("head")
    before = h.snapshot()
    for args in (("close",), ("close", "--yes")):
        code, out, err = h(*args, **env)
        print(f"[head] {' '.join(args)} -> exit {code}: {h.clean(err or out)[:600]}")
    print(f"[head] files unchanged after the two refusals: {h.snapshot() == before}")
    code, out, err = h("close", "--unpriced", **env)
    print(f"[head] close --unpriced -> exit {code}; files unchanged: {h.snapshot() == before}")
    print("   ", [h.clean(x) for x in out.splitlines() if x.startswith(("Spent", "Chief"))] or h.clean(err))
    print(f"[head]   private strings in the Spent/Chief lines: "
          f"{private(h, ' '.join(x for x in out.splitlines() if x.startswith(('Spent', 'Chief'))))}")
    code, out, err = h("close", "--unpriced", "--yes", **env)
    rec, md = h.archived()
    print(f"[head] close --unpriced --yes -> exit {code}; last: {h.clean(out.splitlines()[-1] if out else err)}")
    if rec:
        raw = (h.changes / "5-archives" / "batches" / "batch-01.json").read_text("utf-8")
        print(f"[head]   cost_usd={rec['cost_usd']} cost_cause={rec['cost_cause']!r}")
        print(f"[head]   closed_unpriced={rec.get('closed_unpriced')}")
        print(f"[head]   cost_receipt outside_unknown={rec['cost_receipt'].get('outside_unknown')!r}")
        print(f"[head]   private strings in batch-01.json: {private(h, raw)}")
        print(f"[head]   private strings in batch-01.md: {private(h, md)}")
        print(f"[head]   md lines naming the cost: " + str([x for x in md.splitlines() if 'unknown' in x or 'final cost' in x]))


for kind in ("no-transcript", "replaced-gone", "direct-gone", "direct-recorded-gone"):
    run_case(f"Claude Code: {kind}", lambda s, k=kind: cc(s, f"c-{k}", k))


def corrupt(side, name, where):
    w = World(side, name)
    w.open("Held", "Bare", seat=False, CLAUDE_CODE_SESSION_ID="uuid-chief")
    w.write(foreman_transcripts=["uuid-fore"], foreman_claims=[])
    good = msg("g1", ended=True)
    w.transcript("uuid-chief", 1)
    if where == "foreman-corrupt":
        w.transcript("uuid-fore", 0, raw="this is C:/secret/uuid-fore not json\n" + good)
    if where == "chief-gone-too":
        w.transcript("uuid-fore", 0, raw=ENDED_NO_PRICE)
        (w.cp / "p" / "uuid-chief.jsonl").unlink()
    if where == "chief-corrupt-too":
        w.transcript("uuid-fore", 0, raw=ENDED_NO_PRICE)
        w.transcript("uuid-chief", 0, raw="{broken\n")
    if where == "bad-yaml":
        w.transcript("uuid-fore", 0, raw=ENDED_NO_PRICE)
        (w.repo / "chantier.yaml").write_text("prices:\n  mystery-model:\n    input: 1\n", "utf-8")
    w.merged([0.5, None])
    return w


for where in ("foreman-corrupt", "chief-gone-too", "chief-corrupt-too", "bad-yaml"):
    run_case(f"Claude Code: {where}", lambda s, k=where: corrupt(s, f"d-{k}", k))


def copilot(side, name):
    w = World(side, name, host="copilot")
    w.open("Held", "Bare", seat=False, COPILOT_AGENT_SESSION_ID="uuid-chief")
    w.write(foreman_transcripts=["cp-sess-made-up"], foreman_claims=[])
    w.merged([0.5, None])
    w.write(heartbeat=None)
    return w


for label, body in (
    ("helper-fails", "import sys; sys.stderr.write('SECRETHELPER C:/Users/x/f cp-sess-made-up'); sys.exit(3)"),
    ("helper-garbage", "print('SECRETHELPER cp-sess-made-up')"),
    ("call-no-price", "print('{\"model\": \"SECRETHELPER\"}')"),
    ("no-call", "pass"),
):
    script = V / "w" / f"usage-{label}.py"
    script.parent.mkdir(exist_ok=True)
    script.write_text(body, "utf-8")
    env = {"CHANTIER_SESSION_USAGE": subprocess.list2cmdline([sys.executable, str(script)])}
    run_case(f"Copilot: {label}", lambda s, k=label: copilot(s, f"p-{k}"), **env)
