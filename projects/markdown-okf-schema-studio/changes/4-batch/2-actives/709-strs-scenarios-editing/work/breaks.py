"""Proves that tests fail when the behaviour they cover is broken.

Usage: python -I breaks.py <worktree> <spec.py>

<spec.py> defines BREAKS, a list of (name, source file, old text, new text, [test files under test/]).
old and new may be lists, applied together. Each break is applied to the source, compiled, tested and reverted; the failing assertions are printed.
"""
import pathlib
import re
import subprocess
import sys

worktree = pathlib.Path(sys.argv[1])
spec: dict = {}
exec(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8"), spec)
ANSI = re.compile(r"\x1b\[[0-9;]*m")


def run(command: str) -> tuple[int, str]:
    done = subprocess.run(command, shell=True, cwd=worktree, capture_output=True, timeout=600)
    return done.returncode, ANSI.sub("", (done.stdout + done.stderr).decode("utf-8", "replace"))


for name, source, old, new, tests in spec["BREAKS"]:
    path = worktree / source
    original = path.read_bytes()
    text = original.decode("utf-8")
    pairs = list(zip(old, new)) if isinstance(old, list) else [(old, new)]
    broken = text
    bad = None
    for before, after in pairs:
        before = before.replace("\n", "\r\n") if "\r\n" in text else before
        after = after.replace("\n", "\r\n") if "\r\n" in text else after
        if broken.count(before) != 1:
            bad = broken.count(before)
            break
        broken = broken.replace(before, after)
    if bad is not None:
        print(f"== {name}: SKIPPED, the text occurs {bad} times in {source}")
        continue
    try:
        path.write_bytes(broken.encode("utf-8"))
        code, output = run("fnm exec -- npm run compile")
        if code != 0:
            errors = [line for line in output.splitlines() if "error" in line][:3]
            print(f"== {name}: compile failed: {errors}")
        files = " ".join("out/test/" + test.removesuffix(".ts") + ".js" for test in tests)
        code, output = run(f"fnm exec -- node --import ./scripts/register-myst-patches.mjs --test --test-timeout=60000 {files}")
        print(f"== {name}: {'STILL PASSES' if code == 0 else 'fails'}")
        tail = output.split("failing tests:", 1)
        if code != 0 and len(tail) == 2:
            for block in re.split(r"\n(?=test at )", tail[1].strip())[:12]:
                lines = [line.strip() for line in block.splitlines()]
                title = next((line for line in lines if line.startswith("\u2716")), "")
                start = next((i for i, line in enumerate(lines) if "Error" in line), None)
                detail = ""
                if start is not None:
                    picked = [line for line in lines[start:start + 5] if line and not line.startswith("at ")]
                    detail = " | ".join(picked)[:200]
                print(f"   {title[:110]} :: {detail}")
    finally:
        path.write_bytes(original)

run("fnm exec -- npm run compile")
