import sys
path = sys.argv[1]
text = open(path, encoding="utf-8").read()
section = """## Other keys: done (11 scenarios)

| Scenario | How | Test | Break -> failing assertion |
|---|---|---|---|
| 122 S4 | completed (http image, mailto and other paths stay links) + 2 marked | page/modules/pasteUrl | web-scheme test removed in isImageUrl -> '![](mailto:a@b.png)' |
| 123 S1 | section 3 repair (block editor test) + row marked for the caret | page/runtimeBlockEditor, modules/commentToggle | - |
| 123 S2 | row added (two indented lines) + rows marked | modules/commentToggle | indentation dropped -> "[<!-- a -->...]" |
| 123 S4 | completed (Ctrl+/ and Cmd+/ in a table cell) + 2 marked | runtimeBlockEditor, commentToggle | comment scoped to cells -> true !== false; Alt guard removed -> Ctrl+Alt+/ true !== false; "-->" guard removed -> inverse test fails |
| 125 S2 | completed (Cancel button, typing closes) + 1 marked | page/runtimePaletteActions, modules/cardGridDirectives | input no longer closes the form -> "typing in the text box closes the form"; cancel listener removed -> "Cancel closes" |
| 129 S2 | written row (italic between spaces) + rows marked | modules/inlineMarkerRefusals, editActions | no pair between spaces -> undefined |
| 129 S3, S9 | marked | modules/editActions | - |
| 129 S8 | written + 2 marked | inlineMarkerRefusals, editActions | run not stripped -> "whole run" fails; role refusal removed -> "sub over a backtick" |
| 129 S6 | written (markup row, was noted untested) | inlineMarkerRefusals | {kbd} removed on second press -> unequal assertion |
| 131 S4 | written | modules/slashMenu | vegaLite listed in MyST -> "myst button vegaLite" |
| 132 S2 | marked | session/toolbarReq | - |

Section 3 repairs done: page/modules/editActions kbd test (129 S6 S7 -> S7), roleKbd test (129 S6 S7 -> S6 S8).
Notes corrected: EDIT-125, 129 (also the S8 row's "(this input is untested)"), 131, 132.

"""
text = text.replace("## Requirement notes corrected (section 4)\n", section + "## Requirement notes corrected (section 4)\n", 1)
text = text.replace("116, 117, 118, 121.", "116, 117, 118, 121, 125, 129, 131, 132.")
text = text.replace("- EDIT-121 S4: \"table cell\" -> \"table cell, strict mode\".\n", "- EDIT-121 S4: \"table cell\" -> \"table cell, strict mode\".\n- EDIT-129 S8: \"(this input is untested)\" removed, it has a test now.\n")
text = text.replace("slash menu written; other keys next)", "all six parts written; recount and gate next)")
open(path, "w", encoding="utf-8", newline="\n").write(text)
