"""CR-531 verifier probe: a scratch copy of the planning surface, links under 4-batch/3-done/<cr>/work/scratch/b/."""
import os, shutil, subprocess, sys, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIVE = Path("~/Projets/gsemet-foss-planning-surface/projects/chantier")
SURF = HERE / "surface"
PROJ = SURF / "projects" / "chantier"
OUT = HERE / "outside"

def ign(d, names):
    # skip scratch folders and the archives' and trash's depth (copied shallow below)
    return [n for n in names if n == "scratch" or n.endswith(".lock")]

def setup():
    if SURF.exists():
        shutil.rmtree(SURF)
    PROJ.mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(SURF)], check=True)
    for f in ("chantier.yaml", "project.md"):
        shutil.copy2(LIVE / f, PROJ / f)
    src = LIVE / "changes"
    dst = PROJ / "changes"
    dst.mkdir()
    for entry in src.iterdir():
        if entry.name in ("5-archives", "6-trash"):
            (dst / entry.name).mkdir()
            for sub in entry.iterdir():
                if sub.is_dir():
                    (dst / entry.name / sub.name).mkdir()
        elif entry.is_dir():
            shutil.copytree(entry, dst / entry.name, ignore=ign)
        elif not entry.name.endswith(".lock"):
            shutil.copy2(entry, dst / entry.name)
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "nm" / "pkg").mkdir(parents=True)
    (OUT / "nm" / "pkg" / "index.js").write_text("x", encoding="utf-8")
    (OUT / "big").mkdir()
    for i in range(1000):
        (OUT / "big" / f"n{i}.js").write_bytes(b"")
    (OUT / "gone").mkdir()

def junction(link, target):
    subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)], check=True, capture_output=True)

setup()
sys.path.insert(0, str(HERE))
from chantier.core.repo import Repo
from chantier.board import fingerprint, griller_files
from chantier.board.state import project_state
from chantier.core.errors import ChantierError
from chantier.lifecycle.stages import drop_links

repo = Repo.find(cwd=SURF, project=str(PROJ), readonly=True)
store = repo.store
root = repo.changes
done = root / "4-batch" / "3-done"
cr = sorted(p for p in done.iterdir() if p.is_dir())[0]
b = cr / "work" / "scratch" / "b"
b.mkdir(parents=True)
(b / "keep.md").write_text("k", encoding="utf-8")
rel_b = Path(os.path.relpath(b, store.root)).as_posix()
print("CR folder:", cr.name, "| rel:", rel_b)

fp0 = fingerprint.fingerprint(store, root)
st0 = os.stat(b)
print("fingerprint without link:", fp0)

junction(b / "node_modules", OUT / "big")      # junction out, 1000 files
os.symlink(OUT / "nm", b / "sym_out", target_is_directory=True)  # dir symlink out
junction(b / "dangling", OUT / "gone")         # junction to be made dangling
os.symlink(OUT / "nm" / "pkg" / "index.js", b / "file_out.js")   # file symlink out
(b / "inner").mkdir(); (b / "inner" / "t.md").write_text("t", encoding="utf-8")
junction(b / "in_link", b / "inner")           # junction that stays inside
(OUT / "gone").rmdir()
st1 = os.stat(b)
print("folder b own stat before/after links: size", st0.st_size, st1.st_size, "mtime changed:", st0.st_mtime_ns != st1.st_mtime_ns)

try:
    fp1 = fingerprint.fingerprint(store, root)
    print("fingerprint with links: OK, no error")
except Exception as e:
    print("fingerprint with links: ERROR", type(e).__name__, e); fp1 = None
os.utime(b, ns=(st0.st_atime_ns, st0.st_mtime_ns))
# remove the in-root link and inner folder to compare only links out
fp2 = fingerprint.fingerprint(store, root)
print("fingerprint with links, folder time restored == without (expected differs only by inner/in_link):", fp2 == fp0)
try:
    s = project_state("chantier", repo, True, None)
    print("project_state: OK, batch:", (s.get("batch") or {}).get("id"))
except Exception as e:
    print("project_state: ERROR", type(e).__name__, e)

print("walk:")
for f, d, n in store.walk(rel_b):
    print("  ", f, sorted(d), sorted(n))
print("listdir:", store.listdir(rel_b))
print("glob *:", store.glob(rel_b, "*"))
for name in ("node_modules", "sym_out", "dangling", "file_out.js", "node_modules/n1.js", "sym_out/pkg/index.js"):
    r = f"{rel_b}/{name}"
    res = [store.exists(r), store.is_dir(r), store.is_file(r), store.stat(r), store.glob(r, "*"), list(store.walk(r))]
    errs = []
    for call in (store.read_text, store.read_bytes, store.listdir):
        try:
            call(r); errs.append("no error")
        except FileNotFoundError:
            errs.append("FileNotFoundError")
        except ChantierError as e:
            errs.append(f"ChantierError {e}")
    print(f"read {name}: exists/is_dir/is_file/stat/glob/walk={res} read_text/read_bytes/listdir={errs}")
for name in ("node_modules/x.md", "sym_out/x.md", "file_out.js"):
    r = f"{rel_b}/{name}"
    for wname, w in (("write_text", lambda r: store.write_text(r, "x")), ("remove", store.remove), ("make_folder", lambda r: store.make_folder(r, True))):
        try:
            w(r); print(f"write {wname} {name}: NOT REFUSED")
        except ChantierError as e:
            print(f"write {wname} {name}: refused: {e} (code {e.code})")
print("in_link listed, read through:", store.is_dir(f"{rel_b}/in_link"), store.read_text(f"{rel_b}/in_link/t.md"))
print("outside big count:", len(list((OUT / "big").iterdir())), "nm file:", (OUT / "nm/pkg/index.js").read_text())

# Griller scan
lst = griller_files.listing(cr)
print("griller listing under work/scratch:", sorted(k for k in lst if k.startswith("work/")))
(cr / "new.md").write_text("n", encoding="utf-8")
left = griller_files.clean(cr, lst, 0)
print("griller clean: new.md removed:", not (cr / "new.md").exists(), "| target files after:", len(list((OUT/'big').iterdir())), (OUT/"nm/pkg/index.js").exists(), "| links still there:", all(os.path.lexists(b / n) for n in ("node_modules","sym_out","dangling","file_out.js","in_link")))

# drop_links (the move's cleanup) on this folder, direct
print("links found:", store.links(Path(os.path.relpath(cr, store.root)).as_posix()))
