"""C11 with real Windows failures (a locked file, a file held open), C12 with no rename possible
between the two folders, C13 where git ignores the folder."""

import msvcrt
import subprocess
import sys

from fixtures import GONE, dry, make
from h import ROOT, ch, clean, env, git, tree

s = ROOT / "s"
CRS = ("Alpha", "Beta", "Gamma")


def paths(name: str):
    return ROOT / name / ".agents" / "changes", s / "projects" / name / "changes"


def move(name: str) -> tuple[int, str]:
    return ch("--project", s / "projects" / name, "migrate", "--yes", cwd=s)


ch("--project", s / "projects" / "demo", "sync", "now", cwd=s)

print("### C11: a source file cannot be read while copying (byte-range lock on the last CR)")
make("c", crs=CRS)
changes, target = paths("c")
(ROOT / "c" / ".gitignore").write_bytes(b".agents/\n")
git("add", ".gitignore", cwd=ROOT / "c", quiet=True)
git("commit", "-qm", "ignore the plan", cwd=ROOT / "c", quiet=True)
before_source, before_target = tree(changes), tree(target, skip=(r"\.lifecycle\.lock",))
locked = changes / "1-inbox" / "gamma" / "intake" / "request.md"
size = locked.stat().st_size
with open(locked, "r+b") as f:
    msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, size)
    try:
        move("c")
    finally:
        f.seek(0)
        msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, size)
print("source byte-identical:", tree(changes) == before_source)
print("target as before, no CR:", tree(target, skip=(r"\.lifecycle\.lock",)) == before_target)

print("### C11: the second run; C13: git ignores the folder")
status = git("status", "--porcelain", cwd=ROOT / "c", quiet=True)
move("c")
print("source folder exists:", changes.exists())
print("clone status before and after:", repr(status), repr(git("status", "--porcelain", cwd=ROOT / "c", quiet=True)))

print("### C11: a copied source file cannot be deleted (held open)")
make("d", crs=CRS)
changes, target = paths("d")
files = {
    rel: v
    for rel, v in tree(changes).items()
    if v not in ("dir", "link") and rel.startswith("1-inbox/")
}
with open(changes / "1-inbox" / "beta" / "intake" / "request.md", "rb"):
    move("d")
    print("plan whole in the target:", all(tree(target).get(rel) == v for rel, v in files.items()))
    print("left in the source:", sorted(tree(changes)))
dry("the next run, file released", "d")

print("### C12: no rename possible between the clone and the surface")
make("e", crs=CRS)
changes, target = paths("e")
files = {rel: v for rel, v in tree(changes).items() if rel.startswith("1-inbox/")}
wrapper = ROOT / "norename.py"
wrapper.write_text(
    f"""import errno, os, runpy, shutil, sys
SIDES = {[str(ROOT / "e"), str(s)]!r}


def side(path):
    p = os.path.normcase(os.path.abspath(os.fspath(path)))
    return next((s for s in SIDES if p.startswith(os.path.normcase(s) + os.sep)), None)


def guard(real):
    def call(src, dst, *a, **k):
        if side(src) != side(dst):
            raise OSError(errno.EXDEV, "cross-device link")
        return real(src, dst, *a, **k)

    return call


for module, name in ((os, "rename"), (os, "replace"), (os, "link"), (shutil, "move")):
    setattr(module, name, guard(getattr(module, name)))
try:
    os.rename(SIDES[0] + os.sep + "README.md", SIDES[1] + os.sep + "moved.md")
except OSError as e:
    print("probe: rename across the two folders raises", errno.errorcode[e.errno])
sys.argv = ["chantier", *sys.argv[1:]]
runpy.run_module("chantier", run_name="__main__")
""",
    encoding="utf-8",
)
r = subprocess.run(
    [sys.executable, str(wrapper), "--project", str(s / "projects" / "e"), "migrate", "--yes"],
    cwd=s,
    env=env(),
    capture_output=True,
    text=True,
    encoding="utf-8",
)
print(clean(f"{r.stdout}{r.stderr}-> exit {r.returncode}"))
print("every file in the target:", all(tree(target).get(rel) == v for rel, v in files.items()))
print("source folder exists:", changes.exists())
