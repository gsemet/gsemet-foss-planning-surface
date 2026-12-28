"""The real run: the dry run (C5), `migrate --yes` with the surface's Board and planning sync live
(C6, C12, C13), then the sync's publication."""

import json
import shutil
import stat

from h import ROOT, ch, git, sh, tree, write

s, code = ROOT / "s", ROOT / "code"
demo = s / "projects" / "demo"
changes, target = code / ".agents" / "changes", demo / "changes"
BOARD_WRITES = (r"changes/\.lifecycle\.lock",)

shutil.copytree(code, ROOT / "copy")  # the source as it is, for the numbers it would give (C7)

write(ROOT / "outside", {"kept.txt": "kept\n"})
ready = changes / "3-ready" / "107-ready-one"
for link in (ready / "work" / "out", changes / "shared"):
    sh("cmd", "/c", "mklink", "/J", link, ROOT / "outside", cwd=ROOT)
(ready / "work" / "notes.md").chmod(stat.S_IREAD)
(ready / "empty").mkdir()
print("### validate on the source")
ch("validate", cwd=code)

print("### C5: the dry run")
before_source, before_clone = tree(changes), tree(code)
before_surface = tree(demo, skip=BOARD_WRITES)
ch("--project", demo, "migrate", cwd=s)
print("clone unchanged, every byte, .git too:", tree(code) == before_clone)
print("surface project unchanged:", tree(demo, skip=BOARD_WRITES) == before_surface)

print("### C6: migrate --yes")


def clone_state() -> tuple[str, str, bytes]:
    head = git("rev-parse", "HEAD", cwd=code, quiet=True)
    branches = git("for-each-ref", cwd=code, quiet=True)
    return head, branches, (code / ".git" / "index").read_bytes()


state = clone_state()
ch("--project", demo, "migrate", "--yes", cwd=s)
print("C13: clone HEAD, refs and index bytes unchanged:", clone_state() == state)
print("source folder exists:", changes.exists())
print("outside the link:", sorted(tree(ROOT / "outside")))

after = tree(target)
root_state = {
    "seat.json", "STATUS.json", "STATUS.md", "forge-journal.jsonl", "board-seen.jsonl",
    "arrivals-told.json", ".closing-batch-00", ".lifecycle.lock", ".gitignore",
}
moved = {
    rel: v
    for rel, v in before_source.items()
    if v != "link" and rel.split("/")[0] not in root_state
}
wrong = sorted(rel for rel, v in moved.items() if after.get(rel) != v)
print(f"C6: entries that must move: {len(moved)}, missing or different in the target: {wrong}")
for rel in sorted(moved):
    if moved[rel] != "dir":
        print("  moved", rel, moved[rel][:12])
new = sorted(set(after) - set(moved))
print("in the target and not moved from the source:", new)
print("links in the target:", [r for r, v in after.items() if v == "link"])
print("target .gitignore differs from the source's:", after[".gitignore"] != before_source[".gitignore"])
(ROOT / "moved.json").write_text(json.dumps(moved), encoding="utf-8")

print("### C7: validate on the target")
ch("--project", demo, "validate", cwd=s)

print("### the planning sync publishes")
ch("--project", demo, "sync", "now", cwd=s)
git("status", "--porcelain", cwd=s)
published = git("ls-tree", "-r", "--name-only", "main", cwd=ROOT / "s.git", quiet=True).split()
prefix = "projects/demo/changes/"
print("published under projects/demo/changes/ on the bare remote:")
print("\n".join("  " + p[len(prefix) :] for p in published if p.startswith(prefix)))

print("### init again")
ch("--project", demo, "init", cwd=s)
