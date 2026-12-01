"""Verifier probe for the description pass: two statements of the posted body.

usage, from the scratch folder that holds `flow.py` (its copy with the roots set) and `base/`:
    python <this file> base base_acted_batch_ends
    python <this file> head head_leaving_refusals
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
import flow as f  # noqa: E402  (reads the side from argv[1])


def base_acted_batch_ends() -> None:
    """Earlier code: can a release that acted and cannot finish be got out of the batch's way?"""
    w, a, one = f.acted_world("Z")
    f.say("# earlier code: drop to the trash, cancel, then end the batch")
    f.run(w, "order", "drop", one, "--note", "trash")
    f.run(w, "cancel", one, "--epoch", 1)
    for o in w.batch()["orders"]:
        if not o["done"]:
            f.run(w, "order", "done", o["id"], "--epoch", 1)
    f.run(w, "pause", "--epoch", 1)
    f.say(f"  record: batch status={w.batch()['status']}; {one} {w.cr(one)['status']}")
    slug = "".join(ch if ch.isalnum() else "-" for ch in str(w.work.resolve()))
    main = w.root / "claude-projects" / slug / "uuid-foreman.jsonl"
    main.parent.mkdir(parents=True, exist_ok=True)
    call = {"type": "assistant", "timestamp": f.rs.datetime.now(f.rs.timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%S.000Z"), "message": {"id": "f0", "role": "assistant",
        "stop_reason": "end_turn", "content": [{"type": "text"}], "model": "claude-sonnet-5-5",
        "usage": {"input_tokens": 10, "output_tokens": 300, "cache_read_input_tokens": 0}}}
    main.write_text(json.dumps(call) + chr(10), encoding="utf-8", newline=chr(10))
    f.say("# prepared state: a Foreman transcript with one priced call, then the close preview")
    f.run(w, "foreman", "transcript", "uuid-foreman", "--epoch", w.batch()["foreman_epoch"])
    f.run(w, "close")


def head_leaving_refusals() -> None:
    """Head: what is given to a release that is leaving the batch."""
    w = f.world("Y")
    items = [f.rs.prepare_cr(w, t)[1] for t in ("Alpha", "Release one", "Late fix")]
    w.reset()
    with f.setup("batch of Alpha and a release; Alpha dropped; the release taken and started "
                 "(working, no PR, nothing irreversible done)"):
        a, one = f.opened(w, items[:2], "--release", 2, "--budget", 40)
        w.chantier("order", "drop", a, "--note", "trash")
        f.order_done(w)
        f.take(w, one)
        w.chantier("release", "start", one)
    f.say("# the drop of the working release is recorded: it is leaving")
    f.run(w, "order", "drop", one, "--note", "trash")
    for args in (("approve", one, "--note", "tag v1.0.0"),
                 ("grant", one, "--note", "releases=1"),
                 ("confirm", one, "--note", "run it"),
                 ("add", "--fix-for", one, "--note", str(items[2]))):
        before = f.untouched(w)
        f.run(w, "order", *args)
        f.same(w, before)


CASES = {c.__name__: c for c in (base_acted_batch_ends, head_leaving_refusals)}

for name in sys.argv[2:]:
    f.say(f"\n=================== {name} ({f.SIDE}) ===================")
    CASES[name]()
