"""C1 and C3 for a release CR and a QA order, on the real flow."""

import re
import shlex
import sys

from h import ch, cr, mk_repo, open_batch, prepared, record, transcript

sys.stdout.reconfigure(encoding="utf-8")
repo = mk_repo("b")
ids = open_batch(repo, prepared(repo, "Alpha change"), args=("--budget", 20, "--slots", 4))
ch(repo, "foreman", "transcript", "uuid-f", "--epoch", 1, show=False)
ch(repo, "order", "add", "--note", prepared(repo, "Gamma release"), "--release")
one, rel = [c["id"] for c in record(repo)["crs"]]

# the CR the release waits for, recorded merged (no forge here)
import json

p = repo / ".agents/changes/4-batch/batch.json"
d = record(repo)
d["crs"][0]["status"] = "merged"
p.write_text(json.dumps(d), encoding="utf-8")
ch(repo, "order", "approve", rel, "--note", "tag v1")
ch(repo, "take", rel, "--epoch", 1, show=False)
ch(repo, "agents", "set", rel, "a-rel", "--epoch", 1)

n = cr(repo, rel)["lease"]["n"]
for label, tokens in (("below", 1000), ("at", 400000)):
    transcript("a-rel", tokens)
    print(f"--- {label} {rel} {cr(repo, rel)['kind']}")
    ch(repo, "note", rel, label, "--lease", n)
    ch(repo, "phase", rel, "release", label, "--lease", n)
transcript("a-rel", 400001)
print(f"--- past {rel} {cr(repo, rel)['kind']} lease {n}")
ch(repo, "phase", rel, "release", "notes", "--lease", n)
_, out, _ = ch(repo, "note", rel, "measured", "--lease", n)
step = out[-1].partition("; maximum reached: ")[2]
print("--- C3: the two printed commands, <…> filled in")
for command in re.findall(r"`([^`]+)`", step):
    ch(repo, *shlex.split(re.sub(r"<[^>]+>", "stopped after the notes", command)))
print("status", cr(repo, rel)["status"], "| reason", cr(repo, rel).get("blocked_reason"))

print("--- QA order")
ch(repo, "order", "qa", "--note", "try the settings page")
order = next(o for o in record(repo)["orders"] if o["kind"] == "qa")
print("order record:", {k: order.get(k) for k in ("id", "kind", "cr", "lease")})
ch(repo, "agents", "set", order["id"], "a-qa", "--epoch", 1)
order = next(o for o in record(repo)["orders"] if o["kind"] == "qa")
n = (order.get("lease") or {}).get("n", 1)
for tokens in (400000, 400001):
    transcript("a-qa", tokens)
    ch(repo, "lease", order["id"], "renew", "--lease", n)
    ch(repo, "lease", order["id"], "renew", "--lease", n, base=True)
