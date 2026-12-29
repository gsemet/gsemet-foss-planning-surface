R = "C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/709-strs-scenarios-editing/work/coder/r1.md"

PALETTE = r"""## Palette and pickers: done (every scenario of 070-110 has a marker; recount 43 unmarked left, all in paste, slash menu, other keys)

Each "break" was a temporary change in src/, compiled, run, and reverted by work/breaks.py.

| Scenario | How | Test | Break -> failing assertion |
|---|---|---|---|
| 072 S4 | written | page/runtimeEditPalette | blockSourceEditor mode ternary broken -> mode assertion fails |
| 072 S5 | written | page/runtimeEditPalette | `mode = chosen` dropped -> "the MyST buttons are shown" |
| 072 S8 | written | page/runtimePaletteActions | tableCellEditor setMode("myst") -> "gfm" |
| 074 S2 | completed + written | page/modules/tocAction, slashMenu | aliases -> "strict outline undefined !== 'toc'"; group "insert" -> "'insert' !== 'block'" |
| 076 S1 | completed | page/runtimeEditPalette | focusModeSelect without closePopover -> "the open picker is closed" |
| 076 S3 | marked | page/runtimeEditPalette | platform check broken -> "Ctrl does nothing on macOS" |
| 076 S4 | completed | page/runtimeEditPalette | setMode("strict") in Escape -> "the mode is unchanged" |
| 076 S5 | completed | page/runtimeEditPalette | isComposing return removed -> "a key of a composition is left to the browser" |
| 077 S7 | marked | visual scenarioDefinitions1 (edit-palette-narrow-360), palette-slash/v18 | existing visual scenarios (captures not run locally) |
| 078 S2 | completed | page/runtimeEditPalette | aria-expanded false dropped -> "the heading list is gone..." |
| 078 S4 | written | page/runtimeEditPalette | handleKey handles heading only -> "color null !== 'true'" |
| 079 S5 | written | page/runtimeEditPalette | `if (closed) return;` removed in linkPanel blur -> "insert true !== false" |
| 080 S6 | written | page/runtimePaletteActions | preventDefault/stopPropagation removed in paletteShortcut -> fails |
| 081 S3 | marked | page/modules/editActions (heading data row) | second line left without prefix -> '[## a\nb]' !== '[## a\n## b]' |
| 082 S2, S3 | marked | page/modules/editActions | existing tests |
| 083 S1, S3 | marked | page/modules/editActions | existing tests |
| 083 S5 | completed | page/modules/editActions | language regex loosened -> "a name with a space is no language" |
| 084 S6 | marked + completed | page/modules/editActionsColour, editPalette T34 | `colour === "" ? []` broken -> both fail |
| 084 S7 | marked + completed | page/modules/editActionsColour | depth !== 0 check removed -> "an unmatched opening tag"; control-character regex loosened -> "text:rgb(1,\n2,3)" |
| 085 S2 | completed | page/modules/editActions | `before === "&"` removed -> "character reference" |
| 085 S5, S6 | written | page/modules/editPalette | no closePopover -> "the picker is closed"; close on every update -> "the caret is still in the code" |
| 086 S2 | completed | page/modules/editPalette | headings kept -> "6 !== 1"; first word only -> "each word, in any order" |
| 086 S4 | marked + completed + written | page/modules/editPalette, page/runtimePaletteActions | Shift closes / columns / walk hidden broken; Ctrl and Meta with && -> "0 !== 1" |
| 086 S6 | marked | page/modules/editPalette | emoji regex widened to a-z -> fails |
| 087 S3 | marked | page/modules/editPalette | existing test |
| 087 S4 | written | page/modules/editPalette | `grid.rows === -1` check broken -> fails |
| 087 S5 | completed | page/modules/editPalette | cellOf fallback {1,1} -> fails |
| 087 S6 | marked + completed | page/modules/editPalette | rows cap, columns cap, hover outside a cell |
| 088 S2 | marked | page/runtimeEditPalette (Link rows) | existing test |
| 089 S2 | completed | page/runtimeEditPalette | url input type changed; panel inserted first |
| 089 S5 | completed | page/runtimeEditPalette | closed=true while composing -> fails |
| 090 S2 | marked (rows) | page/modules/editActions linkCases | `text === ""` fallback broken -> fails |
| 090 S4 | written | page/runtimePaletteActions | title dropped -> fails |
| 090 S5 | written | page/runtimePaletteActions | label `match[2] === undefined ?` broken -> "[d][]" |
| 091 S5 | completed | page/modules/editActions | `/[>\r\n]/` loosened -> fails |
| 093 S1 | marker repaired (#S3 -> #S1) | page/modules/editActions | section 3 |
| 093 S2 | marked + caret assertion | page/modules/editActions | retype without delta -> fails |
| 093 S4 | completed (two placement tests) | page/modules | fails on a placement break |
| 095 S2 | completed | page/modules | definitions not counted -> fails |
| 096 S1 | written | page/modules/editActions | "See also" label changed -> fails |
| 096 S2, S5 | marked | page/modules | existing tests |
| 096 S4 | completed | page/modules | fence regex without ^ -> fails |
| 097 S2 | marked | page/modules | existing test |
| 098 S1 | written | page/modules | title "Math" changed -> fails |
| 098 S3, S4, S5 | marked | page/modules | existing tests |
| 099 S3 | completed | page/modules | `lead = 0` -> fails |
| 100 S3 | written | page/modules/editPalette "T30: the keys of the picker's filter and of its entries" | last entry instead of first -> "the first of the two is inserted"; ctrlKey only -> "the edit is finished instead"; next < -1 -> "up from the first entry goes back to the filter" |
| 101 S3 | completed | page/modules/editActions (ref) | length <= 2000, backtick allowed in a selection -> "a selection with a backtick is refused" |
| 102 S4 | written + completed + marked | session/paletteReq.requirements (new), core/mapping/mystTargets, pageToHost, stale-picker tests | error message replaced; docReference regex /[`]/; envelope editId check removed |
| 103 S2, S3 | completed | page/modules/editActions (cite) | /\s/ only -> "a,b"; missing !ctx.arg -> "a`b" |
| 104 S2 | marker kept (S7 removed there, section 3) | page/modules/editActions | - |
| 104 S3, S4 | completed + marked | page/modules/editActions | longest = 3 -> "one colon more than the longest fence" |
| 104 S6 | marked | page/runtimePaletteActions CR117 | existing test |
| 104 S7 | completed (Browse focus) | page/runtimePaletteActions | source.focus removed -> "Source has the focus"; a second wrong 104#S7 marker (T32: the Figure button outside any figure) removed |
| 104 S8 | written | page/runtimePaletteActions | refusal status emptied -> fails |
| 105 S4 | written | page/runtimePaletteActions | no select -> "its text is selected" |
| 105 S6 | completed (lone image; also 106 S2) | page/runtimePaletteActions | focus moved to Source -> "the submit button has the focus" |
| 105 S8 | written | page/runtimePaletteActions | multiLine legend only; no isComposing; ctrl only |
| 105 S9 | written | page/runtimePaletteActions, page/modules/figureDirective | first problem not focused; message "One line." |
| 105 S10 | written | page/paletteReq.requirements | both status strings emptied; section 3 repair "105 S5 S10 -> S10" done |
| 106 S1, S3 | marked, S3 completed | page/runtimePaletteActions | end - 1; no setSelectionRange |
| 106 S2, S6 | marked, S6 completed (":::::" fence and backtick fence) | page/runtimePaletteActions, figureDirective | `if (run >= 3)` broken -> fails |
| 107 S2, S5 | marked | core/mapping/mystTargets, session and pageToHost | existing tests |
| 108 S1 | written | session/paletteReq.requirements | search order swapped -> fails |
| 108 S2 | marked | integration/mystPickers (real window, not run locally) | existing test |
| 108 S6 | marked + completed | session/paletteReq.requirements, pageToHost | `(error as Error).message` -> non-Error case fails; bibFailure type unknown. Section 3 repair "108 S4 S5 -> S3" done |
| 109 S4 | marked | core/mapping/imageReference, standalone picker test, pageToHost | existing tests |

"""

NOTES_OLD = "- Notes that stopped being true: EDIT-002, 008, 012, 018, 024, 028, 033, 034, 035."
NOTES_NEW = "- Notes that stopped being true: EDIT-002, 008, 012, 018, 024, 028, 033, 034, 035, 055, 059, 060, 072, 076, 080, 083, 100, 101, 102, 105, 108, 109."

ROWS_OLD = "- EDIT-034 S2: a save or cancel naming another document is dropped without an answer (not \"block edit is stale\"); a cancel does not compare the original text."
ROWS_NEW = ROWS_OLD + """
- EDIT-084 S3 and S7: the inputs were `red`, a named colour the product keeps; the rows now use `redd` (the refused spelling they describe).
- EDIT-104 S8: a path picked after the form closed is ignored; a late refusal still shows its reason (editorChrome browse callback)."""

EDITS = [
    (R, "## Requirement notes corrected (section 4)", PALETTE + "## Requirement notes corrected (section 4)"),
    (R, NOTES_OLD, NOTES_NEW),
    (R, ROWS_OLD, ROWS_NEW),
    (R, "Result: in progress (blocks and raw copy written; palette and pickers next)", "Result: in progress (blocks, raw copy, palette and pickers written; paste next)"),
    (R, "## Open points\n- none yet\n", "## Open points\n- none yet\n\n## For the next round (full reading of the existing markers)\n- session/paletteReq \"scan skips files that do not fit in 2 MiB\" carries a doubtful 108#S5 marker (S5 is duplicates and cap).\n- integration/realWindowGaps carries 104#S7; check it.\n- EDIT-090 S3: the rows \"a(b\" (unbalanced parentheses) and \"balanced parentheses\" have no test (two linkCases rows).\n- EDIT-102 S2: no test reads the dialog options (folder, md filter, label Link document).\n"),
]
