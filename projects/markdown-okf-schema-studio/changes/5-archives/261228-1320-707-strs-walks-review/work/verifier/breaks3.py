"""Breaks one thing at a time in the exported tree, rebuilds, runs the named tests, puts the file back.

python -I breaks.py <exported tree> [break name...]
"""
import os
import subprocess
import sys

tree = sys.argv[1]
WALKS = "out/test/walks/review.test.js"
SKILL = "out/test/core/comments/reviewSkillReply.test.js"
# name: (file, old, new, [(test file, test name pattern)])
BREAKS = {
    "order-007S1": ("src/page/modules/sideBySide.ts", "element.appendChild(left);\n    element.appendChild(right);", "element.appendChild(right);\n    element.appendChild(left);", [(WALKS, "walk REVIEW-007 S1")]),
}


def run(command):
    return subprocess.run(command, cwd=tree, capture_output=True, encoding="utf-8", errors="replace", shell=True,
                          env={**os.environ, "STUDIO_REQUIRE_CHROMIUM": "1"})


for name in sys.argv[2:] or BREAKS:
    path, old, new, tests = BREAKS[name]
    full = os.path.join(tree, path)
    original = open(full, "rb").read()
    text = original.decode("utf-8")
    print(f"===== {name}: {path}", flush=True)
    if text.count(old) != 1:
        print(f"  NOT APPLIED: {text.count(old)} occurrences of {old!r}")
        continue
    try:
        open(full, "wb").write(text.replace(old, new).encode("utf-8"))
        if path.startswith("src/"):
            built = run("fnm exec -- npm run compile && fnm exec -- npm run bundle")
            if built.returncode:
                print("  BUILD FAILED", built.stdout[-2000:], built.stderr[-2000:])
                continue
        for test_file, pattern in tests:
            option = f'--test-name-pattern="{pattern}"' if pattern else ""
            result = run(f'fnm exec -- node --import ./scripts/register-myst-patches.mjs --test --test-reporter=spec {option} "{test_file}"')
            lines = (result.stdout + result.stderr).splitlines()
            summary = [line for line in lines if line.startswith(("ℹ tests", "ℹ pass", "ℹ fail", "ℹ skipped"))]
            print(f"  {test_file} [{pattern}] exit {result.returncode}: {'; '.join(summary)}")
            shown = [line.strip() for line in lines if line.strip().startswith(("✖", "AssertionError", "Error:", "review skill"))
                     or "[ERR_ASSERTION]" in line or "Timeout" in line]
            for line in list(dict.fromkeys(shown))[:14]:
                print("    " + line[:240])
    finally:
        open(full, "wb").write(original)
