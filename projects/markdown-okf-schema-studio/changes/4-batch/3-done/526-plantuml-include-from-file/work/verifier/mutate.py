"""CR-526 Verifier: mutate the compiled head code (in the detached base tree) and run the changed tests.

usage: python -I mutate.py <tree built with the head's src and test>
Each mutation edits one file under out/src, runs the five changed test files, then restores the file.
"""
import io
import os
import subprocess
import sys

tree = os.path.abspath(sys.argv[1])
TESTS = [
    "out/test/core/render/plantUmlFile.test.js",
    "out/test/core/render/renderPipeline.test.js",
    "out/test/node-services/renderWorker.test.js",
    "out/test/session/diagReq.plantuml.requirements.test.js",
    "out/test/session/readOnlyImagesSession.test.js",
]
RENDERING = "out/src/session/features/rendering.js"
CALL = "        manager.plantUml.rememberRenderBases(preview, result.stage);\n"


def replace_once(text, old, new):
    assert text.count(old) == 1, (old, text.count(old))
    return text.replace(old, new)


def move_call(text, anchor, after):
    """Takes the call out and puts it before (or after) the one line that holds `anchor` in showPreview."""
    text = replace_once(text, CALL, "")
    start = text.index("    async showPreview(preview, result) {")
    lines = text[start:].split("\n")
    hits = [i for i, line in enumerate(lines) if anchor in line]
    assert hits, anchor
    lines.insert(hits[0] + (1 if after else 0), CALL.rstrip("\n"))
    return text[:start] + "\n".join(lines)


def before_second_check(text):
    text = replace_once(text, CALL, "")
    start = text.index("    async showPreview(preview, result) {")
    first = text.index("        if (!this.isShowable(preview, result)) {", start)
    second = text.index("        if (!this.isShowable(preview, result)) {", first + 1)
    return text[:second] + CALL + text[second:]


MUTATIONS = [
    ("M1 showPreview no longer remembers the bases", RENDERING, lambda t: replace_once(t, CALL, "")),
    ("M2 remembered after the page got its HTML (after assignWebviewHtml)", RENDERING,
     lambda t: move_call(t, "this.assignWebviewHtml(preview, html);", True)),
    ("M3 remembered before the second isShowable check", RENDERING, before_second_check),
    ("M4 remembered after the first isShowable check, before the first await", RENDERING,
     lambda t: move_call(t, "const localResourceRoots = await", False)),
    ("M5 rememberRenderBases does nothing", "out/src/session/features/plantUml.js",
     lambda t: replace_once(t, "            preview.plantUml.issuedIds.remember(base);\n", "")),
    ("M6 the normalizer lists no base", "out/src/core/render/mystNormalize.js",
     lambda t: replace_once(t, "plantUmlBases.add(node.data.plantUmlBase);", "")),
    ("M7 the stage never takes the bases of the worker render", "out/src/core/render/renderPipeline.js",
     lambda t: replace_once(t, "            stage.plantUmlBases = rendered.plantUmlBases;\n", "")),
    ("M8 the source render drops the bases", "out/src/core/render/renderPipeline.js",
     lambda t: replace_once(t, "        plantUmlBases: rendered.plantUmlBases,\n", "        plantUmlBases: [],\n")),
    ("M9 a document switch keeps the accepted ids", "out/src/session/previewManager.js",
     lambda t: replace_once(t, "session.plantUml.issuedIds.clear();", "")),
]


def run():
    result = subprocess.run(
        ["fnm", "exec", "--using=24", "--", "node", "--import", "./scripts/register-myst-patches.mjs", "--test",
         "--test-reporter=spec", *TESTS],
        cwd=tree, capture_output=True, timeout=300,
    )
    out = result.stdout.decode("utf-8", "replace")
    summary = [line for line in out.splitlines() if line.startswith(("ℹ tests", "ℹ pass", "ℹ fail"))]
    failed = []
    for line in out.splitlines():
        stripped = line.strip()
        if stripped.startswith("✖ ") and not stripped.startswith("✖ failing tests"):
            name = stripped[2:].rsplit(" (", 1)[0]
            if name not in failed:
                failed.append(name)
    return result.returncode, summary, failed


sys.stdout.reconfigure(encoding="utf-8")
for title, relative, mutate in MUTATIONS:
    target = os.path.join(tree, relative)
    original = io.open(target, "r", encoding="utf-8", newline="").read()
    try:
        io.open(target, "w", encoding="utf-8", newline="").write(mutate(original))
        code, summary, failed = run()
    finally:
        io.open(target, "w", encoding="utf-8", newline="").write(original)
    print(f"== {title} [{relative}]")
    print(f"   exit={code} {' | '.join(summary)}")
    for name in failed:
        print(f"   failed: {name}")
    print(f"   {'CAUGHT' if code != 0 else 'NOT CAUGHT'}")
code, summary, failed = run()
print(f"== restored: exit={code} {' | '.join(summary)}")
