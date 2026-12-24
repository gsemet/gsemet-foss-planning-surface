"""C4: `validate` on `kind: study` and a stray `pr: yes`; `kind: pruning` base beside head."""

from __future__ import annotations

import json
import shlex
import sys

import probe

sys.stdout.reconfigure(encoding="utf-8")


def run(name, side, *words):
    code, out = probe.chantier(name, side, "claude", *words)
    shown = shlex.join([probe.clean(str(w)).replace("\\", "/") for w in words])
    print(f"$ [{side}] chantier {shown}\n{probe.clean(out).rstrip()}\n[exit {code}]")
    return code, out


def prepared(name, side, title, header):
    _, out = run(name, side, "file", title)
    folder = probe.SCRATCH / name / out.splitlines()[0].removeprefix("filed ").split(";")[0]
    text = f"# {title}\n\n{header}Do it.\n"
    (folder / "03-change-spec.md").write_text(text, encoding="utf-8")
    return folder


for side in ("base", "head"):
    name = f"c4{side[0]}"
    repo = probe.new(name)
    print(f"\n===== {side}: validate")
    prepared(name, side, "Study", "kind: study\n\n")
    prepared(name, side, "Stray", "pr: yes\n\n")
    prepared(name, side, "Both", "kind: study\npr: yes\n\n")
    prepared(name, side, "Later section", "Do it.\n\n## Notes\n\nkind: study\npr: yes\n\n")
    done = prepared(name, side, "Done study", "kind: study\n\n")
    run(name, side, "triage", done, "--done", "--note", "kept")
    prepared(name, side, "Prune", "kind: pruning\n\n")
    _, out = run(name, side, "validate")
    print(f"===== {side}: kind: pruning at the join")
    prune = repo / ".agents/changes/1-inbox/prune"
    run(name, side, "open", prune, "--release", "1", "--default-branch", "main")
    run(name, side, "open", prune, "--default-branch", "main")
    path = next((repo / ".agents" / "changes").rglob("batch.json"))
    data = json.loads(path.read_text(encoding="utf-8"))
    print("record:", [(c["id"], c.get("kind"), c.get("status")) for c in data["crs"]])
    run(name, side, "foreman", "set", "local_foreman_t", "--epoch", "1")
    _, out = run(name, side, "take", "CR-101", "--epoch", "1")
