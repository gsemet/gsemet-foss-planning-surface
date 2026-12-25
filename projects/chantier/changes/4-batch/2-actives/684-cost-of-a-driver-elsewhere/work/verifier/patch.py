from pathlib import Path

p = Path(__file__).with_name("flow.py")
s = p.read_text("utf-8")

def sub(old, new, count=1):
    global s
    assert s.count(old) >= 1, old
    s = s.replace(old, new, count)

sub('    sw.chantier("init")\n', '    sw.chantier("init")\n    sw.sync_gates()\n')
sub('"claude-haiku-4-5"', '"claude-haiku-5-5"')
sub('[("thread-steer", "claudeAgent", "uuid-steer"), ',
    '[("thread-steer", "claudeAgent", "uuid-steer"), ("thread-mac", "claudeAgent", "uuid-not-here"),\n           ')
sub('m("cost", "--by", "driver", show=r".")', 'm("cost", "--explain", show=r"^Driver|^CR-102|Orchestr")')
start = s.index('        for cr in (H, M, X, N, GONE, JUNK, LOCK, CODEX, BIG):\n')
end = s.index('        archives = sorted(')
s = s[:start] + '''        for x in sw.batch().get("driver_figures", []):
            if x["cr"] == X:
                say(f"    X figures: machine={x['machine']} received={x['received']}")
        events = (sw.state / "4-batch" / "events.jsonl").read_text("utf-8").splitlines()
        for e in map(json.loads, events):
            if e.get("cr") == X and e["kind"] == "handback":
                say("    X handback event:", json.dumps(e)[:200])
        _, merged = rs.merge_pr(sw, pr)
        sw.sh("git", "fetch", "--quiet", "origin", cwd=sw.work)
        for cr in (H, M, X, N, GONE, JUNK, LOCK, CODEX, BIG):
            m("agents", "set", cr, "-", "--epoch", 1, quiet=True)
        m("order", "merged", M, "--epoch", 1, show=r".")
        for cr in (H, X, N, GONE, JUNK, LOCK, CODEX, BIG, QUEUED):
            m("order", "drop", cr, "--note", "P1", "--epoch", 1, show=r"paused|pause|refused")
        say("batch status now:", sw.batch().get("status"),
            "| CR statuses:", sorted({c["status"] for c in sw.batch()["crs"]}))
        if sw.batch().get("status") != "paused":
            m("pause", "--epoch", 1, show=r".")
        say("batch status now:", sw.batch().get("status"))
        cost(M, X, N, label="(batch ended, before close)")
        m("close", "--yes", show=r".")
''' + s[end:]
p.write_text(s, "utf-8")
