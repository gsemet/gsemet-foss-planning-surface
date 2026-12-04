"""The move's cleanup on the scratch copy: drop_links removes every link, never its target."""
import os
from pathlib import Path
HERE = Path(__file__).resolve().parent
PROJ = HERE / "surface" / "projects" / "chantier"; OUT = HERE / "outside"
from chantier.core.repo import Repo
from chantier.lifecycle.stages import drop_links
repo = Repo.find(cwd=HERE / "surface", project=str(PROJ), readonly=True)
cr = sorted(p for p in (repo.changes/"4-batch"/"3-done").iterdir() if p.is_dir())[0]
b = cr/"work"/"scratch"/"b"
print("before:", sorted(os.listdir(b)))
print("drop_links ->", drop_links(repo, cr))
print("after:", sorted(os.listdir(b)), "| inner/t.md:", (b/"inner"/"t.md").read_text(), "| keep.md:", (b/"keep.md").read_text())
print("targets: big", len(os.listdir(OUT/"big")), "files; nm/pkg/index.js:", (OUT/"nm"/"pkg"/"index.js").read_text())
