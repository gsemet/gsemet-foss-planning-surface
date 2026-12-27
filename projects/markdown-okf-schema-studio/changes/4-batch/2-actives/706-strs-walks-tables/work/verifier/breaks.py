"""C4: one temporary break per broken file, the table walks run on it, the file restored byte for byte.

Usage: python -I breaks.py <repo> <log-dir>"""
import hashlib
import pathlib
import subprocess
import sys

repo = pathlib.Path(sys.argv[1])
logs = pathlib.Path(sys.argv[2])

BREAKS = [
    ("tab-ignores-shift", "src/page/features/tableCellEditor.ts",
     "tabThroughTableCells(edit, Boolean(event.shiftKey));", "tabThroughTableCells(edit, false);"),
    ("drop-off-by-one", "src/page/features/tableRowMove.ts",
     "if (moved.index < to) to -= 1;", "if (moved.index < to) to -= 2;"),
    ("list-table-cell-uppercased", "src/page/modules/tableConversion.ts",
     'rows.push([(start[4] ?? "").trim()]);', 'rows.push([(start[4] ?? "").trim().toUpperCase()]);'),
    ("insert-one-row-short", "src/page/modules/tableEditActions.ts",
     "for (let index = 1; index < rows; index += 1) lines.push", "for (let index = 2; index < rows; index += 1) lines.push"),
]


def run(command, log):
    with open(log, "wb") as out:
        return subprocess.run(command, cwd=repo, stdout=out, stderr=subprocess.STDOUT, shell=True).returncode


for name, file, old, new in BREAKS:
    path = repo / file
    original = path.read_bytes()
    assert original.count(old.encode()) == 1, f"{name}: anchor found {original.count(old.encode())} times"
    try:
        path.write_bytes(original.replace(old.encode(), new.encode()))
        built = run("npm run compile && npm run bundle", logs / f"break-{name}-build.log")
        walked = run("node scripts/node-test.mjs walks out/test/walks/tables.test.js", logs / f"break-{name}.log") \
            if built == 0 else None
    finally:
        path.write_bytes(original)
    same = hashlib.sha256(path.read_bytes()).hexdigest() == hashlib.sha256(original).hexdigest()
    print(f"{name}: {file}: build exit {built}, walks exit {walked}, restored byte for byte: {same}", flush=True)

print("rebuild of the restored sources: exit", run("npm run compile && npm run bundle", logs / "rebuild.log"))
