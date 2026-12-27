"""The two cell layout walks with no recorded break: one temporary break each in a built file of out/
(no tracked file touched), the layout walks run on it, the built file restored byte for byte.

Usage: python -I desc3-breaks.py <repo> <log-dir>"""
import os
import pathlib
import subprocess
import sys

repo = pathlib.Path(sys.argv[1])
logs = pathlib.Path(sys.argv[2])
env = dict(os.environ, STUDIO_REQUIRE_CHROMIUM="1")

WIDE_RULE = "min-width: max(8em, min(300px, var(--sphinx-preview-cell-editor-room, 300px)));"
BREAKS = [
    ("narrow-column-not-widened",
     ["out/bundle/preview.css", "out/bundle/extension.js", "out/src/core/preview/styles/tableEditStyles.js"],
     WIDE_RULE, "min-width: 8em;"),
    ("arrow-leaves-cell-from-any-line", ["out/bundle/preview.js"],
     "let w=e.textControls.boundaryNavigation(v,m);",
     'let w=e.textControls.boundaryNavigation(v,m)||(m.key==="ArrowUp"||m.key==="ArrowDown"?{caretPosition:"end"}:null);'),
]

for name, files, old, new in BREAKS:
    originals = {}
    try:
        for file in files:
            path = repo / file
            originals[path] = path.read_bytes()
            count = originals[path].count(old.encode())
            assert count == 1, f"{name}: anchor found {count} times in {file}"
            path.write_bytes(originals[path].replace(old.encode(), new.encode()))
        with open(logs / f"desc3-break-{name}.log", "wb") as out:
            code = subprocess.run("node scripts/node-test.mjs walks out/test/walks/tableCellLayout.test.js",
                                  cwd=repo, env=env, stdout=out, stderr=subprocess.STDOUT, shell=True).returncode
    finally:
        for path, data in originals.items():
            path.write_bytes(data)
    restored = all(path.read_bytes() == data for path, data in originals.items())
    print(f"{name}: walks exit {code}, restored byte for byte: {restored}", flush=True)
