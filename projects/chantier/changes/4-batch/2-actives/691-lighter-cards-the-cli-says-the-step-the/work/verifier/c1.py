"""C1 (the line past, at and below the maximum, per unit), C2 (t3code, copilot), C3 (the printed
commands run). The argument `smoke` stops after the setup."""

import re
import shlex
import sys

from h import ch, cr, mk_repo, open_batch, prepared, record, transcript

sys.stdout.reconfigure(encoding="utf-8")
repo = mk_repo("a")
change = prepared(repo, "Alpha change")
prune = prepared(repo, "Beta prune", "# Beta prune\n\nkind: pruning\n\nPrune it.\n")
ids = open_batch(repo, change, prune, args=("--budget", 20, "--slots", 4))
rel = prepared(repo, "Gamma release")
ch(repo, "order", "add", "--note", rel, "--release", "--epoch", 1)
rel_id = record(repo)["crs"][-1]["id"]
one, two = ids
ch(repo, "foreman", "transcript", "uuid-f", "--epoch", 1)
print("kinds:", [(c["id"], c["kind"]) for c in record(repo)["crs"]])

# the release waits for both CRs: merge is simulated by the record, after their own steps
agents = {one: "a-one", two: "a-two"}
for cr_id, agent in agents.items():
    ch(repo, "take", cr_id, "--epoch", 1)
    ch(repo, "agents", "set", cr_id, agent, "--epoch", 1)

for label, tokens in (("below", 1000), ("at", 400000)):
    for cr_id, agent in agents.items():
        transcript(agent, tokens)
        print(f"--- {label} {cr_id} {cr(repo, cr_id)['kind']}")
        ch(repo, "note", cr_id, f"{label}", "--lease", cr(repo, cr_id)["lease"]["n"])
        ch(repo, "note", cr_id, f"{label}", "--lease", cr(repo, cr_id)["lease"]["n"], base=True)

for cr_id, agent in agents.items():
    transcript(agent, 400001)
    n = cr(repo, cr_id)["lease"]["n"]
    print(f"--- past {cr_id} {cr(repo, cr_id)['kind']} lease {n}")
    _, out, _ = ch(repo, "note", cr_id, "measured", "--lease", n)
    ch(repo, "note", cr_id, "measured", "--lease", n, base=True)
    step = out[-1].partition("; maximum reached: ")[2]
    cmds = re.findall(r"`([^`]+)`", step)
    assert len(cmds) == 2, step
    print("--- C3: the two printed commands, <…> filled in")
    for command in cmds:
        ch(repo, *shlex.split(re.sub(r"<[^>]+>", "stopped after the gate", command)))
    print("status", cr(repo, cr_id)["status"], "| reason", cr(repo, cr_id).get("blocked_reason"))
