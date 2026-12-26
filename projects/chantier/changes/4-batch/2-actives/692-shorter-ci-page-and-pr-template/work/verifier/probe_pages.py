"""Verifier probe: help pages and their bytes (LF), from the checkout given as argument.

`python probe_pages.py <checkout> <out folder>`: run with `--directory <scratch project>`.
"""

import contextlib
import io
import sys
from pathlib import Path

checkout, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
sys.path.insert(0, str(checkout / "skills/chantier/scripts/cli/src"))

import chantier  # noqa: E402
from chantier.cli import main  # noqa: E402

assert Path(chantier.__file__).is_relative_to(checkout), chantier.__file__
SKILL = str(checkout / "skills/chantier")
out_dir.mkdir(parents=True, exist_ok=True)


def page(host: str, *topics: str) -> None:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = main(["--skill", SKILL, "help", *topics, "--host", host])
        except SystemExit as e:
            code = e.code
    text = out.getvalue()
    (out_dir / f"{'+'.join(topics)}.{host}.txt").write_bytes(text.encode("utf-8"))
    files = [x.split()[1] for x in text.splitlines() if x.startswith("--- ")]
    print(f"help {' '.join(topics)} [{host}]: exit={code} bytes={len(text.encode('utf-8'))} readings={files}")


for h in ("claude", "copilot", "t3code"):
    for t in ("ci", "ci-beside-gate", "ci-no-check"):
        page(h, t)
page("claude", "pr-template")
page("claude", "pr-template", "pr-template-body")
page("claude", "pr-template-body")
page("claude", "own-pr-template")
