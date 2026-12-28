"""Verifier probe of CR-138: piped output on Windows with the default encoding (no PYTHON* variable)."""

from __future__ import annotations

import shutil
import subprocess
import sys

from probe_okfkb import (
    CR,
    SCRATCH,
    SCRIPTS,
    c_superseded,
    concept,
    delta,
    env,
    put,
    run,
    snap,
    updated_template,
)


def settled(title: str):
    """A knowledge base with nothing to lint and one index to create."""

    def build(kb):
        updated_template(kb)
        put(kb, "concepts/arrow.md", concept(title))
        code, out, err = run("base", "okfkb", "update", str(kb))
        assert code == 0, err
        (kb / "concepts/index.md").unlink()

    return build


def cjk_folder(kb):
    """Nothing to lint, one index to create, in a folder whose name is outside cp1252."""
    updated_template(kb)
    put(kb, "concepts/\u30ad\u30e3/leaf.md", concept("Leaf"))
    code, out, err = run("base", "okfkb", "update", str(kb))
    assert code == 0, err
    (kb / "concepts/\u30ad\u30e3/index.md").unlink()


CASES = {
    "cjk_folder": cjk_folder,
    "arrow_title": settled("Cache \u2192 store"),
    "cjk_title": settled("\u30ad\u30e3\u30c3\u30b7\u30e5"),
    "superseded_link": c_superseded,
}


def call(rev: str, utf8: bool, tool: str, *args: str):
    p = subprocess.run(
        [str(SCRIPTS / f"{tool}.exe"), *args], env=env(rev, utf8), capture_output=True, cwd=str(SCRATCH)
    )
    return p.returncode, p.stdout.decode("utf-8" if utf8 else "cp1252", "replace"), p.stderr.decode("cp1252", "replace")


report = []
for name, build in CASES.items():
    template = SCRATCH / "e" / name / "t" / "kb"
    shutil.rmtree(SCRATCH / "e" / name, ignore_errors=True)
    template.parent.mkdir(parents=True)
    build(template)
    report.append(f"## {name}")
    for tool, pre in (("okfkb", ()), ("okf-schema", ("kb",))):
        for option in ("--check", "--diff"):
            for rev in ("base", "head"):
                for utf8 in (False, True) if tool == "okfkb" else (False,):
                    work = SCRATCH / "e" / name / "w" / "kb"
                    shutil.rmtree(work, ignore_errors=True)
                    shutil.copytree(template, work)
                    before = snap(work, times=False)
                    code, out, err = call(rev, utf8, tool, *pre, "update", str(work), option)
                    trace = [x for x in err.splitlines() if x.startswith("UnicodeEncodeError")]
                    report.append(
                        f"  {rev} {' '.join((tool, *pre))} update {option}"
                        f" [{'PYTHONIOENCODING=utf-8' if utf8 else 'default encoding'}]: exit={code}"
                        f" Would-index={sum(x.startswith('Would index:') for x in out.splitlines())}"
                        f" diff-hunks={out.count(chr(10) + '@@ ')}"
                        f" writes={len(delta(before, snap(work, times=False)))}"
                        f" {trace[-1] if trace else ''}"
                    )
text = "\n".join(report) + "\n"
(CR / "work/verifier/evidence/windows-encoding.txt").write_text(text, encoding="utf-8")
sys.stdout.reconfigure(encoding="utf-8")
print(text)
