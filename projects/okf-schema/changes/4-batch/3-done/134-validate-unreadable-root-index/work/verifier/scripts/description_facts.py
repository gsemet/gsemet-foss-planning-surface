"""Check the stated facts of the posted PR body that verify.md does not already prove.

Usage: <head venv python> description_facts.py <scratch dir> <worktree>
Prints a transcript with relative paths only.
"""

import pathlib
import shutil
import subprocess
import sys

scratch = pathlib.Path(sys.argv[1])
worktree = pathlib.Path(sys.argv[2])
tool = pathlib.Path(sys.executable).with_name("okf-schema.exe")
CODES = ("[W25]", "[W26]", "[W27]", "[W28]")
failed = 0


def check(label, ok):
    global failed
    failed += not ok
    print(f"  {'ok  ' if ok else 'FAIL'} {label}")


def run(cwd, *args):
    done = subprocess.run(
        [str(tool), *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8"
    )
    out = done.stdout + done.stderr
    if "Traceback (most recent call last)" in out:
        out = "Traceback (most recent call last): [frames cut]\n" + out.rstrip().splitlines()[-1]
    for folder in (cwd, worktree):
        out = out.replace(str(folder) + "\\", "")
    shown = " ".join(args)
    print(f"$ okf-schema {shown}\n{out.rstrip()}\n[exit {done.returncode}]")
    return done.returncode, out


def bundle(name, files):
    root = scratch / name
    shutil.rmtree(root, ignore_errors=True)
    for rel, text in files.items():
        path = root / "kb" / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))
    return root


CONCEPT = "---\ntype: Note\ntitle: A\ndescription: A.\n---\n\nText.\n"

print("== link in a code block indented by four spaces")
root = bundle("indented", {"a.md": CONCEPT, "index.md": "# Contents\n\n    [A](a.md)\n"})
code, out = run(root, "validate", "--path", "kb")
check("no W27: the indented link counts", "[W27]" not in out and code == 0)

print("== image only")
root = bundle("image", {"a.md": CONCEPT, "index.md": "# Contents\n\n![A](a.md)\n"})
code, out = run(root, "validate", "--path", "kb")
check("W27: an image is not a link", "[W27]" in out)

print("== byte order mark")
index = "# Contents\n\n- [A](a.md)\n"
root = bundle("bom-block", {"a.md": CONCEPT, "index.md": '\ufeff---\nokf_version: "0.3"\n---\n\n' + index})
code, out = run(root, "validate", "--path", "kb")
check("BOM before a block: W25", "[W25]" in out)
root = bundle("bom-none", {"a.md": CONCEPT, "index.md": "\ufeff" + index})
code, out = run(root, "validate", "--path", "kb")
check("BOM with no block: no W25", "[W25]" not in out)

print("== block never closed")
root = bundle("open-key", {"a.md": CONCEPT, "index.md": '---\nokf_version: "0.3"\n\n' + index})
code, out = run(root, "validate", "--path", "kb")
check("key line after '---': W25", "[W25]" in out)
root = bundle("open-rule", {"a.md": CONCEPT, "index.md": "---\n\n" + index})
code, out = run(root, "validate", "--path", "kb")
check("no key line: no W25", "[W25]" not in out)

print("== concept with a date that does not exist")
bad = "---\ntype: Note\ntitle: A\ndescription: A.\ndate: 2026-13-45\n---\n\nText.\n"
root = bundle("concept-date", {"a.md": bad, "index.md": index})
code, out = run(root, "validate", "--path", "kb")
check("traceback ValueError", "Traceback" in out and "ValueError" in out and code != 0)

print("== every bundle under examples/")
roots = sorted(
    {p.parent for p in (worktree / "examples").rglob("index.md") if "dist" not in p.parts}
)
tops = [r for r in roots if not any(other != r and r.is_relative_to(other) for other in roots)]
for top in tops:
    rel = top.relative_to(worktree).as_posix()
    done = subprocess.run(
        [str(tool), "validate", "--path", rel],
        cwd=worktree, capture_output=True, text=True, encoding="utf-8",
    )
    out = done.stdout + done.stderr
    last = out.replace(str(worktree) + "\\", "").rstrip().splitlines()[-1]
    check(
        f"{rel}: none of W25-W28 ({last})",
        not any(c in out for c in CODES) and "Traceback" not in out,
    )

print(f"failed: {failed}")
