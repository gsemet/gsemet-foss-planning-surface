"""Verifier probe for the second description pass: the statements edited in the posted body.

usage, from the scratch folder that holds `flow.py` (its copy with the roots set) and `base/`:
    python <this file> base base_acted_stays_open base_merged_release_stays_open
    python <this file> head head_left_release_fix head_fix_merge_not_counted
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
import flow as f  # noqa: E402  (reads the side from argv[1])


def foreman_transcript(w) -> None:
    """Prepared state: one priced Foreman call, so `close` can price the batch."""
    slug = "".join(ch if ch.isalnum() else "-" for ch in str(w.work.resolve()))
    main = w.root / "claude-projects" / slug / "uuid-foreman.jsonl"
    main.parent.mkdir(parents=True, exist_ok=True)
    call = {"type": "assistant", "timestamp": f.rs.datetime.now(f.rs.timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%S.000Z"), "message": {"id": "f0", "role": "assistant",
        "stop_reason": "end_turn", "content": [{"type": "text"}], "model": "claude-sonnet-5-5",
        "usage": {"input_tokens": 10, "output_tokens": 300, "cache_read_input_tokens": 0}}}
    main.write_text(json.dumps(call) + chr(10), encoding="utf-8", newline=chr(10))
    w.chantier("foreman", "transcript", "uuid-foreman", "--epoch", w.batch()["foreman_epoch"])


def show(w, *ids) -> None:
    for i in ids:
        c = w.cr(i)
        f.say(f"  record: {i} {c.get('kind')} status={c['status']} merged_pr="
              f"{c.get('merged_pr') is not None} release_actions={c.get('release_actions')}")


def base_acted_stays_open() -> None:
    """Earlier code, no trash: a release that acted and is handed back blocked."""
    w, a, one = f.acted_world("P")
    f.say("# earlier code: the release cannot finish; every way out but the trash, then `close`")
    f.run(w, "handback", one, "blocked", "publication failed", "--lease", w.leases.get(one, 1))
    for dest in ("ready", "P1", "P4"):
        f.run(w, "order", "drop", one, "--note", dest)
    f.run(w, "cancel", one, "--epoch", 1)
    for o in w.batch()["orders"]:
        if not o["done"]:
            f.run(w, "order", "done", o["id"], "--epoch", 1)
    w.chantier("agents", "set", one, "-", "--epoch", 1)
    foreman_transcript(w)
    f.run(w, "close")
    show(w, one)


def base_merged_release_stays_open() -> None:
    """Earlier code, no trash: the release PR is merged and the rest of the procedure cannot run."""
    w = f.world("Q")
    items = [f.rs.prepare_cr(w, t)[1] for t in ("Alpha", "Release one")]
    w.reset()
    with f.setup("batch of Alpha and a release; Alpha merged; the release PR shipped and handed "
                 "back ready"):
        a, one = f.opened(w, items, "--release", 2)
        f.take(w, a)
        f.ready_cr(w, a, "alpha.py")
        f.rs.land(w, w.cr(a)["branch"])
        w.chantier("order", "merged", a)
        f.order_done(w)
        f.take(w, one)
        w.chantier("release", "start", one)
        f.ready_cr(w, one, "version.py")
        f.rs.land(w, w.cr(one)["branch"])
    f.say("# earlier code: the release PR's merge is recorded; nothing after it is declared")
    f.run(w, "order", "merged", one)
    f.order_done(w)
    show(w, one)
    f.run(w, "order", "drop", one, "--note", "ready")
    foreman_transcript(w)
    f.run(w, "close")


def with_fix(name: str):
    w = f.world(name)
    items = [f.rs.prepare_cr(w, t)[1] for t in ("Alpha", "Release one", "Fix one")]
    w.reset()
    with f.setup("batch of Alpha and a queued release with the fixes granted, then its fix "
                 "added (`--fix-for`)"):
        a, one = f.opened(w, items[:2], "--release", 2, "--budget", 40)
        w.chantier("order", "grant", one, "--note", "fixes=on budget=5")
        w.chantier("order", "add", "--fix-for", one, "--note", str(items[2]))
        f.order_done(w)
    fix = w.batch()["crs"][-1]["id"]
    return w, one, fix


def head_left_release_fix() -> None:
    """A fix while its release is out of the batch, then once the release is back."""
    w, one, fix = with_fix("R")
    f.say("# the release leaves; its fix stays")
    f.run(w, "order", "drop", one, "--note", "ready")
    with f.setup("the fix taken, shipped and handed back ready"):
        f.order_done(w)
        f.take(w, fix)
        f.ready_cr(w, fix, "fix.py")
    pr = w.cr(fix)["pr"]
    f.say("# while the release is out: the steering session's go for the fix's merge")
    before = f.untouched(w)
    f.run(w, "release", "go", fix, "--note", f"merge {pr}")
    show(w, fix)
    f.say(f"  record: {fix} fix_for={w.cr(fix).get('fix_for')} status={w.cr(fix)['status']}")
    f.say("# the release comes back as a release, and is granted the fixes again")
    f.run(w, "order", "add", "--release", "--note", str(w.at(w.cr(one)["path"])))
    f.run(w, "order", "grant", one, "--note", "fixes=on budget=5")
    f.run(w, "release", "go", fix, "--note", f"merge {pr}")
    f.say(f"  record: {fix} fix_for={w.cr(fix).get('fix_for')}; {one} status="
          f"{w.cr(one)['status']} after={w.cr(one).get('after')}")


def head_fix_merge_not_counted() -> None:
    """A fix merged under the grant does not count as its release's irreversible action."""
    w, one, fix = with_fix("S")
    with f.setup("the fix taken, shipped and handed back ready"):
        f.take(w, fix)
        f.ready_cr(w, fix, "fix.py")
    pr = w.cr(fix)["pr"]
    f.say("# the fix merges under the grant; then the release leaves")
    f.run(w, "release", "go", fix, "--note", f"merge {pr}")
    with f.setup("the fix's branch merged on the origin"):
        f.rs.land(w, w.cr(fix)["branch"])
    f.run(w, "order", "merged", fix)
    show(w, one, fix)
    f.run(w, "order", "drop", one, "--note", "ready")
    show(w, one)


CASES = {c.__name__: c for c in (base_acted_stays_open, base_merged_release_stays_open,
                                 head_left_release_fix, head_fix_merge_not_counted)}

for name in sys.argv[2:]:
    f.say(f"\n=================== {name} ({f.SIDE}) ===================")
    CASES[name]()
