"""C2: `open` and `order add` refuse a `kind: study` specification and move nothing; the same CR
joins once the line is gone. Base beside head."""

from __future__ import annotations

import hashlib
import json
import shlex
import sys

import probe

sys.stdout.reconfigure(encoding="utf-8")


def tree(repo):
    root = repo / ".agents"
    out = {}
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root).as_posix()
        out[rel] = "dir" if p.is_dir() else hashlib.sha256(p.read_bytes()).hexdigest()[:8]
    return out


def run(name, side, *words):
    code, out = probe.chantier(name, side, "claude", *words)
    shown = shlex.join(
        [probe.clean(str(w)).replace("<scratch>\\" + name + "\\", "").replace("\\", "/") for w in words]
    )
    print(f"$ [{side}] chantier {shown}\n{probe.clean(out).rstrip()}\n[exit {code}]")
    return code, out


def record(repo):
    path = next((repo / ".agents" / "changes").rglob("batch.json"))
    return path, json.loads(path.read_text(encoding="utf-8"))


def prepared(name, side, title, study=False):
    code, out = run(name, side, "file", title)
    folder = probe.SCRATCH / name / out.splitlines()[0].removeprefix("filed ").split(";")[0]
    kind = "kind: study\n\n" if study else ""
    (folder / "03-change-spec.md").write_text(f"# {title}\n\n{kind}Measure it.\n", encoding="utf-8")
    return folder


def listing(repo, before, label):
    after = tree(repo)
    changed = sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))
    print(f"-- {label}: planning tree {len(before)} entries before, {len(after)} after; changed: {changed or 'none'}")


for side in ("base", "head"):
    name = f"c2{side[0]}"
    repo = probe.new(name)
    print(f"\n===== {side}")
    study = prepared(name, side, "Look into it", study=True)
    other = prepared(name, side, "Change it")
    if side == "base":
        run(name, side, "open", study, other, "--default-branch", "main")
        _, data = record(repo)
        print("record:", [(c["id"], c.get("kind"), c.get("status")) for c in data["crs"]])
        continue
    for words in ([study, other], [study, "--release", "1"]):
        before = tree(repo)
        run(name, side, "open", *words, "--default-branch", "main")
        listing(repo, before, "open")
    print("inbox:", sorted(p.name for p in (repo / ".agents/changes/1-inbox").iterdir()))
    run(name, side, "open", other, "--default-branch", "main")
    path, data = record(repo)
    data["crs"][0]["kind"] = "release"  # a fix is filed for a release
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    for added in (["--note", study], ["--fix-for", "CR-101", "--note", study]):
        before = tree(repo)
        run(name, side, "order", "add", *added)
        listing(repo, before, "order add")
    (study / "03-change-spec.md").write_text("# Look into it\n\nChange it.\n", encoding="utf-8")
    print("-- the `kind: study` line removed")
    plain = prepared(name, side, "Plain")
    run(name, side, "order", "add", "--note", plain)
    run(name, side, "order", "add", "--note", study)
    _, data = record(repo)
    print("record:", [(c["id"], c.get("kind"), c.get("status"), c.get("path", "").split("/")[-1]) for c in data["crs"]])
    # a fix file of a release, marked a study
    study2 = prepared(name, side, "Fix study", study=True)
    path, data = record(repo)
    before = tree(repo)
    run(name, side, "order", "add", "--fix-for", "CR-101", "--note", study2)
    listing(repo, before, "order add --fix-for")
