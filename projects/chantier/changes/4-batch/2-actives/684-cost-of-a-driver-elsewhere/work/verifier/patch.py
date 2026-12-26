from pathlib import Path

p = Path(__file__).with_name("flow.py")
s = p.read_text("utf-8")
start = s.index('        on(mac, "handback", X, "blocked"')
end = s.index('        archives = sorted(')
s = s[:start] + '''        for cr, box in ((X, mac), (N, pc)):
            tree(cr, box)
            on(box, "gate", cr, rs.GATE_NAME, *lease(cr), show=r"gate|pass|fail|error")
            on(box, "handback", cr, "ready", "done", "--no-pr", *lease(cr), show=r"handback|ready")
        cost(X, N, label="(both handed back from a shell with no thread: X older figures, N none)")
        for x in sw.batch().get("driver_figures", []):
            if x["cr"] == X:
                say(f"    X figures: machine={x['machine']} received={x['received']}")
        events = (sw.state / "4-batch" / "events.jsonl").read_text("utf-8").splitlines()
        for e in map(json.loads, events):
            if e.get("cr") in (X, N) and e["kind"] == "handback":
                say("    handback event:", json.dumps(e)[:200])
        _, merged = rs.merge_pr(sw, pr)
        sw.sh("git", "fetch", "--quiet", "origin", cwd=sw.work)
        for cr in (H, M, X, N, GONE, JUNK, LOCK, CODEX, BIG):
            m("agents", "set", cr, "-", "--epoch", 1, quiet=True)
        m("order", "merged", M, "--epoch", 1, show=r".")
        for cr in (H, GONE, JUNK, LOCK, CODEX, BIG, QUEUED):
            m("order", "drop", cr, "--note", "P1", quiet=True)
        for cr in (X, N):
            m("order", "accept", cr, "--note", "keep it", show=r".")
        say("batch status now:", sw.batch().get("status"),
            "| CR statuses:", sorted({c["status"] for c in sw.batch()["crs"]}))
        if sw.batch().get("status") != "paused":
            m("pause", "--epoch", 1, show=r".")
        say("batch status now:", sw.batch().get("status"))
        cost(M, X, N, label="(batch ended, before close)")
        m("close", "--yes", show=r".")
''' + s[end:]
p.write_text(s, "utf-8")
