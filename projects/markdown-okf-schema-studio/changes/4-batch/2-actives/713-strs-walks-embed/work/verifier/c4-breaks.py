"""Apply one deliberate product break to a scratch checkout: c4-breaks.py <checkout> <S1|S2|S3|S4>."""
import pathlib
import sys

BREAKS = {
    # S1: the host ignores the undo key.
    "S1": [("src/host-web/webStudio.ts", "else store.undo(documentId);", "else void 0;")],
    # S2: a new text never counts as reaching the open edit, so it overwrites.
    "S2": [("src/host-web/webStudio.ts",
            "const touchesOpenEdit = (edit: TextEdit): boolean => {",
            "const touchesOpenEdit = (edit: TextEdit): boolean => {\n    if (edit.start >= 0) return false;")],
    # S3: a mode change does not write the typed text first.
    "S3": [("src/session/studioController.ts",
            "if (!(await this.manager.edits.flushSession(preview))) throw new Error(MODE_FLUSH_FAILED);",
            ""),
           ("src/session/studioController.ts", "await this.manager.edits.flushPageEdits(preview);", "")],
    # S4: dispose does not write the typed text first.
    "S4": [("src/host-web/webStudio.ts",
            "if (!(await manager.edits.flushSession(preview))) throw new Error(DISPOSE_FLUSH_FAILED);",
            "")],
    # FIX: the product fix removed: an embedded page no longer runs the editing command itself.
    "FIX": [("src/page/features/textControls.ts",
             "if (isEmbeddedPage(rt.context)) runEditCommand(command);",
             "")],
}

root = pathlib.Path(sys.argv[1])
for name, old, new in BREAKS[sys.argv[2]]:
    path = root / name
    text = path.read_bytes().decode("utf-8")
    if text.count(old) != 1:
        sys.exit(f"{name}: expected one match of {old!r}, found {text.count(old)}")
    path.write_bytes(text.replace(old, new).encode("utf-8"))
    print(f"broke {name}: {old[:60]!r}")
