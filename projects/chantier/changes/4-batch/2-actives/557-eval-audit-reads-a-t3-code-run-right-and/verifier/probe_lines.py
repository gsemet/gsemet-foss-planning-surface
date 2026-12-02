"""Verifier probe: runs one dry-run case of the head's evals/kit and echoes the audit lines it reads."""
import sys
kit = sys.argv[1]
sys.path.insert(0, kit)
import dry_run  # noqa: E402

KEEP = ("[J5]", "[J14]", "[J1]", "name no agent", "Not audited", "are found through", "found check", "in T3 Code's store")


def echo(tag, text):
    for line in text.splitlines():
        if any(k in line for k in KEEP) and (line.startswith("- ") or "name no agent" in line or "Not audited" in line):
            print(f"  [{tag}] {line}", flush=True)


orig_in, orig_t3 = dry_run.audit_in_process, dry_run.audit_t3_process
n = {"i": 0, "t": 0}


def wrap_in(world):
    code, text = orig_in(world)
    n["i"] += 1
    print(f"-- audit_in_process call {n['i']} exit {code}", flush=True)
    echo("audit", text)
    return code, text


def wrap_t3(world, *a, **k):
    r = orig_t3(world, *a, **k)
    n["t"] += 1
    print(f"-- audit_t3_process call {n['t']} exit {r[0]}", flush=True)
    echo("audit", r[1] + r[2] if len(r) == 3 else r[1])
    return r


orig_doc = dry_run.audit_documented
def wrap_doc(world):
    code, text = orig_doc(world)
    print(f"-- audit_documented exit {code}; first line: {text.splitlines()[0]}", flush=True)
    echo("audit", text)
    print("   'name no agent' in text:", "name no agent" in text, "| 'Not audited' in text:", "Not audited" in text, flush=True)
    return code, text
dry_run.audit_documented = wrap_doc
dry_run.audit_in_process = wrap_in
dry_run.audit_t3_process = wrap_t3
if sys.argv[2] == "spread":
    import datetime
    fn = dry_run.case_audit_stack_merge
    src_apart = [int(x) for x in sys.argv[3:]]
    # same staging as the case, with the spreads asked
    def case(run):
        world, batch = run.clean()
        world.activate()
        data = batch.data()
        feature = next(c for c in data["crs"] if c.get("kind") != "release")
        release = next(c for c in data["crs"] if c.get("kind") == "release")
        low, top = batch.pr_number(batch.links[feature["id"]]), batch.pr_number(batch.links[release["id"]])
        saved = world.state.read_bytes()
        stamp = datetime.datetime(2026, 12, 2, 19, 6, 40, tzinfo=datetime.timezone.utc)
        for apart in src_apart:
            try:
                with world.forge() as forge:
                    below, above = forge.pr(low), forge.pr(top)
                    below["state"], below["merged_at"] = "merged", stamp.strftime("%Y-%m-%dT%H:%M:%SZ")
                    above["base"] = feature["branch"]
                    above["merged_at"] = (stamp + datetime.timedelta(seconds=apart)).strftime("%Y-%m-%dT%H:%M:%SZ")
                print(f"== spread {apart} s", flush=True)
                dry_run.audit_in_process(world)
            finally:
                world.state.write_bytes(saved)
        return "spread probe done"
    dry_run.FUNCTIONS["audit-stack-merge"] = case
    sys.exit(dry_run.main(["--case", "audit-stack-merge"]))
sys.exit(dry_run.main(["--case", sys.argv[2]]))
