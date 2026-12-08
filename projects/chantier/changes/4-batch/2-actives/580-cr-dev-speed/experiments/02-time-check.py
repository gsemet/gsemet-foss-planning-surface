"""Time each part of `just check` (and `just eval-dry-run`) in a chantier checkout.

Command (from any folder; stdlib only, Python 3.11+):

    python 02-time-check.py <chantier checkout> <output folder> [--skip-dry-run]

Reads: the checkout's `justfile` commands (copied below) and its HEAD sha.
Writes: one scrubbed log per step and `check-parts-<sha>.tsv` in <output folder>.
It changes nothing tracked in the checkout (uv, mypy and pytest write their ignored caches).
Absolute home and checkout paths are replaced before a log is written (public surface).
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

MYPY = "mypy==1.20.0"
RUFF = "ruff@0.17.5"
NODE = "nodejs-wheel==24.19.0"
BIOME = "@biomejs/biome@2.6.7"
WEB = "skills/chantier/scripts/cli/src/chantier/clients/web"

MYPY_CMD = ["uv", "run", "--locked", "--group", "dev", "--with", MYPY, "--with", "types-psutil",
            "mypy"]
STEPS: list[tuple[str, list[str]]] = [
    ("tools-sync", ["uv", "sync", "--locked", "--group", "dev"]),
    ("lint-ruff-format", ["uvx", RUFF, "format", "--check", "skills", "scripts"]),
    ("lint-ruff-check", ["uvx", RUFF, "check", "skills", "scripts"]),
    ("lint-mypy-cold", MYPY_CMD),
    ("lint-mypy-warm", MYPY_CMD),
    ("lint-uv-lock", ["uv", "lock", "--check"]),
    ("lint-biome", ["uvx", "--from", NODE, "npx", "--yes", BIOME, "check", WEB]),
    ("test", ["uv", "run", "--locked", "--group", "dev", "pytest", "-q", "-n", "auto", "--dist",
              "worksteal", "--durations=0", "--durations-min=0"]),
    ("release-notes", ["uv", "run", "--script", "scripts/release_notes.py", "--check"]),
    ("check-whole", ["just", "check"]),
    ("eval-dry-run", ["just", "eval-dry-run"]),
]


def scrubber(checkout: Path):
    """Replace every spelling of the checkout and home folders, longest first."""
    pairs: list[tuple[str, str]] = []
    for folder, label in ((checkout, "<checkout>"), (Path.home(), "<home>")):
        text = str(folder)
        posix = text.replace("\\", "/")
        spellings = [text, posix, text.replace("\\", "\\\\")]
        if len(posix) > 1 and posix[1] == ":":
            spellings.append("/" + posix[0].lower() + posix[2:])
        pairs.extend((s, label) for s in spellings)
    pairs.sort(key=lambda p: len(p[0]), reverse=True)
    user = Path.home().name

    def scrub(line: str) -> str:
        for old, new in pairs:
            at = line.lower().find(old.lower())
            while at >= 0:
                line = line[:at] + new + line[at + len(old):]
                at = line.lower().find(old.lower())
        return line.replace(user, "<user>")

    return scrub


def main() -> int:
    checkout = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    scrub = scrubber(checkout)
    sha = subprocess.run(["git", "-C", str(checkout), "rev-parse", "--short=8", "HEAD"],
                         capture_output=True, text=True, check=True).stdout.strip()
    env = dict(os.environ)
    env.pop("NO_COLOR", None)
    shutil.rmtree(checkout / ".mypy_cache", ignore_errors=True)  # a CR's worktree starts cold
    rows = ["step\tseconds\texit\tstarted_utc"]
    for name, cmd in STEPS:
        if name == "eval-dry-run" and "--skip-dry-run" in sys.argv:
            continue
        started = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        t0 = time.perf_counter()
        exe = shutil.which(cmd[0]) or cmd[0]
        done = subprocess.run([exe, *cmd[1:]], cwd=checkout, env=env, capture_output=True,
                              encoding="utf-8", errors="replace", check=False)
        took = time.perf_counter() - t0
        rows.append(f"{name}\t{took:.1f}\t{done.returncode}\t{started}")
        body = "\n".join(scrub(x) for x in (done.stdout + done.stderr).splitlines())
        head = f"# sha {sha} | {' '.join(cmd)} | {took:.1f} s | exit {done.returncode}"
        (out / f"{name}-{sha}.log").write_text(f"{head}\n{body}\n", encoding="utf-8")
        (out / f"check-parts-{sha}.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
        print(rows[-1], flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
