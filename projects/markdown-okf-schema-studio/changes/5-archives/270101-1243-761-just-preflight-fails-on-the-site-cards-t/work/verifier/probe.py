"""Verifier probe for C2, C3 and C4: targeted tests with and without the .vscodeignore lines.

Restores .vscodeignore byte for byte. Logs go to ./evidence/ with the home folder masked.
"""

import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path

WORKTREE = Path(sys.argv[1])
OUT = Path(__file__).resolve().parent / "evidence"
OUT.mkdir(exist_ok=True)
IGNORE = WORKTREE / ".vscodeignore"
CARDS, CHUNKS = "out/site-cards/**", "out/requirements-chunks/**"
USER = Path.home().name


def mask(text: str) -> str:
    return re.sub(re.escape(USER), "user", text, flags=re.IGNORECASE)


def run(log: str, title: str, command: list[str]) -> int:
    done = subprocess.run(command, cwd=WORKTREE, capture_output=True, text=True, encoding="utf-8", errors="replace")
    body = f"# {title}\n# {' '.join(command)}\n{done.stdout}{done.stderr}\nexit={done.returncode}\n"
    (OUT / log).write_text(mask(body), encoding="utf-8")
    keep = [line for line in mask(body).splitlines() if re.search(r"^# |^. |tests |pass |fail |exit=|must exclude|^\s+\+ |unexpected entry|package content check", line)]
    print("\n".join(keep[:24]))
    return done.returncode


NODE = ["fnm", "exec", "--", "node", "--test"]
CONTRACT = NODE + ["--test-name-pattern=CR 135: the VSIX leaves out|vscodeignore contract fails", "out/test/security/package-contract.test.js"]
BUILT = NODE + ["--test-name-pattern=the bundle step writes the files", "out/test/security/builtPackage.test.js"]

original = IGNORE.read_bytes()


def without(*patterns: str) -> None:
    lines = original.splitlines(keepends=True)
    kept = [line for line in lines if line.strip().decode() not in patterns]
    assert len(kept) == len(lines) - len(patterns), "a line to remove is missing"
    IGNORE.write_bytes(b"".join(kept))


try:
    run("contract-with.log", "package-contract, both lines", CONTRACT)
    run("built-with.log", "builtPackage, both lines", BUILT)
    without(CARDS)
    run("contract-without-cards.log", "package-contract, no site-cards line", CONTRACT)
    without(CHUNKS)
    run("contract-without-chunks.log", "package-contract, no requirements-chunks line", CONTRACT)
    without(CARDS, CHUNKS)
    run("contract-without-both.log", "package-contract, neither line", CONTRACT)
    run("built-without-both.log", "builtPackage, neither line", BUILT)
finally:
    IGNORE.write_bytes(original)
    print("restored:", IGNORE.read_bytes() == original)

# The content check of the real VSIX, then of a copy holding the two card templates of the worktree.
vsix = WORKTREE / "out/reports/package/markdown-okf-schema-studio.vsix"
check = ["uv", "run", "--no-sync", "python", "scripts/package_content_check.py", "--vsix"]
run("content-real.log", "content check of the packaged VSIX", check + [str(vsix)])
scratch = Path(__file__).resolve().parents[1] / "scratch" / "verifier-with-cards.vsix"
scratch.write_bytes(vsix.read_bytes())
with zipfile.ZipFile(scratch, "a") as archive:
    for name in ("area-area.html", "areas-card.html"):
        archive.write(WORKTREE / "out/site-cards" / name, f"extension/out/site-cards/{name}")
run("content-with-cards.log", "content check of a copy with the two templates added", check + [str(scratch)])
os.remove(scratch)
