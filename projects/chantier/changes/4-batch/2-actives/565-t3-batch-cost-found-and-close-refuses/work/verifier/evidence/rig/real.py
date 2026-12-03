"""Real T3 Code store, read-only through the head's own open_store(). Prints yes/no and counts
only: no thread id, session uuid, path or user name."""
import os
import re
import sys
from pathlib import Path

HEAD = Path(os.environ["CR_HEAD"])
sys.path.insert(0, str(HEAD / "skills/chantier/scripts/cli/src"))
from chantier.costs.sessions import session_costs  # noqa: E402
from chantier.costs.t3code import MCP_PREFIX, THREADS, open_store  # noqa: E402
from chantier.costs.transcripts import found_transcript  # noqa: E402

page = (HEAD / "evals/results/real-foreman-2026-12-03-run7.md").read_text("utf-8")
stub = re.search(r"`mcp:([0-9a-f]{8})-\.\.\.`", page)[1]
yn = {True: "yes", False: "no"}
try:
    with open_store() as s:
        ids = [r[0] for r in s._rows(
            f"SELECT DISTINCT thread_id FROM {THREADS} WHERE thread_id LIKE ?", (f"mcp:{stub}-%",))]
        print(f"threads in the store matching the page's Foreman id prefix: {len(ids)}")
        for full in ids:
            bare = full.removeprefix(MCP_PREFIX)
            rows = len(s._rows(f"SELECT 1 FROM {THREADS} WHERE thread_id = ?", (bare,)))
            print(f"rows with the bare id as thread id: {rows}")
            print(f"bare id is a Claude session uuid of some thread: {yn[s._by_session(bare) is not None]}")
            print(f"head thread_of(bare) is the mcp: thread: {yn[s.thread_of(bare) == full]}")
            a, b = s.parts(bare), s.parts(full)
            print(f"head parts(bare) == parts(full): {yn[a == b and bool(a)]}; parts: {len(a)}; "
                  f"Claude parts: {sum(p.provider == 'claudeAgent' for p in a)}")
            print(f"tasks the thread started: {len(s.children(full))}")
            for p in a:
                if p.provider != "claudeAgent":
                    continue
                main = found_transcript(HEAD, p.session)
                print(f"Claude transcript on disk: {yn[main is not None]}")
                if main is None:
                    continue
                try:
                    got = session_costs(main)
                except Exception as e:  # public text only: no path
                    print(f"pricing failed: {type(e).__name__}: {getattr(e, 'public', None)}")
                    continue
                calls = sum(r["calls"] for r in got)
                unpriced = sum(sum(r["unpriced"].values()) for r in got)
                cost = sum(r["usd"] for r in got)
                print(f"priced: {yn[calls > 0]}; rows (main + subagents): {len(got)}; priced calls: {calls}; "
                      f"unpriced calls: {unpriced}; figure above zero: {yn[cost > 0]}")
                kids = [found_transcript(HEAD, q.session) for t in s.children(full) for q in s.parts(t.thread)
                        if q.provider == "claudeAgent"]
                print(f"task threads with a Claude part: {len(kids)}; transcripts on disk: {sum(k is not None for k in kids)}")
except Exception as e:
    print(f"failed: {type(e).__name__}: {getattr(e, 'public', None)}")
