"""Read-only checks of C1, C2, C9 at the head: SKILL.md paragraph, sizes, settings writes."""

import hashlib
import subprocess
import sys

WT = "C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-688"
HEAD = "a184c684c63b64c60109bc62fcb665ddc1a0362c"
BASE = "938b345fb6a89da83161679f8848bdc0daa7d04a"  # merge base


def git(*args):
    return subprocess.run(
        ["git", "-C", WT, *args], capture_output=True, check=True
    ).stdout.decode("utf-8")


def files(ref):
    return [p for p in git("ls-tree", "-r", "--name-only", ref).splitlines() if p.endswith("SKILL.md")]


def blob(ref, path):
    return git("show", f"{ref}:{path}").replace("\r\n", "\n")


def paragraph(text):
    return [ln for ln in text.split("\n") if ln.startswith("`$CHANTIER` is the CLI")]


print("SKILL.md files at head:", len(files(HEAD)), " at base:", len(files(BASE)))
seen = {}
for path in files(HEAD):
    text = blob(HEAD, path)
    para = paragraph(text)
    defines = len(para)
    digest = hashlib.sha256(para[0].encode()).hexdigest()[:12] if para else "-"
    after = len(text.encode("utf-8"))
    before = len(blob(BASE, path).encode("utf-8")) if path in files(BASE) else 0
    print(
        f"{path}: paragraphs={defines} sha={digest} before={before} after={after} "
        f"delta={after - before} uses_$CHANTIER={'$CHANTIER' in text} "
        f"uvx_from={'uvx --from' in text} uv_run_nosync={'uv run --no-sync --project' in text}"
    )
    if para:
        seen[digest] = para[0]
print("distinct paragraphs:", len(seen))
for digest, para in seen.items():
    print("paragraph", digest, "bytes", len(para.encode()))
    for needle in (
        "skills/chantier/scripts/chantier.py",
        "--sync",
        "--print",
        "uvx --from",
        "uv run --no-sync --project",
        ".git",
    ):
        print(f"  contains {needle!r}: {needle in para}")
    old = paragraph(blob(BASE, "skills/status/SKILL.md"))[0]
    print("old paragraph bytes", len(old.encode()))

added = [
    ln for ln in git("diff", f"{BASE}...{HEAD}", "--", "skills/chantier/scripts/cli/src").splitlines()
    if ln.startswith("+") and not ln.startswith("+++")
]
needles = ("write_text", "write_bytes", "open(", "json.dump", ".write(", "settings", "replace(")
print("added source lines:", len(added))
for n in needles:
    print(f"  added lines with {n!r}:", [ln for ln in added if n in ln])
print("diff names under src:", git("diff", "--name-only", f"{BASE}...{HEAD}", "--", "skills/chantier/scripts/cli/src").split())
