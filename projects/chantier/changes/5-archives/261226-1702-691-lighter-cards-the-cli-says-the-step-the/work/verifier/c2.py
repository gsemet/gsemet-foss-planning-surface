"""C2: on T3 Code and Copilot, `round`, `note`, `phase --note` past a maximum."""

import sys

from h import ch, cr, mk_repo, open_batch, prepared, record, transcript

sys.stdout.reconfigure(encoding="utf-8")
for host in ("t3code", "copilot"):
    repo = mk_repo(host[0] + "2")
    open_batch(repo, prepared(repo, "Alpha change"), host=host)
    one = record(repo)["crs"][0]["id"]
    ch(repo, "take", one, "--epoch", 1, host=host, show=False)
    ch(repo, "agents", "set", one, "a-one", "--epoch", 1, host=host, show=False)
    transcript("a-one", 900000)
    n = cr(repo, one)["lease"]["n"]
    print(f"=== {host} (a transcript of 900000 tokens lies there)")
    ch(repo, "round", one, "--lease", n, host=host)
    ch(repo, "note", one, "measured", "--lease", n, host=host)
    ch(repo, "phase", one, "inspector", "--note", "judged", "--lease", n, host=host)
    ch(repo, "phase", one, "inspector", "--note", "judged", "--lease", n, base=True, host=host)
    ch(repo, "lease", one, "renew", "--lease", n, host=host)
