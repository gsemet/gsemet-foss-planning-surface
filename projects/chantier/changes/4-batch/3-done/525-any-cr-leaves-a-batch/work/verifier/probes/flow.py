"""Verifier probe: real CLI runs on scratch projects and scratch git repositories (fake forge).

usage: flow.py <base|head> <case> [<case>...]
The harness (World, git repositories, fake `gh`) is the scenario's own, loaded from the checkout
of the side that runs; each case builds a new project under this script's folder.
"""

from __future__ import annotations

import argparse
import contextlib
import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HEAD_ROOT = Path("<worktree>")
BASE_ROOT = HERE / "base"
SIDE = sys.argv[1]
ROOT = {"base": BASE_ROOT, "head": HEAD_ROOT}[SIDE]


def load(side_root: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, side_root / "scenario" / "run_scenario.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    mod.ARGS = argparse.Namespace(forge="github", verbose=False, keep=True)
    return mod


rs = load(ROOT, "rs")


def clean(text: str) -> str:
    out = str(text).replace("\\\\", "/").replace("\\", "/")
    for path, word in ((HERE.as_posix(), "<scratch>"), (HEAD_ROOT.as_posix(), "<worktree>"),
                       (Path.home().as_posix(), "<home>"), (sys.executable.replace("\\", "/"), "python")):
        out = re.sub(re.escape(path), word, out, flags=re.IGNORECASE)
    return re.sub(r"C--Users-[A-Za-z0-9-]*?-work-scratch-vf-", "<scratch-slug>-", out)


def say(text: str = "") -> None:
    print(clean(text), flush=True)


def run(w, *args, mod=None, **kw):
    """One command, printed with its exit code and every output line."""
    mod = mod or rs
    n = len(mod.LOG)
    code, out = w.chantier(*args, expect=None, **kw)
    for ln in mod.LOG[n:]:
        say(ln.removeprefix("    "))
    return code, out


@contextlib.contextmanager
def setup(label: str):
    """Steps that only prepare the state: silent unless one of the harness's checks fails."""
    n, f = len(rs.LOG), len(rs.FAILED)
    try:
        yield
    except Exception:
        say("\n".join(rs.LOG[n:]))
        raise
    if len(rs.FAILED) > f:
        say(f"SETUP FAILED ({label}):")
        say("\n".join(rs.LOG[n:]))
        raise SystemExit(1)
    say(f"(setup: {label})")


def world(name: str):
    root = HERE / f"{SIDE[0]}{name}"
    root.mkdir()
    w = rs.World(root)
    with setup("a new git project with a bare origin and the fake forge"):
        w.build()
    return w


def folder(w, cr: str) -> str:
    return w.cr(cr)["path"]


def untouched(w) -> bytes:
    return (w.folder() / "batch.json").read_bytes()


def same(w, before: bytes) -> None:
    say(f"  -> batch.json unchanged: {untouched(w) == before}")


def opened(w, items, *flags) -> list[str]:
    w.start(*map(str, items), *flags, *rs.FROM_AGENTS_MD)
    w.env["CHANTIER_BATCH"] = w.name
    w.chantier("foreman", "set", "local_probe", "--epoch", 1)
    return [c["id"] for c in w.batch()["crs"]]


def take(w, cr: str, note: str | None = None, on: str | None = None) -> None:
    extra = ["--note", note] if note else []
    code, _ = w.chantier("take", cr, "--epoch", 1, *extra)
    if code == 0:
        w.chantier("agents", "set", cr, f"agent-{cr}-{len(rs.LOG)}", "--epoch", 1)
        if on:
            rs.on_branch(w, cr, on)
        else:
            rs.start_driver(w, cr)


def ready_cr(w, cr: str, filename: str, base: str | None = None) -> None:
    rs.driver_round(w, cr, filename, f"# {filename}\n", base)
    w.ready(cr, w.cr(cr)["pr"])
    w.chantier("agents", "set", cr, "-", "--epoch", 1)


def order_done(w) -> None:
    rs.settle(w)


# ---------------------------------------------------------------- item 1: before and after

def second_release() -> None:
    w = world("A")
    items = [rs.prepare_cr(w, t)[1] for t in ("Alpha", "Release one", "Release two")]
    w.reset()
    with setup("batch of Alpha and one release (`open --release 2`)"):
        a, one = opened(w, items[:2], "--release", 2)
    say("# a second `order add --release`")
    before = untouched(w)
    code, _ = run(w, "order", "add", "--release", "--note", str(items[2]))
    if code:
        same(w, before)
    for c in w.batch()["crs"]:
        say(f"  record: {c['id']} {c.get('kind')} {c['status']} after={c.get('after')}")


def add_after_start() -> None:
    w = world("B")
    items = [rs.prepare_cr(w, t)[1] for t in ("Alpha", "Release one", "Late change")]
    w.reset()
    with setup("batch of Alpha and a release; Alpha dropped; the release taken and started"):
        a, one = opened(w, items[:2], "--release", 2)
        w.chantier("order", "drop", a, "--note", "trash")
        order_done(w)
        take(w, one)
        w.chantier("release", "start", one)
    say("# `order add` once the release started")
    before = untouched(w)
    code, _ = run(w, "order", "add", "--note", str(items[2]))
    if code:
        same(w, before)
    for c in w.batch()["crs"]:
        say(f"  record: {c['id']} {c.get('kind')} {c['status']} after={c.get('after')}")


def drop_destinations() -> None:
    w = world("C")
    for i, dest in enumerate(("ready", "P2", "trash")):
        items = [rs.prepare_cr(w, f"{t} {dest}")[1] for t in ("Alpha", "Release")]
        w.reset()
        with setup(f"batch of Alpha and a queued release (for {dest})"):
            a, one = opened(w, items, "--release", 2)
        say(f"# `order drop <release> --note {dest}`")
        before = untouched(w)
        code, _ = run(w, "order", "drop", one, "--note", dest)
        if code:
            same(w, before)
        c = w.cr(one)
        say(f"  record: {one} {c['status']} path={c['path']} folder exists: "
            f"{w.at(c['path']).is_dir()}")


def acted_world(name: str):
    w = world(name)
    items = [rs.prepare_cr(w, t)[1] for t in ("Alpha", "Release one")]
    w.reset()
    with setup("batch of Alpha and a release; Alpha shipped, ready and merged; the release "
               "taken and started"):
        a, one = opened(w, items, "--release", 2)
        take(w, a)
        ready_cr(w, a, "alpha.py")
        rs.land(w, w.cr(a)["branch"])
        w.chantier("order", "merged", a)
        order_done(w)
        take(w, one)
        w.chantier("release", "start", one)
    say("# the release acts: an approval, then `release go` answered `go`")
    run(w, "order", "approve", one, "--note", "tag v1.0.0")
    run(w, "release", "go", one, "--note", "tag v1.0.0")
    return w, a, one


def acted() -> None:
    w, a, one = acted_world("D")
    if SIDE == "head":
        say("# working: every destination of `drop`, then `cancel`, refused; nothing changes")
        for dest in ("trash", "ready", "P1", "P4"):
            before = untouched(w)
            run(w, "order", "drop", one, "--note", dest)
            same(w, before)
        before = untouched(w)
        run(w, "cancel", one, "--epoch", 1)
        same(w, before)
        say("# `order abandon` while its Driver works on it")
        before = untouched(w)
        run(w, "order", "abandon", one, "--note", "the registry is closed for good")
        same(w, before)
        say("# the Driver hands it back blocked; `drop` still refuses every destination")
        run(w, "handback", one, "blocked", "the registry refuses the publication")
        w.chantier("agents", "set", one, "-", "--epoch", 1)
        for dest in ("trash", "ready", "P1", "P4"):
            before = untouched(w)
            run(w, "order", "drop", one, "--note", dest)
            same(w, before)
        before = untouched(w)
        run(w, "cancel", one, "--epoch", 1)
        same(w, before)
        say("# `order abandon` on a merged CR (not a release)")
        run(w, "order", "abandon", a, "--note", "no")
        say("# `order abandon`: it lists the actions; the last open CR ends the batch")
        run(w, "order", "abandon", one, "--note", "the registry is closed for good")
        c = w.cr(one)
        say(f"  record: {one} status={c['status']} path={c['path']} "
            f"abandoned={c.get('abandoned')} approvals={c.get('approvals')} grant={c.get('grant')}")
        say("# no further action is answered for it")
        for args in (("release", "start", one), ("release", "go", one, "--note", "tag v1.0.0"),
                     ("release", "published", one, "--note", "v1.0.0")):
            before = untouched(w)
            run(w, *args)
            same(w, before)
        for o in w.batch()["orders"]:
            if not o["done"]:
                run(w, "order", "done", o["id"], "--epoch", 1)
        say(f"# batch status in the record: {w.batch()['status']}")
        run(w, "status")
        slug = "".join(ch if ch.isalnum() else "-" for ch in str(w.work.resolve()))
        main = w.root / "claude-projects" / slug / "uuid-foreman.jsonl"
        main.parent.mkdir(parents=True, exist_ok=True)
        call = {"type": "assistant", "timestamp": rs.datetime.now(rs.timezone.utc).strftime(
            "%Y-%m-%dT%H:%M:%S.000Z"), "message": {"id": "f0", "role": "assistant",
            "stop_reason": "end_turn", "content": [{"type": "text"}], "model": "claude-sonnet-5-5",
            "usage": {"input_tokens": 10, "output_tokens": 300, "cache_read_input_tokens": 0}}}
        main.write_text(json.dumps(call) + chr(10), encoding="utf-8", newline=chr(10))
        say("# prepared state: a Foreman transcript with one priced call, so `close` can price "
            "the scratch batch")
        run(w, "foreman", "transcript", "uuid-foreman", "--epoch", w.batch()["foreman_epoch"])
        say("# the batch's close, preview only (`--yes` not run: the floor keeps it for the user)")
        run(w, "close")
        say(f"  record after the preview: status={w.batch()['status']}; {one} "
            f"status={w.cr(one)['status']} path={w.cr(one)['path']}")
        files = sorted(p for p in w.state.rglob("*") if p.is_file()
                       and p.suffix in (".md", ".json") and "abandoned" in p.read_text(
                           encoding="utf-8", errors="replace"))
        say("# files of the planning folder that say `abandoned` after close:")
        for p in files:
            rows = [ln for ln in p.read_text(encoding="utf-8").splitlines() if "abandoned" in ln]
            say(f"  {p.relative_to(w.state).as_posix()}: {rows[0][:200]}")
    else:
        say("# base: the working release that acted is dropped to the trash and cancelled")
        run(w, "order", "drop", one, "--note", "trash")
        run(w, "cancel", one, "--epoch", 1)
        c = w.cr(one)
        say(f"  record: {one} status={c['status']} path={c['path']}")
        say("# base has no `order abandon`")
        run(w, "order", "abandon", one, "--note", "the registry is closed for good")


def old_drop_then_head_cancel() -> None:
    """Base records the drop of an acted release; the head's `cancel` reads that record."""
    assert SIDE == "base"
    w, a, one = acted_world("O")
    say("# base: the drop is recorded")
    run(w, "order", "drop", one, "--note", "trash")
    head = load(HEAD_ROOT, "rs_head")
    hw = head.World(w.root)
    hw.name, hw.env["CHANTIER_BATCH"] = w.name, w.name
    say("# head CLI on that record: `cancel`, then `release go`")
    before = untouched(w)
    run(hw, "cancel", one, "--epoch", 1, mod=head)
    same(w, before)
    run(hw, "release", "go", one, "--note", "tag v1.0.0", "--lease", w.leases.get(one, 1), mod=head)
    same(w, before)


def order_after() -> None:
    w = world("F")
    items = [rs.prepare_cr(w, t)[1] for t in ("Alpha", "Beta", "Release one")]
    w.reset()
    with setup("batch of Alpha, Beta and a release that waits for both"):
        a, b, one = opened(w, items, "--release", 3)
    say("# `order after <release>` before its start")
    run(w, "order", "after", one, "--remove", b)
    say(f"  record: {one} after={w.cr(one).get('after')}")
    run(w, "order", "after", one, "--add", b)
    say(f"  record: {one} after={w.cr(one).get('after')}")
    run(w, "order", "after", one, "--note", a)
    say(f"  record: {one} after={w.cr(one).get('after')}")
    with setup("Beta dropped, Alpha dropped, the release taken and started"):
        w.chantier("order", "drop", b, "--note", "trash")
        w.chantier("order", "drop", a, "--note", "trash")
        order_done(w)
        take(w, one)
        w.chantier("release", "start", one)
    say("# `order after <release>` after its start")
    for args in (("--remove", a), ("--add", b), ("--note", a)):
        before = untouched(w)
        run(w, "order", "after", one, *args)
        same(w, before)


def grant_budget() -> None:
    w = world("G")
    items = [rs.prepare_cr(w, t)[1] for t in ("Alpha", "Release one")]
    w.reset()
    with setup("batch with a $40 budget, Alpha and a release"):
        a, one = opened(w, items, "--release", 2, "--budget", 40)
    say(f"  record before: batch budget_usd={w.batch().get('budget_usd')} "
        f"release field={w.batch().get('release')} entry grant={w.cr(one).get('grant')}")
    say("# `order grant <release> --note \"releases=1 budget=5\"`")
    run(w, "order", "grant", one, "--note", "releases=1 budget=5")
    say(f"  record after: batch budget_usd={w.batch().get('budget_usd')} "
        f"release field={w.batch().get('release')} entry grant={w.cr(one).get('grant')}")


# ---------------------------------------------------------------- item 2: the rails

def stack_world(name: str, merged_first: bool):
    w = world(name)
    items = [rs.prepare_cr(w, t)[1] for t in ("Alpha", "Release one")]
    late = [rs.prepare_cr(w, t)[1] for t in ("Charlie", "Delta")]
    w.reset()
    a, r = opened(w, items, "--mode", "stack", "--release", 2, "--slots", 3)
    return w, a, r, late


def release_commit(w, r: str, base: str) -> str:
    """The release commit on the release's branch, pushed, its PR opened on `base`, shipped."""
    rs.release_pr(w, r, base, "1.0.0")
    return w.sh("git", "rev-parse", "HEAD", cwd=Path(w.cr(r)["worktree"]))


def marks(w, *crs: str) -> None:
    for x in crs:
        c = w.cr(x)
        say(f"  record: {x} status={c['status']} pr_draft={c.get('pr_draft')} "
            f"head={str(c.get('head'))[:7]} carries={c.get('carries')}")


def add_above(w, item, under_branch: str, filename: str) -> str:
    w.chantier("order", "add", "--note", str(item))
    x = w.batch()["crs"][-1]["id"]
    order_done(w)
    take(w, x, on=under_branch)
    ready_cr(w, x, filename, base=under_branch)
    return x


def rail_ship(w, x: str, wanted: str) -> None:
    say(f"# `ship {x}`: {wanted}")
    before = untouched(w)
    code, _ = run(w, "ship", x, w.cr(x)["pr"])
    if code:
        same(w, before)


def contains(w, wt: Path, sha: str) -> str:
    log = w.sh("git", "log", "--format=%h %s", "origin/main..HEAD", cwd=wt)
    return "head " + w.sh("git", "rev-parse", "--short=7", "HEAD", cwd=wt) + " over main: " + " | ".join(
        log.splitlines())


def rails_leaving() -> None:
    w, a, r, late = stack_world("R", False)
    with setup("stack: Alpha ready; the release on Alpha's branch, started, its commit shipped"):
        take(w, a)
        ready_cr(w, a, "alpha.py")
        take(w, r, on=w.cr(a)["branch"])
        sha = release_commit(w, r, w.cr(a)["branch"])
    say("# a working release with an open PR does not leave: every destination")
    for dest in ("trash", "ready", "P1", "P4"):
        before = untouched(w)
        run(w, "order", "drop", r, "--note", dest)
        same(w, before)
    with setup("the release handed back ready; Charlie added above it and ready; Delta above "
               "Charlie and ready"):
        w.chantier("handback", r, "ready", f"{w.cr(r)['pr']} on {w.cr(a)['branch']}: waits")
        w.chantier("agents", "set", r, "-", "--epoch", 1)
        c = add_above(w, late[0], w.cr(r)["branch"], "charlie.py")
        d = add_above(w, late[1], w.cr(c)["branch"], "delta.py")
    marks(w, r, c, d)
    say(f"# the release {r} (never acted) leaves to 3-ready: the CRs above are marked")
    run(w, "order", "drop", r, "--note", "ready")
    marks(w, r, c, d)
    say("# no further action is answered for a release that left")
    for args in (("release", "start", r), ("release", "go", r, "--note", "tag v1.0.0"),
                 ("release", "published", r, "--note", "v1.0.0")):
        before = untouched(w)
        run(w, *args)
        same(w, before)
    run(w, "status")
    run(w, "judge", c, "--epoch", 1)
    run(w, "next", "--epoch", 1)
    say("# the stack driver takes the stack with the drop's note")
    run(w, "take", "stack", "--epoch", 1, "--note", f"drop: {r} to ready")
    before = untouched(w)
    run(w, "stack", "--out-of-draft", c)
    same(w, before)
    wt_c, wt_d = Path(w.cr(c)["worktree"]), Path(w.cr(d)["worktree"])
    old_c = w.sh("git", "rev-parse", "HEAD", cwd=wt_c)
    say(f"# release commit {sha[:7]}; {c} {contains(w, wt_c, sha)}")
    rail_ship(w, c, "its head holds the release commit")
    say(f"# {c} rebased on {a}'s branch without the release, then the release commit "
        "cherry-picked (another SHA, the same patch)")
    w.sh("git", "fetch", "--quiet", "origin", cwd=wt_c)
    w.sh("git", "rebase", "--quiet", "--onto", f"origin/{w.cr(a)['branch']}", sha,
         w.cr(c)["branch"], cwd=wt_c)
    w.sh("git", "cherry-pick", sha, cwd=wt_c)
    w.sh("git", "push", "--quiet", "--force-with-lease", "origin", w.cr(c)["branch"], cwd=wt_c)
    rs.forge_base(w, w.cr(c)["pr"], w.cr(a)["branch"])
    say(f"  {contains(w, wt_c, sha)}")
    rail_ship(w, c, "its head holds a copy of the release's patch")
    say(f"# {d} asked first (bottom up): its head still holds the release commit")
    rail_ship(w, d, "the CR above, before the one under it is clean")
    say(f"# {c} without the copy, pushed, shipped")
    w.sh("git", "reset", "--quiet", "--hard", "HEAD~1", cwd=wt_c)
    w.sh("git", "push", "--quiet", "--force-with-lease", "origin", w.cr(c)["branch"], cwd=wt_c)
    say(f"  {contains(w, wt_c, sha)}")
    rail_ship(w, c, "a clean head")
    marks(w, c, d)
    rail_ship(w, d, "still on the old commits of the CR under it")
    say(f"# {d} rebased on {c}'s new head, pushed, shipped")
    w.sh("git", "fetch", "--quiet", "origin", cwd=wt_d)
    w.sh("git", "rebase", "--quiet", "--onto", f"origin/{w.cr(c)['branch']}", old_c,
         w.cr(d)["branch"], cwd=wt_d)
    w.sh("git", "push", "--quiet", "--force-with-lease", "origin", w.cr(d)["branch"], cwd=wt_d)
    rs.forge_base(w, w.cr(d)["pr"], w.cr(c)["branch"])
    say(f"  {contains(w, wt_d, sha)}")
    rail_ship(w, d, "a clean head")
    marks(w, c, d)
    run(w, "stack", "--out-of-draft", c)
    run(w, "status")


def rails_abandoned() -> None:
    w, a, r, late = stack_world("S", True)
    with setup("stack: Alpha merged; the release taken and started on the default branch"):
        take(w, a)
        ready_cr(w, a, "alpha.py")
        rs.land(w, w.cr(a)["branch"])
        w.chantier("order", "merged", a)
        order_done(w)
        take(w, r)
        w.chantier("order", "approve", r, "--note", "reserve v1.0.0")
        w.chantier("release", "start", r)
    run(w, "release", "go", r, "--note", "reserve v1.0.0")
    with setup("the release commit shipped and the release handed back; Charlie added above it, "
               "ready"):
        w.chantier("gate", r, rs.GATE)
        sha = release_commit(w, r, "main")
        w.chantier("handback", r, "ready", f"{w.cr(r)['pr']}: waits for the merge")
        w.chantier("agents", "set", r, "-", "--epoch", 1)
        c = add_above(w, late[0], w.cr(r)["branch"], "charlie.py")
    say(f"# the acted release {r} does not leave; it is abandoned")
    before = untouched(w)
    run(w, "order", "drop", r, "--note", "ready")
    same(w, before)
    run(w, "order", "abandon", r, "--note", "v1.0.0 will never be published")
    marks(w, r, c)
    run(w, "status")
    run(w, "judge", c, "--epoch", 1)
    run(w, "next", "--epoch", 1)
    run(w, "take", "stack", "--epoch", 1, "--note", f"drop: {r} abandoned")
    before = untouched(w)
    run(w, "stack", "--out-of-draft", c)
    same(w, before)
    wt = Path(w.cr(c)["worktree"])
    say(f"# release commit {sha[:7]}; {c} {contains(w, wt, sha)}")
    rail_ship(w, c, "its head holds the abandoned release's commit")
    w.sh("git", "fetch", "--quiet", "origin", cwd=wt)
    w.sh("git", "rebase", "--quiet", "--onto", "origin/main", sha, w.cr(c)["branch"], cwd=wt)
    w.sh("git", "push", "--quiet", "--force-with-lease", "origin", w.cr(c)["branch"], cwd=wt)
    rs.forge_base(w, w.cr(c)["pr"], "main")
    say(f"  {contains(w, wt, sha)}")
    rail_ship(w, c, "a clean head")
    marks(w, c)
    run(w, "stack", "--out-of-draft", c)
    run(w, "judge", c, "--epoch", 1)


# ---------------------------------------------------------------- the rows the tests leave open

def patch_entry(w, cr: str, **kw) -> None:
    d = w.batch()
    next(c for c in d["crs"] if c["id"] == cr).update(kw)
    (w.folder() / "batch.json").write_text(json.dumps(d, indent=2) + "\n", encoding="utf-8",
                                           newline="\n")


def spent_amount() -> None:
    w = world("M")
    items = [rs.prepare_cr(w, t)[1] for t in ("Alpha", "Release one", "Beta", "Fix one")]
    w.reset()
    with setup("release granted releases=1 fixes=on budget=1, taken and started; a fix of it "
               "added by the user, shipped and ready"):
        a, one = opened(w, items[:2], "--release", 2, "--slots", 3)
        w.chantier("order", "drop", a, "--note", "trash")
        w.chantier("order", "grant", one, "--note", "releases=1 fixes=on budget=1")
        order_done(w)
        take(w, one)
        w.chantier("release", "start", one)
        w.chantier("order", "add", "--note", str(items[3]), "--fix-for", one)
        fix = w.batch()["crs"][-1]["id"]
        order_done(w)
        take(w, fix)
        rs.driver_round(w, fix, "fix.py", "FIX = 1\n")
        w.ready(fix, w.cr(fix)["pr"])
        w.chantier("agents", "set", fix, "-", "--epoch", 1)
    say("# prepared state: the release's recorded cost raised to $2 (its amount is $1); the "
        "cost comes from session transcripts, which a scratch project has not")
    patch_entry(w, one, cost_usd=2.0)
    for args in (("round", one, "--note", "again"),
                 ("release", "go", one, "--note", "tag v1"),
                 ("release", "go", fix, "--note", f"merge the fix PR {w.cr(fix)['pr']}"),
                 ("order", "add", "--note", "Second fix", "--fix-for", one, "--epoch", 1),
                 ("take", fix, "--epoch", 1, "--note", "again")):
        run(w, *args)
    say("# a CR the release's amount does not cover is not stopped")
    run(w, "order", "add", "--note", str(items[2]))
    beta = w.batch()["crs"][-1]["id"]
    order_done(w)
    run(w, "take", beta, "--epoch", 1)
    run(w, "round", beta, "--note", "start")


def former_release() -> None:
    w = world("N")
    items = [rs.prepare_cr(w, t)[1] for t in ("Alpha", "Release one", "Release two")]
    w.reset()
    with setup("batch of Alpha and a release with an approval; the release dropped to 3-ready; "
               "a second release added"):
        a, one = opened(w, items[:2], "--release", 2)
        w.chantier("order", "approve", one, "--note", "tag v1")
        w.chantier("order", "drop", one, "--note", "ready")
        order_done(w)
        w.chantier("order", "add", "--release", "--note", str(items[2]))
        two = w.batch()["crs"][-1]["id"]
        order_done(w)
    back = w.at(w.cr(one)["path"])
    say(f"  the former release's folder: {w.cr(one)['path']}; formerly.json: "
        f"{json.loads((back / 'formerly.json').read_text(encoding='utf-8'))}")
    for args in (("order", "add", "--note", str(back)),
                 ("order", "add", "--note", str(back), "--fix-for", two)):
        before = untouched(w)
        run(w, *args)
        same(w, before)
        say(f"  -> folder still there: {back.is_dir()}")
    say("# `open` of another batch: an item not named by --release")
    (w.root / "keep").mkdir()
    w.state.joinpath("4-batch").rename(w.root / "keep" / "4-batch")
    code, _ = run(w, "open", str(back), *rs.FROM_AGENTS_MD)
    say(f"  -> folder still there: {back.is_dir()}; a batch was made: "
        f"{(w.state / '4-batch' / 'batch.json').exists()}")
    if (w.state / "4-batch").exists():
        say(f"  -> left in 4-batch: {sorted(p.name for p in (w.state / '4-batch').iterdir())}")
        (w.state / "4-batch").rename(w.root / "keep" / "after-refused-open")
    (w.root / "keep" / "4-batch").rename(w.state / "4-batch")
    say("# it returns as a release only; its earlier approval is lapsed")
    run(w, "order", "add", "--release", "--note", str(back))
    c = w.cr(one)
    say(f"  record: {one} kind={c.get('kind')} status={c['status']} after={c.get('after')} "
        f"approvals={c.get('approvals')} grant={c.get('grant')} notes={c.get('notes')}")
    say(f"  record: {two} after={w.cr(two).get('after')}")


def next_release_after_abandon() -> None:
    w = world("T")
    items = [rs.prepare_cr(w, t)[1] for t in ("Alpha", "Release one", "Release two", "Late")]
    w.reset()
    with setup("two releases; Alpha dropped; the first release taken, started, then Late added "
               "and taken to ready while it runs"):
        a, one = opened(w, items[:2], "--release", 2, "--slots", 3)
        w.chantier("order", "add", "--release", "--note", str(items[2]))
        two = w.batch()["crs"][-1]["id"]
        w.chantier("order", "drop", a, "--note", "trash")
        order_done(w)
        w.chantier("order", "approve", one, "--note", "tag v1")
        order_done(w)
        take(w, one)
        w.chantier("release", "start", one)
        w.chantier("release", "go", one, "--note", "tag v1")
        w.chantier("order", "add", "--note", str(items[3]))
        late = w.batch()["crs"][-1]["id"]
        order_done(w)
        take(w, late)
        ready_cr(w, late, "late.py")
    say(f"  record: {one} acted; {two} after={w.cr(two).get('after')}; {late} ready")
    run(w, "next", "--epoch", 1)
    run(w, "judge", late, "--epoch", 1, "--record", "Held while the first release runs.")
    run(w, "next", "--epoch", 1)
    run(w, "take", two, "--epoch", 1)
    with setup("the first release handed back blocked"):
        w.chantier("handback", one, "blocked", "the registry is closed")
        w.chantier("agents", "set", one, "-", "--epoch", 1)
    say("# the first release abandoned: the held CR is proposed again; the next release may run "
        "once its own CRs ended")
    run(w, "order", "abandon", one, "--note", "the registry is closed for good")
    order_done(w)
    run(w, "next", "--epoch", 1)
    run(w, "judge", late, "--epoch", 1)
    run(w, "take", two, "--epoch", 1)
    with setup("Late merged"):
        rs.land(w, w.cr(late)["branch"])
        w.chantier("order", "merged", late)
        order_done(w)
    run(w, "take", two, "--epoch", 1)


CASES = {f.__name__: f for f in (
    second_release, add_after_start, drop_destinations, acted, old_drop_then_head_cancel,
    order_after, grant_budget, rails_leaving, rails_abandoned, spent_amount, former_release,
    next_release_after_abandon)}

if __name__ == "__main__":
    for name in sys.argv[2:]:
        say(f"\n=================== {name} ({SIDE}) ===================")
        CASES[name]()
