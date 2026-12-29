import sys
path = sys.argv[1]
text = open(path, encoding="utf-8").read()
section = """## Slash menu: done (22 scenarios, plus 116 S2 again after the S7 repair)

| Scenario | How | Test | Break -> failing assertion |
|---|---|---|---|
| 115 S2 | completed (`</` closing tag case) | page/modules/slashMenu typing test | whitespace check removed -> "a path" |
| 115 S3 | completed (paste/drop/replacement/composition input types, selection ending on the slash) | slashMenu "// and / followed by a space...", "selected does not open" | selection check removed -> "a selection that ends on the slash"; input type check removed -> "insertFromPaste" |
| 115 S4 | marked | slashMenu "no menu inside inline code..." | - |
| 115 S1 | marked too | slashMenu "a slash at a line start..." | - |
| 116 S2 | completed (headings, registry order, icon/label/shortcut, "tab" flat with category) | slashMenu "the empty query groups by category..." | heading.textContent=entry.group -> groups deepEqual |
| 116 S3 | completed + 2 written | slashMenu "heading is offered...", "Enter applies...", "variants equal popover options"; page/runtimeEditorFlush MyST /warning, /note | variant arg dropped -> "heading:0 writes the same"; preferGroup undefined -> admonition-first deepEqual |
| 116 S6 | completed (aria-disabled, Tab not consumed, erase closes) | slashMenu "no command..." | aria-disabled "false" -> 'false' !== 'true' |
| 116 S8 | section 3 repair + assert | page/modules/inlineCodeAction | label "Inline span" -> "and Inline code after it" |
| 117 S2 | marked | slashMenu ranking test | - |
| 117 S4 | written (+ preferred group by the page tests of 116 S3) | slashMenu narrow/widen | setActive(active) kept -> highlight assert |
| 118 S2, S3 | marked | slashMenu "Enter applies", "Tab applies too", "middle of a text", "click applies, hover" | - |
| 118 S6 | completed | slashMenu Backspace test | `typed.length > query.length` -> "the list of /t is longer than that of /ta" |
| 118 S7 | completed (value asserted) + written (blur, finishing the editor) | slashMenu "moving the caret out"; page/runtimeEditorFlush | destroy removed in blockEditor.ts -> "the menu is closed"; blur clears value -> '' !== '/' |
| 118 S8 | completed + 2 written (Ctrl+B, Comment chord) | slashMenu "modifier chords" (test renamed "P11: a slash chord given to the menu never opens it"); runtimeEditorFlush | chord close removed -> "a chord closes it"; modifier list removed -> "Meta alone closes nothing"; comment shortcut Period -> "the chord is taken, so no slash is typed" |
| 119 S1, S2 | completed (aria-label "Commands") | slashMenu ARIA test | "Command" -> aria-label assert; aria-controls not removed -> 1 !== 0 |
| 119 S4 | written | slashMenu tag label | label.innerHTML -> '' !== '<img src=x>' |
| 120 S1, S2, S4 | section 3 repair (S5 S6 -> S1 S2 S4), max-height added; S1 also visual | slashMenu placement test; visual slash-menu-strict-light | MAX_HEIGHT 400 -> '400px' !== '320px' |
| 121 S3 | written (+ 123 bonus checkbox) | slashMenu /collapse, GFM /todo | bonus disabled -> deepEqual |
| 121 S4 | written + 1 marked | slashMenu color code / strict / list / table cell; page/modules/editPalette CR038 | scope filter and availability removed -> "the caret is outside a colour code" |
| 121 S5 | written | slashMenu alias commands (strong, hr, img, xref, bibtex, page, fig) | hostDialog treated as plain -> "img: same Markdown" |

Section 3 repairs done: page/modules/inlineCodeAction (116 S1 -> S8, S2 -> S7), slashMenu placement (120 S5 S6 -> S1 S2 S4).

"""
text = text.replace("## Requirement notes corrected (section 4)\n", section + "## Requirement notes corrected (section 4)\n", 1)
text = text.replace("EDIT-109, 111, 112, 114.", "EDIT-109, 111, 112, 114.") 
text = text.replace("100, 101, 102, 105, 108, 109, 111, 112, 114.", "100, 101, 102, 105, 108, 109, 111, 112, 114, 116, 117, 118, 121.")
text = text.replace("## Open points\n", """- EDIT-116 S2: the headings come in the order Blocks, Text, ... (the row listed another order).
- EDIT-118 S8: "the Alert shortcut's slash chord" -> the Comment shortcut's (Cmd or Ctrl with /); no Alert shortcut exists.
- EDIT-121 S3: "/details" -> "/collapse" (Collapsible has no alias details).
- EDIT-121 S4: "table cell" -> "table cell, strict mode".

## Open points
""", 1)
text = text.rstrip("\n") + "\n- EDIT-120 S5 (resize row) and S6 (below viewport, stays open rows) have no test.\n- EDIT-117: the preferred group in the table cell editor is not asserted.\n"
open(path, "w", encoding="utf-8", newline="\n").write(text)
