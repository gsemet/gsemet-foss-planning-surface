"""Verifier: ``okf-schema index --path`` gives the same files, output and exit codes at base and head.

Reads the inputs left by probe_okfkb.py (``d/<case>/t/kb``) and runs the command twice on a copy.
"""

from __future__ import annotations

import shutil
import sys

from probe_okfkb import CR, SCRATCH, delta, run, snap


def main() -> None:
    lines = []
    for case in sorted(p.name for p in (SCRATCH / "d").iterdir()):
        results = {}
        for rev in ("base", "head"):
            work = SCRATCH / "d" / case / "w" / "kb"
            shutil.rmtree(work, ignore_errors=True)
            shutil.copytree(SCRATCH / "d" / case / "t" / "kb", work)
            before = snap(work, times=False)
            outs = [run(rev, "okf-schema", "index", "--path", str(work)) for _ in range(2)]
            results[rev] = (outs, snap(work, times=False), len(delta(before, snap(work, times=False))))
        base, head = results["base"], results["head"]
        lines.append(
            f"{case}: exits base={[o[0] for o in base[0]]} head={[o[0] for o in head[0]]}"
            f" files-changed={base[2]}/{head[2]} same-output={base[0] == head[0]} same-files={base[1] == head[1]}"
        )
    text = "\n".join(lines) + "\n"
    (CR / "work/verifier/evidence/index-base-head.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
