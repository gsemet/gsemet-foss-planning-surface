"""C5, the release rows: `release start|go|published` and the `go` answers that say no. Every
`release` call runs at base first on a copy of the state, then at head: the exit codes compared."""

import json
import shutil
import sys

from h import ch, cr, mk_repo, open_batch, prepared, record, wipe
from st import PR, edit, save

sys.stdout.reconfigure(encoding="utf-8")
repo = mk_repo("c")
open_batch(repo, prepared(repo, "Alpha change"), args=("--budget", 10, "--slots", 4))
ch(repo, "foreman", "transcript", "uuid-f", "--epoch", 1, show=False)
ch(repo, "order", "add", "--note", prepared(repo, "Gamma release"), "--release", show=False)
one, rel = [c["id"] for c in record(repo)["crs"]]
edit(repo, one, status="merged")
ch(repo, "order", "approve", rel, "--note", "tag v1", show=False)
ch(repo, "take", rel, "--epoch", 1, show=False)
n = cr(repo, rel)["lease"]["n"]
keep = repo.parent / "c.state"


def both(*args: object) -> None:
    wipe(keep)
    shutil.copytree(repo / ".agents", keep)
    bc, bout, _ = ch(repo, "release", *args, base=True, show=False)
    wipe(repo / ".agents")
    shutil.copytree(keep, repo / ".agents")
    code, out, _ = ch(repo, "release", *args)
    nexts = [x for x in out if x.startswith("next: ")]
    print(
        f"    base exit {bc} / head exit {code}; next: lines {len(nexts)}"
        f"{'; last line' if nexts and out[-1] == nexts[0] else ''}; "
        f"head minus next: == base (spend line aside): "
        f"{[x for x in out if not x.startswith(('next: ', 'spend'))] == [x for x in bout if not x.startswith('spend')]}"
    )


print("--- start, go (working release CR), published")
both("start", rel, "--lease", n)
both("go", rel, "--note", "tag v1", "--lease", n)
print("--- go answering no: not approved (precondition)")
both("go", rel, "--note", "tag v2", "--lease", n)
print("--- go answering no: budget spent")
edit_data = record(repo)
spent, budget = edit_data.get("spent_usd"), edit_data.get("budget_usd")
edit_data.update(spent_usd=50.0)
save(repo, edit_data)
both("go", rel, "--note", "tag v1", "--lease", n)
d = record(repo)
d["spent_usd"] = spent
save(repo, d)
both("published", rel, "--note", "v1 https://example.com/v1", "--lease", n)
print("--- refused: no --note, lost lease")
both("go", rel, "--lease", n)
both("go", rel, "--note", "tag v1", "--lease", n + 4)
print("--- ready release PR under the grant")
ch(repo, "order", "grant", rel, "--note", "releases=3 fixes=on", show=False)
edit(repo, rel, status="ready", pr=PR.format(2))
both("go", rel, "--note", f"merge {PR.format(2)}")
print("--- fix of the release under the grant")
ch(repo, "order", "add", "--note", prepared(repo, "Delta fix"), "--fix-for", rel, show=False)
fix = record(repo)["crs"][-1]["id"]
print("fix:", fix, cr(repo, fix)["kind"], cr(repo, fix)["status"])
edit(repo, fix, status="ready", pr=PR.format(3))
both("go", fix, "--note", f"merge {PR.format(3)}")
print("--- fix go answering no: fixes not granted")
d = record(repo)
for c in d["crs"]:
    if c.get("grant"):
        c["grant"]["fixes"] = False
save(repo, d)
both("go", fix, "--note", f"merge {PR.format(3)}")
wipe(keep)
