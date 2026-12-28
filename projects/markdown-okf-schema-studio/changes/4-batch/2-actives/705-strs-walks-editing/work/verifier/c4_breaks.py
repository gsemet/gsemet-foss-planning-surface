"""Apply one temporary break at a time to the scratch copy (argv[1]), build, run one walk, restore."""
import os, pathlib, re, subprocess, sys, shutil

copy = pathlib.Path(sys.argv[1])
only = sys.argv[2:]
E, P = "editing.test.js", "editing-palette.test.js"
BREAKS = [
    ("001-S1 ticked box writes [ ] back", E, "a click ticks a task",
     [("src/core/render/checkboxMarkers.ts", 'replacement: checked ? "x" : " ",', 'replacement: " ",')]),
    ("002-S2 reload forgets edit mode", E, "a page that reloads keeps edit mode",
     [("src/page/runtime.ts", "? saved?.editMode === true", "? false")]),
    ("002-S2 new preview in last chosen mode", E, "a page that reloads keeps edit mode",
     [("src/page/features/editMode.ts", "applyEditMode(nextEditMode);\n",
       'applyEditMode(nextEditMode);\n        localStorage.setItem("last-edit", String(nextEditMode));\n'),
      ("src/page/runtime.ts", "? saved?.editMode === true",
       '? (saved?.documentId !== undefined ? saved.editMode === true : localStorage.getItem("last-edit") === "true")')]),
    ("004-S2 no save on blur nor flush", E, "text typed just before a link",
     [("src/page/features/blockSourceEditor.ts", 'traceBlur("commit");\n      blockEditor.saveBlockEdit();', 'traceBlur("commit");'),
      ("src/page/features/blockEditor.ts", "flushed = postBlockEditSave(true) === true;", "flushed = false;")]),
    ("004-S2 no flush on document switch", E, "text typed just before a link",
     [("src/session/previewManager.ts",
       '.then(() => this.edits.flushPageEdits(session))\n      .catch((error: unknown) => this.host.logger.error("Failed to flush the open editor before the switch."',
       '.then(() => undefined)\n      .catch((error: unknown) => this.host.logger.error("Failed to flush the open editor before the switch."')]),
    ("009-S1 each autosave its own undo step", E, "an edit of a CRLF document",
     [("src/session/features/blockEdits.ts", '? "join" : "start"', '? "start" : "start"')]),
    ("013-S1 other path form in image reference", P, "Image asks a file dialog",
     [("src/core/mapping/imageReference.ts", 'const posix = relative.split(flavour.sep).join("/");',
       'const posix = "./" + relative.split(flavour.sep).join("/");')]),
    ("015-S1 Enter does not run the lit command", P, "a slash lists the commands",
     [("src/page/modules/slashMenu.ts", 'if (key === "Enter" || key === "Tab") {', 'if (key === "Tab") {')]),
    ("010-S1 copy is the browser's plain text", E, "a copied selection is the Markdown",
     [("src/page/features/rawCopy.ts", 'event.clipboardData.setData("text/plain", markdown);',
       'event.clipboardData.setData("text/plain", range.toString());')]),
]

def run(cmd, log, env=None):
    with open(copy / log, "w", encoding="utf-8") as out:
        return subprocess.run(cmd, cwd=copy, stdout=out, stderr=subprocess.STDOUT, shell=True, env=env).returncode

env = dict(os.environ, STUDIO_REQUIRE_CHROMIUM="1")
for name, suite, pattern, edits in BREAKS:
    if only and not any(o in name for o in only):
        continue
    originals = {}
    try:
        for rel, old, new in edits:
            f = copy / rel
            text = originals.setdefault(f, f.read_bytes()) and f.read_bytes().decode("utf-8")
            crlf = "\r\n" in text
            norm = text.replace("\r\n", "\n")
            assert norm.count(old) == 1, f"{name}: {rel}: found {norm.count(old)} times"
            norm = norm.replace(old, new)
            f.write_bytes((norm.replace("\n", "\r\n") if crlf else norm).encode("utf-8"))
        b = run("fnm exec --using=24 -- npm run compile && fnm exec --using=24 -- npm run bundle", "c4-build.log", env)
        if b:
            print(f"{name}: BUILD FAILED", (copy / "c4-build.log").read_text(encoding="utf-8")[-1500:])
            continue
        rc = run(f'fnm exec --using=24 -- node --import ./scripts/register-myst-patches.mjs --test --test-reporter=spec "--test-name-pattern={pattern}" out/test/walks/{suite}', "c4-walk.log", env)
        log = (copy / "c4-walk.log").read_text(encoding="utf-8")
        counts = " ".join(re.findall(r"ℹ ((?:tests|pass|fail|skipped) \d+)", log))
        msg = [l.strip() for l in log.splitlines() if re.search(r"Error|timed out|!==|Timeout|the |waiting", l) and not l.strip().startswith("at ")]
        print(f"{name}: exit {rc}; {counts}")
        for l in msg[:6]:
            print("     ", l[:230])
    finally:
        for f, data in originals.items():
            f.write_bytes(data)
