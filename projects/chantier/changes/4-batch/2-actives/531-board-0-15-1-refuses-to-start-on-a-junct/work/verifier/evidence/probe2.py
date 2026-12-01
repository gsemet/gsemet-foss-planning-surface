"""Fingerprint equality: only links out (junction, dir symlink, dangling junction, file symlink) added."""
import os, subprocess, shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent
PROJ = HERE / "surface" / "projects" / "chantier"; OUT = HERE / "outside"
from chantier.core.repo import Repo
from chantier.board import fingerprint
from chantier.board.state import project_state
repo = Repo.find(cwd=HERE / "surface", project=str(PROJ), readonly=True)
root = repo.changes
cr = sorted(p for p in (root/"4-batch"/"3-done").iterdir() if p.is_dir())[1]
b = cr / "work" / "scratch" / "b"; b.mkdir(parents=True); (b/"keep.md").write_text("k", encoding="utf-8")
(OUT/"gone2").mkdir(exist_ok=True)
st0 = os.stat(b)
fp0 = fingerprint.fingerprint(repo.store, root)
def j(l, t): subprocess.run(["cmd","/c","mklink","/J",str(l),str(t)],check=True,capture_output=True)
j(b/"node_modules", OUT/"big"); os.symlink(OUT/"nm", b/"sym_out", target_is_directory=True)
j(b/"dangling", OUT/"gone2"); os.symlink(OUT/"nm"/"pkg"/"index.js", b/"file_out.js"); (OUT/"gone2").rmdir()
st1 = os.stat(b)
fp1 = fingerprint.fingerprint(repo.store, root)
print("CR:", cr.name)
print("equal as is:", fp1 == fp0, "| folder b own size", st0.st_size, "->", st1.st_size, "mtime moved:", st1.st_mtime_ns != st0.st_mtime_ns)
os.utime(b, ns=(st0.st_atime_ns, st0.st_mtime_ns))
print("b own stat after restoring mtime:", os.stat(b).st_size, os.stat(b).st_mtime_ns == st0.st_mtime_ns)
print("equal with folder b's own time restored:", fingerprint.fingerprint(repo.store, root) == fp0)
s = project_state("chantier", repo, True, None); print("project_state OK, batch", s["batch"]["id"])
