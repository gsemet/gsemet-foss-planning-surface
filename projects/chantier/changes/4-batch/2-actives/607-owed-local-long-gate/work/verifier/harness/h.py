"""CR-607 Verifier harness: the real CLI of the checkout under test, on throwaway projects.

usage: <worktree>/.venv/python h.py <worktree> <world dir> <case>
It reuses the scenario's World (its own project, bare origin, fake gh, own config folder) and
drives its own steps; every command and its output is printed.
"""

import argparse
import json
import shutil
import sys
from pathlib import Path

wt_code = Path(sys.argv[1])
sys.path.insert(0, str(wt_code / "scenario"))
import run_scenario as rs  # noqa: E402

rs.ARGS = argparse.Namespace(forge="github", verbose=True)
sys.stdout.reconfigure(encoding="utf-8")
GATE = "git --version"  # the throwaway project's long gate: trivial, its own slot files


def say(text):
    print(f"\n=== {text}", flush=True)


def world(root: Path, gates: bool = True) -> rs.World:
    root.mkdir(parents=True)
    w = rs.World(root)
    w.gate_cmds = {"tests": GATE}
    w.build()
    if gates:
        w.sync_gates()
    return w


def wtree(w, cr):
    return Path(w.cr(cr)["worktree"])


def head(w, cr):
    return w.sh("git", "rev-parse", "HEAD", cwd=wtree(w, cr))


def events(w, cr, kind):
    log = (w.folder() / "events.jsonl").read_text("utf-8").splitlines()
    return [e for e in map(json.loads, log) if e["kind"] == kind and e["cr"] == cr]


def start(w, titles, *args):
    items = [rs.prepare_cr(w, t)[1] for t in titles]
    w.reset()
    w.start(*map(str, items), *args, *rs.FROM_AGENTS_MD)
    w.env["CHANTIER_BATCH"] = w.name
    w.chantier("foreman", "set", "local_verif", "--epoch", 1)
    rs.Foreman(w, epoch=1).turn()
    return [c["id"] for c in w.batch()["crs"]]


def build_cr(w, cr, name, base=None, gate=True, verdict=True):
    rs.start_driver(w, cr)
    rs.commit(w, cr, name, "CR = 1\n")
    rs.ship(w, cr, f"feat: {name}", base)
    if gate:
        w.chantier("gate", cr, GATE)
    if verdict:
        w.verified(cr)


def restack(w, cr, onto_cr, old_below):
    """Rebase `cr` onto `onto_cr`'s pushed branch, push, retarget the PR."""
    d = wtree(w, cr)
    onto = w.cr(onto_cr)["branch"]
    w.sh("git", "fetch", "--quiet", "origin", cwd=d)
    w.sh("git", "rebase", "--quiet", "--onto", f"origin/{onto}", old_below, cwd=d)
    w.sh("git", "push", "--quiet", "--force-with-lease", "origin", w.cr(cr)["branch"], cwd=d)
    rs.forge_base(w, w.cr(cr)["pr"], onto)


def gate_lines(w, cr):
    """STATUS.json's gate object and STATUS.md's long gate words of one CR."""
    folder = w.at(w.cr(cr)["path"])
    for name in ("STATUS.md",):
        text = (folder / name).read_text("utf-8")
        print(f"--- {cr} STATUS.md lines naming a gate or a carry:")
        for ln in text.splitlines():
            if "Long gate" in ln or "Carried" in ln or "carried" in ln:
                print(f"    {ln}")


def batch_status(w, *crs):
    folder = w.folder()
    print("--- batch STATUS.md rows:")
    for ln in (folder / "STATUS.md").read_text("utf-8").splitlines():
        if "Long gate" in ln or any(ln.startswith("|") and c in ln for c in crs):
            print(f"    {ln}")
    data = json.loads((folder / "STATUS.json").read_text("utf-8"))

    def walk(x):
        if isinstance(x, dict):
            if isinstance(x.get("gate"), dict) and (x.get("id") or x.get("cr")):
                print(f"    STATUS.json {x.get('id') or x.get('cr')} gate = {json.dumps(x['gate'])}")
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)

    walk(data)


def lease(w, cr):
    return w.leases.get(cr)


def nxt(w, cr):
    w.chantier("next", cr, "--lease", lease(w, cr), expect=None)


def stack_case(root: Path) -> None:
    say("stack: A, M, T gated and verified; X then inserted between A and M")
    w = world(root)
    a, x, m, t = start(w, ["A base", "X inserted", "M middle", "T top"], "--mode", "stack")
    print("ids", a, x, m, t, "head chantier.yaml:")
    print((w.work / "chantier.yaml").read_text("utf-8"))
    w.chantier("take", "stack", "--epoch", 1)
    w.chantier("agents", "set", "stack", "-", "--epoch", 1)
    build_cr(w, a, "a.py")
    build_cr(w, m, "m.py", w.cr(a)["branch"])
    build_cr(w, t, "t.py", w.cr(m)["branch"])
    old_m, old_t = head(w, m), head(w, t)
    w.chantier("stack", a, m, t)
    print(f"gate pass of M at {old_m}, of T at {old_t}")
    build_cr(w, x, "x.py", w.cr(a)["branch"])
    say("restack M onto X, then T onto M (clean rebases), ship each")
    restack(w, m, x, w.sh("git", "rev-parse", f"origin/{w.cr(a)['branch']}", cwd=wtree(w, m)))
    w.chantier("stack", a, x, m, t, expect=None)
    w.chantier("ship", m, w.cr(m)["pr"])
    restack(w, t, m, old_m)
    w.chantier("ship", t, w.cr(t)["pr"])
    w.chantier("stack", a, x, m, t, expect=None)
    new_m, new_t = head(w, m), head(w, t)
    print(f"M {old_m[:7]} -> {new_m[:7]}; T {old_t[:7]} -> {new_t[:7]}; X {head(w, x)[:7]}")
    say("carry events")
    for cr in (a, x, m, t):
        for e in events(w, cr, "carry"):
            print(cr, json.dumps(e))
    say("facts boxes")
    w.chantier("handoff", t)
    w.chantier("handoff", m)
    say("status, STATUS.md, STATUS.json before any hand-back")
    w.chantier("status", "--refresh", "--epoch", 1)
    batch_status(w, a, x, m, t)
    gate_lines(w, t)
    gate_lines(w, m)
    say("next, per CR")
    nxt(w, t)
    nxt(w, m)
    say("handback ready, bottom up")
    for cr in (a, x, m, t):
        w.chantier("handback", cr, "ready", w.cr(cr)["pr"], expect=None)
    for cr in (a, x, m, t):
        print(cr, "handback event:", json.dumps(events(w, cr, "handback")[-1:]))
    say("status after hand-back")
    w.chantier("status", "--refresh", "--epoch", 1)
    batch_status(w, a, x, m, t)
    gate_lines(w, t)
    gate_lines(w, m)
    say("next --epoch (steering due list)")
    w.chantier("next", "--epoch", 1)
    say("judge")
    w.chantier("judge", t, "--local-gate", "--epoch", 1, expect=None)
    w.chantier("judge", m, "--local-gate", "--epoch", 1, expect=None)
    w.chantier("judge", t, "--epoch", 1, expect=None)
    say("the run really happens: take back T, gate at the head")
    w.chantier("take", t, "--epoch", 1, "--note", "long gate: the stack's top runs tests locally")
    rs.start_driver(w, t)
    nxt(w, t)
    w.chantier("gate", t, GATE)
    w.chantier("handoff", t)
    w.chantier("handback", t, "ready", w.cr(t)["pr"], expect=None)
    w.chantier("status", "--refresh", "--epoch", 1)
    batch_status(w, t)
    w.chantier("next", "--epoch", 1)
    w.chantier("judge", t, "--local-gate", "--epoch", 1, expect=None)

    say("git cannot read what a carry crossed: X's remote-tracking ref removed")
    w.chantier("take", t, "--epoch", 1, "--note", "rebase: probe", expect=None)
    d = wtree(w, t)
    w.sh("git", "commit", "--quiet", "--amend", "--no-edit", "--date=2026-01-01T00:00:00Z", cwd=d)
    w.sh("git", "push", "--quiet", "--force-with-lease", "origin", w.cr(t)["branch"], cwd=d)
    w.sh("git", "update-ref", "-d", f"refs/remotes/origin/{w.cr(x)['branch']}", cwd=d)
    w.chantier("ship", t, w.cr(t)["pr"], expect=None)
    print("carry:", json.dumps(events(w, t, "carry")[-1]))
    w.chantier("handoff", t)
    w.chantier("handback", t, "ready", w.cr(t)["pr"], expect=None)
    w.chantier("status", "--refresh", "--epoch", 1)
    batch_status(w, t)
    gate_lines(w, t)
    w.chantier("next", "--epoch", 1)
    w.chantier("judge", t, "--local-gate", "--epoch", 1, expect=None)


def parallel_case(root: Path) -> None:
    say("parallel: P1 restacked onto a moved main; P2 handed back --no-gate")
    w = world(root)
    p1, p2 = start(w, ["P one", "P two"])
    build_cr(w, p1, "one.py")
    old = head(w, p1)
    rs.land(w, "main", ("moved.txt", "main moved\n"))
    rs.ship(w, p1, "feat: one.py")
    print(f"P1 {old[:7]} -> {head(w, p1)[:7]}")
    print("carry:", json.dumps(events(w, p1, "carry")[-1]))
    w.chantier("handoff", p1)
    nxt(w, p1)
    w.chantier("handback", p1, "ready", w.cr(p1)["pr"])
    say("--no-gate")
    build_cr(w, p2, "two.py", gate=False)
    w.chantier("handback", p2, "ready", w.cr(p2)["pr"], "--no-gate", "docs only")
    w.chantier("status", "--refresh", "--epoch", 1)
    batch_status(w, p1, p2)
    w.chantier("next", "--epoch", 1)
    w.chantier("judge", p2, "--local-gate", "--epoch", 1)
    w.chantier("judge", p2, "--epoch", 1)
    w.chantier("judge", p1, "--local-gate", "--epoch", 1)
    say("the project's chantier.yaml names no long gate")
    yaml = w.work / "chantier.yaml"
    kept = yaml.read_text("utf-8")
    yaml.unlink()
    w.chantier("status", "--refresh", "--epoch", 1)
    w.chantier("judge", p2, "--local-gate", "--epoch", 1)
    yaml.write_text(kept, "utf-8")
    say("the same record, P2 marked a release CR (prepared state, scratch record only)")
    record = w.folder() / "batch.json"
    before = record.read_text("utf-8")
    data = json.loads(before)
    next(c for c in data["crs"] if c["id"] == p2)["kind"] = "release"
    record.write_text(json.dumps(data), "utf-8")
    w.chantier("status", "--refresh", "--epoch", 1)
    w.chantier("judge", p2, "--local-gate", "--epoch", 1)
    record.write_text(before, "utf-8")


def nogate_case(root: Path) -> None:
    say("--no-gate: a PR stacked on it (none) vs a CR only planned above")
    w = world(root)
    a, b, c = start(w, ["A base", "B middle", "C planned"], "--mode", "stack")
    w.chantier("take", "stack", "--epoch", 1)
    w.chantier("agents", "set", "stack", "-", "--epoch", 1)
    build_cr(w, a, "a.py", gate=False)
    build_cr(w, b, "b.py", w.cr(a)["branch"], gate=False)
    w.chantier("stack", a, b, c, expect=None)
    w.chantier("stack", a, b, expect=None)
    say("A has B's PR stacked on it")
    w.chantier("handback", a, "ready", w.cr(a)["pr"], "--no-gate", "docs only")
    say("B has only a CR planned above (no PR)")
    w.chantier("handback", b, "ready", w.cr(b)["pr"], "--no-gate", "docs only", expect=None)
    w.chantier("status", "--refresh", "--epoch", 1)
    w.chantier("judge", b, "--local-gate", "--epoch", 1, expect=None)
    w.chantier("judge", a, "--local-gate", "--epoch", 1, expect=None)
    w.chantier("judge", b, "--epoch", 1, expect=None)


def release_case(root: Path) -> None:
    say("a release CR handed back --no-gate, through the CLI")
    w = world(root)
    _, item = rs.prepare_cr(w, "Version 1.0")
    w.reset()
    w.start(str(item), "--release", 1, "--slots", 1, *rs.FROM_AGENTS_MD)
    w.env["CHANTIER_BATCH"] = w.name
    w.chantier("foreman", "set", "local_verif", "--epoch", 1)
    rs.Foreman(w, epoch=1).turn()
    rel = w.batch()["crs"][0]["id"]
    print(rel, "kind:", w.cr(rel)["kind"])
    rs.start_driver(w, rel)
    rs.commit(w, rel, "version.txt", "1.0\n")
    w.chantier("release", "start", rel, "--lease", lease(w, rel), expect=None)
    rs.ship(w, rel, "feat: version 1.0")
    w.chantier("handback", rel, "ready", w.cr(rel)["pr"], "--no-gate", "release", expect=None)
    w.chantier("status", "--refresh", "--epoch", 1)
    w.chantier("judge", rel, "--local-gate", "--epoch", 1, expect=None)


if __name__ == "__main__":
    root, case = Path(sys.argv[2]), sys.argv[3]
    if root.exists():
        shutil.rmtree(root, onerror=lambda f, p, _: (Path(p).chmod(0o700), f(p)))
    {"stack": stack_case, "parallel": parallel_case, "nogate": nogate_case,
     "release": release_case}[case](root)
