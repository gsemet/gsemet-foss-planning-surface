"""Read-only C1 and C2 at d4fbaed: the paragraph and the SKILL.md sizes against CR-683's head."""

import hashlib
import subprocess

WT = "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-688"
HEAD = "d4fbaed8bb2d386f37e6b8e2e02b5d8917a72de4"
BASE = "4543d9ece585880d514fd0dd005749bbdd8973d6"  # CR-683's head


def git(*args):
    return subprocess.run(["git", "-C", WT, *args], capture_output=True, check=True).stdout


def skills(ref):
    names = git("ls-tree", "-r", "--name-only", ref).decode().splitlines()
    return [p for p in names if p.endswith("SKILL.md")]


seen = {}
print("merge-base:", git("merge-base", BASE, HEAD).decode().strip()[:8])
for path in skills(HEAD):
    after = git("show", f"{HEAD}:{path}")
    before = git("show", f"{BASE}:{path}") if path in skills(BASE) else b""
    text = after.decode("utf-8")
    para = [ln for ln in text.split("\n") if ln.startswith("`$CHANTIER` is the CLI")]
    digest = hashlib.sha256(para[0].encode()).hexdigest()[:12] if para else "-"
    if para:
        seen[digest] = para[0]
    print(
        f"{path}: defines={len(para)} sha={digest} bytes {len(before)} -> {len(after)} "
        f"({len(after) - len(before)}) lines {before.count(10)} -> {after.count(10)} "
        f"uvx_from={'uvx --from' in text} nosync={'uv run --no-sync --project' in text}"
    )
print("distinct paragraphs:", len(seen))
for digest, para in seen.items():
    print(digest, "bytes", len(para.encode()))
    for needle in ("skills/chantier/scripts/chantier.py", "--sync", "--print", "uvx --from", "uv run --no-sync --project"):
        print(f"  {needle!r}: {needle in para}")
