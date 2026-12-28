"""C10, C9 and C4: each refusal row on a real folder, then its way out. The surface `s` has a running
planning sync; every case starts from a dry run that passes."""

import shutil

from fixtures import dry, make, prints, refused
from h import ROOT, ch, git, sh, write

s = ROOT / "s"
make("t")
t, changes = ROOT / "t", ROOT / "t" / ".agents" / "changes"
project = s / "projects" / "t"
target = project / "changes"
cr = "1-inbox/alpha"
dry("the fixture's dry run passes", "t")


def init(label: str) -> None:
    print(f"### {label}")
    _, out = ch("--project", project, "init", cwd=s, quiet=True)
    lines = [x for x in out.splitlines() if "migrat" in x or "gh repo" in x or x.startswith("error")]
    print("init lines about migrate or creation:", lines or "none", "\n")


init("C4: clone holds a CR, surface project none")

print("### C10: no --project")
before = prints("t")
ch("migrate", cwd=s)
ch("migrate", "--yes", cwd=s)
ch("migrate", cwd=project)
print("unchanged:", prints("t") == before, "\n")

refused("C10: missing project folder", "nope")

t.rename(ROOT / "t-away")
refused("C10: no clone at checkout.yml's path", "t")
(ROOT / "t-away").rename(t)

shutil.move(changes / cr, ROOT / "kept-cr")
refused("C10: no CR and no batch record in the source", "t")
init("C4: clone with no CR and no record")
shutil.move(ROOT / "kept-cr", changes / cr)

(changes / "4-batch" / "2-actives").mkdir(parents=True, exist_ok=True)
shutil.move(changes / cr, changes / "4-batch" / "2-actives" / "alpha")
refused("C10: a CR folder left under 4-batch/", "t")
shutil.move(changes / "4-batch" / "2-actives" / "alpha", changes / "3-ready" / "alpha")
dry("its way out: moved to 3-ready/ by hand", "t")
shutil.move(changes / "3-ready" / "alpha", changes / cr)

for stage in ("1-inbox", "5-archives", "6-trash", "2-backlog/P1"):
    write(target / stage / "900-other", {"intake/request.md": "another CR\n"})
    refused(f"C9: the target holds a CR in {stage}", "t")
    shutil.rmtree(target / stage / "900-other")
init_target = target / "1-inbox" / "900-other"
write(init_target, {"intake/request.md": "another CR\n"})
init("C4: surface project holds a CR")
shutil.rmtree(init_target)

for label, files in (
    ("batch record", {"5-archives/batches/batch-07.json": "{}\n"}),
    (".batch-number", {".batch-number": "7\n"}),
):
    write(target, files)
    refused(f"C10: the target holds a batch trace ({label})", "t")
    for name in files:
        (target / name).unlink()

write(changes, {"kept.md": "the source's\n"})
write(target, {"kept.md": "the target's own\n"})
refused("C10: a file that would move exists in the target", "t")
(target / "kept.md").rename(target / "kept-old.md")
dry("its way out: renamed", "t")
(target / "kept-old.md").unlink()
(changes / "kept.md").unlink()

print("### C10: the clone is a linked worktree")
git("worktree", "add", "-q", ROOT / "t-wt", "-b", "wt", cwd=t)
shutil.copytree(t / ".agents", ROOT / "t-wt" / ".agents", dirs_exist_ok=True)
checkout = project / "checkout.yml"
kept = checkout.read_bytes()
checkout.write_bytes(kept.replace(b"/t/", b"/t-wt/"))
print(checkout.read_text(encoding="utf-8"))
refused("C10: repo: names a linked worktree", "t")
checkout.write_bytes(kept)
git("worktree", "remove", "--force", ROOT / "t-wt", cwd=t)

git("add", "-A", "projects/t", cwd=s, quiet=True)
git("commit", "-qm", "t", cwd=s, check=False, quiet=True)
git("worktree", "add", "-q", ROOT / "s-wt", "-b", "s-wt", cwd=s)
print("### C10: the surface folder is a linked worktree")
before = prints("t")
ch("--project", ROOT / "s-wt" / "projects" / "t", "migrate", cwd=ROOT / "s-wt")
ch("--project", ROOT / "s-wt" / "projects" / "t", "migrate", "--yes", cwd=ROOT / "s-wt")
print("unchanged:", prints("t") == before, "\n")
git("worktree", "remove", "--force", ROOT / "s-wt", cwd=s)

(t / ".agents" / "changes").rename(ROOT / "t-plan")
sh("cmd", "/c", "mklink", "/J", t / ".agents" / "changes", ROOT / "t-plan", cwd=ROOT, quiet=True)
refused("C10: .agents/changes is a link", "t")
(t / ".agents" / "changes").rmdir()
(ROOT / "t-plan").rename(t / ".agents" / "changes")

for side, base in (("source", changes), ("target", target)):
    real = base / "5-archives" / "batches"
    had = real.is_dir()
    if had:
        real.rmdir()
    real.parent.mkdir(parents=True, exist_ok=True)
    (ROOT / "linked").mkdir(exist_ok=True)
    sh("cmd", "/c", "mklink", "/J", real, ROOT / "linked", cwd=ROOT, quiet=True)
    refused(f"C10: 5-archives/batches of the {side} is a link", "t")
    if side == "target":
        print("### init on the same link")
        ch("--project", project, "init", cwd=s)
    real.rmdir()
    if had:
        real.mkdir()

print("### C10: through a profile")
write(
    ROOT / "cfg",
    {
        "profiles.json": '{"profiles": {"away": {"url": "http://127.0.0.1:9", "key": "made-up", '
        '"access": "write", "projects": ["t"], "origin": null, "served": "x", "version": "0", '
        '"saved": "x"}}}\n'
    },
)
before = prints("t")
ch("--profile", "away", "--project", project, "migrate", cwd=s)
ch("--profile", "away", "--project", project, "migrate", "--yes", cwd=s)
print("unchanged:", prints("t") == before)
dry("its way out: --profile local (the default profile file still there)", "t")
(ROOT / "cfg" / "profiles.json").unlink()
dry("the fixture's dry run still passes", "t")
