import sys, os
from pathlib import Path
proj = Path(sys.argv[1]); os.chdir(proj)
sys.path.insert(0, str(Path(sys.argv[2]) / "skills/chantier/scripts/cli/src"))
from chantier.core.repo import Repo
from chantier.hub import batch_prs
from chantier.hub.watch import Watch
from chantier import __version__
bp = proj / ".agents/changes/4-batch/batch.json"
good = bp.read_text()
repo = Repo.find()
w = Watch(repo, 0, __version__)
for label, text in (("readable running batch", good), ("not valid JSON", "{not json")):
    bp.write_text(text)
    w.batch_at = None
    w._flight(1000.0)
    try:
        r = batch_prs.read_followed(repo); rf = "batch" if r else "None"
    except Exception as e:
        rf = f"raises ChantierError: {e}"
    print(f"{label}: watcher in_flight={w.in_flight}; read_followed -> {rf}; followed_batch -> {batch_prs.followed_batch(repo) and 'batch'}")
bp.write_text(good)
w.close()
