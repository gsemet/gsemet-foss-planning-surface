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
    "control": ("src/core/comments/anchoring.ts", "export function lineChangesOf", "export function lineChangesOf", [(WALKS, None)]),
    "headBaseline-006S1": ("src/host-vscode/headBaseline.ts",
        'text = await repository.show("HEAD", uri.fsPath);', 'text = "";', [(WALKS, "walk REVIEW-006 S1")]),
    "rename-003S2": ("src/host-vscode/activation.ts",
        'local: file.oldUri.scheme === "file" && file.newUri.scheme === "file",', "local: false,", [(WALKS, "walk REVIEW-003 S2")]),
    "button-002S1": ("src/page/modules/commentCompose.ts", "rect.bottom + 6", "rect.bottom + 200", [(WALKS, "walk REVIEW-002 S1")]),
    "blank-005S2": ("src/core/comments/inlineThread.ts",
        'line === undefined || line.trim() === "";', "false;", [(WALKS, "walk REVIEW-005 S2")]),
    "reason-001S2": ("src/core/comments/inFileThreads.ts",
        'return ends.length === 0 ? "both markers are missing" : "the start marker is missing";',
        'return "the start marker is missing";', [(WALKS, "walk REVIEW-001 S2")]),
    "sbs-007S2": ("src/session/features/incomingChanges.ts",
        "state.sideBySide = on;\n    this.sideBySideChoices.set(preview.panel, on);\n    if (!on) state.baseline = undefined;\n    else",
        "state.sideBySide = true;\n    this.sideBySideChoices.set(preview.panel, true);\n    if (false) state.baseline = undefined;\n    else",
        [(WALKS, "walk REVIEW-007 S2")]),
    "fix1-lines": ("src/core/comments/anchoring.ts",
        '(after ??= textAfter())[at - 1] === "\\n") ? 1 : 0;', '(after ??= textAfter())[at - 1] === "\\n") ? 0 : 0;',
        [(WALKS, "walk REVIEW-003 S1"), ("out/test/core/comments/anchoring.test.js", "lines typed or removed at the start")]),
    "fix2-insert-point": ("src/page/modules/commentPlan.ts", '"[data-sphinx-preview-included], .sphinx-preview-insert-point, "',
        '"[data-sphinx-preview-included], "', [(WALKS, "walk REVIEW-005 S3"), ("out/test/page/modules/commentDocumentThreads.test.js", "controls of edit mode between the markers")]),
    "skill-no-wait": ("skills/review/SKILL.md", "**stream wait**. Start `uv run", "**stream wait**. Start `uvx",
        [(SKILL, "REVIEW-008")]),
    "skill-no-oneshot": ("skills/review/SKILL.md", "**one-shot wait**. Run `uv run", "**one-shot wait**. Run `uvx",
        [(SKILL, None)]),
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
