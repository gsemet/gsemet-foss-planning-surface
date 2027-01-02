### Editing scenarios that had no marked test on `main`

Marked 66, completed 67, written 73, removed 0: 206.

| Scenario | Marked tests now (under `test/`) | How | Temporary break in `src/` and the assertion that failed |
| --- | --- | --- | --- |
| EDIT-001 S3 | core/edits/sourceEdits | written | checkbox regex `[ x]` -> refused "The checkbox is no longer in the source" |
| EDIT-002 S4 | page/runtimeEditModeScenarios | written | closeBlockEdit removed -> "closed at once" |
| EDIT-002 S6 | page/runtimeEditModeScenarios | written | selection status created with nothing selected -> "no selection status" |
| EDIT-002 S7 | integration/realInput/editorWidgets, page/blockEditorInChromium | marked | existing test |
| EDIT-002 S8 | integration/realInput/editorWidgets | marked | existing test |
| EDIT-004 S4 | page/runtimeBlockSelection, page/runtimeBlockSelectionScenarios | written (2 tests) | modifier check removed -> "shiftKey"; ownsKeys in plainKeyTarget removed -> "true !== false" |
| EDIT-006 S3 | page/runtimeBlockEditor | marked | focusout listener removed -> "'true' !== null" |
| EDIT-007 S1 | page/modules/textEditing, page/runtimeEditorScenarios | written (data table) + repair | click context ignored -> caret assertions fail; ambiguous goes to start -> '\|a a a a' |
| EDIT-007 S2 | page/modules/textEditing, page/runtimeEditorScenarios | written (data table) + repair | click context ignored -> caret assertions fail; ambiguous goes to start -> '\|a a a a' |
| EDIT-007 S3 | page/modules/textEditing, page/runtimeEditorScenarios | written (data table) + repair | click context ignored -> caret assertions fail; ambiguous goes to start -> '\|a a a a' |
| EDIT-008 S6 | page/blockReq.requirements | completed | frame click handler no-op -> "0 !== 1" |
| EDIT-008 S8 | page/blockReq.requirements, page/fmtableReqTable.requirements | marked | aria-label reset removed -> name assertion fails |
| EDIT-008 S11 | page/blockEditorInChromium | written (real layout) + marked | border 2px -> "the border at 900 px"; font without -1px -> "one pixel smaller"; no resize on multiline -> "the box grew: 21 -> 21"; rows=3 -> "one row high at creation" |
| EDIT-008 S12 | page/blockEditorInChromium, page/runtimeBlockEditor | written (real layout) + marked | border 2px -> "the border at 900 px"; font without -1px -> "one pixel smaller"; no resize on multiline -> "the box grew: 21 -> 21"; rows=3 -> "one row high at creation" |
| EDIT-009 S5 | host/previewTiming | completed + marked | forceNextResult not reset -> Refresh test deepEqual fails |
| EDIT-012 S3 | session/blockReq.requirements | completed + marked | cancel writes lastSavedText -> "the original text is back" |
| EDIT-013 S5 | session/blockReq.requirements | written | forced refreshPreviewDocument on completion -> "1 !== 0" |
| EDIT-013 S7 | session/blockReq.requirements | completed (same-length change case) + marked | text comparison removed in drainActiveBlockEdit -> "Cannot read properties of undefined (reading 'error')" |
| EDIT-014 S4 | page/modules/textEditing | marked | quote continuation removed -> 'continueOnEnter "> quote\|"' undefined |
| EDIT-014 S6 | page/modules/textEditing | marked | fence check disabled -> '"```\n- a\|"' continued |
| EDIT-014 S7 | page/runtimeEditorScenarios | written | Tab modifier guard reduced to !ctrlKey -> "Tab with Cmd: not handled" 1 !== 0 |
| EDIT-015 S2 | page/runtimeBlockEditor | completed + marked | Alt allowed to wrap -> "true !== false" |
| EDIT-015 S3 | integration/realInput/textEditing, page/blockEditorInChromium | written (Chromium) | execCommand disabled in textControls.applyTextEdit -> "the undo of a list item continued with Enter" |
| EDIT-015 S4 | page/runtimeBlockEditor | marked | existing tests |
| EDIT-015 S7 | visual/scenarioDefinitions1 | marked | existing visual scenario |
| EDIT-016 S3 | page/runtimeBlockEditor | marked | onVisualEdge always true -> "true !== false" |
| EDIT-016 S8 | page/runtimeEditorScenarios | written | resumePendingBlockNavigation removed -> "the editor of the next block is asked for" |
| EDIT-017 S1 | page/runtimeBlockMoves | marked | existing test |
| EDIT-017 S3 | page/runtimeBlockMoves | completed + marked | "+" label emptied -> '' !== '+' |
| EDIT-017 S6 | page/runtimeBlockMoves | marked | existing test |
| EDIT-018 S6 | core/mapping/insertion | completed + marked | trailing trim removed -> 'A\n\nNEW\n\n\n' !== 'A\n\nNEW\n' |
| EDIT-019 S4 | page/runtimeEmptyDocument | completed + marked | data-sphinx-preview-editing not set -> "the button is hidden" (hidden by CSS on that attribute) |
| EDIT-020 S1 | page/runtimeBlockMoves, page/runtimeBlockSelection | marked | existing tests |
| EDIT-020 S6 | page/editHandlesNearViewportInChromium, page/runtimeBlockMoves | completed + marked | pending mark not set -> "the bar is marked" null !== 'true' |
| EDIT-020 S10 | page/runtimeBlockMoves | completed + marked | mark not cleared on refusal -> "a refusal clears the mark" |
| EDIT-021 S1 | core/mapping/blockMove | marked | existing tests |
| EDIT-021 S2 | core/mapping/blockMove | completed + marked | separator cut to one line -> "two blank lines" 'B\n\nA\n' !== 'B\n\n\nA\n' |
| EDIT-023 S9 | core/edits/sourceEdits, session/blockReq.requirements | written | include check removed in checkBlocksPaste -> deepEqual fails |
| EDIT-024 S4 | page/runtimeBlockMoves | completed + marked | focus() removed -> "the block has the focus" |
| EDIT-025 S2 | page/runtimeBlockSelection, page/runtimeBlockSelectionScenarios | written + marked | count check removed -> "the old position no longer names the same block" |
| EDIT-025 S3 | page/runtimeBlockSelectionScenarios | written | focus() removed -> focused list is [] |
| EDIT-025 S5 | page/runtimeBlockSelection, page/runtimeBlockSelectionScenarios | written + marked | Escape ownsKeys removed -> "data-sphinx-preview-block-editor: its own key" |
| EDIT-025 S6 | page/runtimeBlockSelection | marked | existing test |
| EDIT-025 S7 | page/runtimeBlockSelection, page/runtimeBlockSelectionScenarios | written + marked | Shift ownsKeys removed -> "true !== false" |
| EDIT-026 S5 | page/runtimeBlockSelection | completed | properties made selectable -> "Shift+Up stops at the first body block" |
| EDIT-027 S4 | integration/realInput/blockKeys, page/runtimeBlockSelection | marked | same-version check / 50000 ms max age / count check removed -> saved selection tests fail |
| EDIT-027 S6 | page/runtimeBlockSelection, page/runtimeBlockSelectionScenarios | completed | flight not cleared -> "1 !== 2" |
| EDIT-027 S8 | core/mapping/blockMove, page/runtimeBlockSelection | marked | frontmatter refusal removed -> "a span next to the frontmatter cannot cross it" |
| EDIT-028 S3 | page/runtimeBlockSelection | completed | notice 40000 ms -> "back to the count after four seconds" |
| EDIT-028 S5 | page/runtimeBlockSelection, page/runtimeBlockSelectionScenarios | written + marked | `!state.editMode` removed -> "reading mode pastes nothing, even on a bar"; ownsKeys removed -> "true !== false" |
| EDIT-028 S6 | page/runtimeBlockSelection, page/runtimeBlockSelectionScenarios | written + marked | timeout 50000 -> "1 !== 2" |
| EDIT-029 S2 | core/edits/sourceEdits, core/mapping/blockRange, integration/realInput/blockKeys | completed + marked | cut end at next line -> "cutting never glues"; keepsFinalBreak true -> 'A\n' !== 'A' |
| EDIT-030 S3 | core/mapping/blockRange, integration/blockClipboard | completed | leading trim disabled -> paste test fails |
| EDIT-030 S6 | session/blockReq.requirements | written | blank refusal removed -> blank clipboard test fails |
| EDIT-031 S1 | session/blockReq.requirements | written | sourceStartOffset 0 -> "undefined !== 'e1'"; reread comparison removed -> "not read again" |
| EDIT-032 S1 | core/state/editLock, host/previewTiming | marked | shouldDeferResult false -> "no render reaches the open editor" |
| EDIT-032 S3 | core/state/editLock | marked | replaced deferral not discarded -> "the older result is freed"; held counted in shouldDeferResult -> "an explicit refresh still renders" |
| EDIT-032 S5 | page/runtimeEditorScenarios | written | closeBlockEdit(true) -> deepEqual fails; closeBlockEdit removed -> "the editor is closed" |
| EDIT-032 S9 | core/state/editLock, host/previewTiming | written + marked | no render after switch -> "the new document renders at once"; queued work not discarded -> "the old result frees its stage" |
| EDIT-032 S10 | core/state/editLock | marked | forgetPage drops the host lock -> "a final save the host still applies keeps its lock" |
| EDIT-033 S4 | page/runtimeEditorFlush, session/blockReq.requirements | completed (Done case) + marked; unready/disposed case written | readyRequestId/disposed guard removed -> "the switch goes on without waiting"; flush always set -> Done case fails |
| EDIT-033 S8 | session/blockReq.requirements | written | warning condition inverted -> 0 !== 1 |
| EDIT-034 S1 | session/blockReq.requirements | marked | existing tests |
| EDIT-034 S2 | page/blockReq.requirements, session/blockReq.requirements | written (2 tests) | editId not compared -> held-edit test fails; first-save text check removed -> first-save test fails |
| EDIT-034 S7 | page/blockReq.requirements | marked | existing test |
| EDIT-035 S2 | integration/realInput/editorWidgets, page/fmtableReqFrontmatter.requirements, page/runtimeEditPinScenarios, page/runtimeFrontmatterEditor, page/runtimeScroll | written (cell, hidden table), completed (add/remove) + marked | fallback rect unused -> 0 !== 260; pin fields dropped from add/remove -> undefined !== 1 |
| EDIT-035 S3 | page/runtimeEditPinScenarios | written | range check removed -> "100001" true !== false |
| EDIT-035 S4 | page/runtimeScroll, session/blockReq.requirements | written + marked | minVersion check removed -> "a render of an older version does not get it" |
| EDIT-035 S7 | page/blockReq.requirements | written | shift at scrollY 0 -> 44 !== 0 |
| EDIT-035 S9 | page/blockReq.requirements | marked | existing test |
| EDIT-039 S2 | page/runtimeEditorScenarios | written | activeBlockEdit not counted as open edit (detachedSaveState) -> '' !== 'Save or cancel the open edit before replacing.' |
| EDIT-042 S3 | core/protocol/pageToHost | marked, S5 completed (previewScroll with insertAfterLine) | insertAfterLine accepted on any type -> "true !== false" |
| EDIT-042 S8 | core/protocol/pageToHost | marked | existing test |
| EDIT-047 S1 | core/edits/blocksDelete, session/emptiedBlockDelete | marked | existing tests |
| EDIT-051 S7 | core/edits/blankRunContainerWrite, core/mapping/blankRunContainer, core/mapping/insertion, core/mapping/quoteBlankRuns, core/protocol/pageToHost, integration/blankLines, page/runtimeBlankLinesContainers, session/blankRunInContainerHost, visual/blankLinesBlockScenarios, visual/capture_blank_lines_containers.py | marked | existing data test (insert, paste, rendered in the container) |
| EDIT-052 S5 | core/mapping/blockRange, core/mapping/quoteBlankRuns, integration/blankLines, session/blankRunHost, session/blankRunInContainerHost | marked | existing tests |
| EDIT-056 S2 | core/mapping/rawCopy | marked |  |
| EDIT-057 S2 | core/mapping/rawCopy | written | core/mapping/rawCopy.ts fenceEndLine returns `line` -> actual 'Lead.\n\n```{mermaid}' |
| EDIT-058 S2 | core/mapping/rawCopy | marked |  |
| EDIT-059 S2 | page/runtimeRawCopy, visual/capture_raw_copy.py | marked | proven by the old-side break above |
| EDIT-060 S2 | page/runtimeRawCopy | written | preventDefault without clipboardData -> "true !== false" |
| EDIT-064 S1 | core/mapping/rawCopyBalanceBlocks | marked |  |
| EDIT-065 S1 | core/mapping/rawCopyBalanceBlocks | marked |  |
| EDIT-067 S2 | core/mapping/rawCopyBalanceBlocks | marked |  |
| EDIT-068 S1 | core/mapping/rawCopyBalanceBlocks | marked |  |
| EDIT-068 S2 | core/mapping/rawCopyBalanceBlocks | marked |  |
| EDIT-069 S3 | core/mapping/rawCopy, page/runtimeRawCopy | marked |  |
| EDIT-072 S4 | page/runtimeEditPalette | written | blockSourceEditor mode ternary broken -> mode assertion fails |
| EDIT-072 S5 | page/runtimeEditPalette | written | `mode = chosen` dropped -> "the MyST buttons are shown" |
| EDIT-072 S8 | page/runtimePaletteActions | written | tableCellEditor setMode("myst") -> "gfm" |
| EDIT-074 S2 | page/modules/slashMenu, page/modules/tocAction | completed + written | aliases -> "strict outline undefined !== 'toc'"; group "insert" -> "'insert' !== 'block'" |
| EDIT-076 S1 | page/runtimeEditPalette | completed | focusModeSelect without closePopover -> "the open picker is closed" |
| EDIT-076 S3 | page/runtimeEditPalette | marked | platform check broken -> "Ctrl does nothing on macOS" |
| EDIT-076 S4 | page/runtimeEditPalette | completed | setMode("strict") in Escape -> "the mode is unchanged" |
| EDIT-076 S5 | page/runtimeEditPalette | completed | isComposing return removed -> "a key of a composition is left to the browser" |
| EDIT-077 S7 | visual/scenarioDefinitions1 | marked | existing visual scenarios (captures not run locally) |
| EDIT-078 S2 | page/runtimeEditPalette, page/runtimePalettePopovers | completed | aria-expanded false dropped -> "the heading list is gone..." |
| EDIT-078 S4 | page/modules/editPalette, page/runtimeEditPalette | written | handleKey handles heading only -> "color null !== 'true'" |
| EDIT-079 S5 | page/runtimeLinkPanel | written | `if (closed) return;` removed in linkPanel blur -> "insert true !== false" |
| EDIT-080 S6 | page/runtimePaletteActions | written | preventDefault/stopPropagation removed in paletteShortcut -> fails |
| EDIT-081 S3 | page/modules/editActions | marked | second line left without prefix -> '[## a\nb]' !== '[## a\n## b]' |
| EDIT-082 S2 | page/modules/editActions | marked | existing tests |
| EDIT-082 S3 | page/modules/editActions | marked | existing tests |
| EDIT-083 S1 | page/runtimeEditPalette | marked | existing tests |
| EDIT-083 S3 | page/modules/editActions | marked | existing tests |
| EDIT-083 S5 | page/modules/editActions | completed | language regex loosened -> "a name with a space is no language" |
| EDIT-084 S6 | page/modules/editActionsColour, page/modules/editPalette | marked + completed | `colour === "" ? []` broken -> both fail |
| EDIT-084 S7 | page/modules/editActionsColour | marked + completed | depth !== 0 check removed -> "an unmatched opening tag"; control-character regex loosened -> "text:rgb(1,\n2,3)" |
| EDIT-085 S2 | page/modules/editActionsColour | completed | `before === "&"` removed -> "character reference" |
| EDIT-085 S5 | page/modules/editPalette | written | no closePopover -> "the picker is closed"; close on every update -> "the caret is still in the code" |
| EDIT-085 S6 | page/modules/editPalette | written | no closePopover -> "the picker is closed"; close on every update -> "the caret is still in the code" |
| EDIT-086 S2 | page/modules/editPalette | completed | headings kept -> "6 !== 1"; first word only -> "each word, in any order" |
| EDIT-086 S4 | page/modules/editPalette, page/runtimePaletteActions | marked + completed + written | Shift closes / columns / walk hidden broken; Ctrl and Meta with && -> "0 !== 1" |
| EDIT-086 S6 | page/modules/editActions | marked | emoji regex widened to a-z -> fails |
| EDIT-087 S3 | page/runtimeEditPalette | marked | existing test |
| EDIT-087 S4 | page/runtimeEditPalette | written | `grid.rows === -1` check broken -> fails |
| EDIT-087 S5 | page/modules/editPalette | completed | cellOf fallback {1,1} -> fails |
| EDIT-087 S6 | page/modules/editPalette, page/runtimePaletteActions | marked + completed | rows cap, columns cap, hover outside a cell |
| EDIT-088 S2 | page/modules/editActions | marked | existing test |
| EDIT-089 S2 | page/runtimeLinkPanel, page/runtimePaletteActions | completed | url input type changed; panel inserted first |
| EDIT-089 S5 | page/runtimeLinkPanel | completed | closed=true while composing -> fails |
| EDIT-090 S2 | page/modules/linkEditActions | marked (rows) | `text === ""` fallback broken -> fails |
| EDIT-090 S4 | page/runtimePaletteActions | written | title dropped -> fails |
| EDIT-090 S5 | page/runtimePaletteActions | written | label `match[2] === undefined ?` broken -> "[d][]" |
| EDIT-091 S5 | page/modules/editActions | completed | `/[>\r\n]/` loosened -> fails |
| EDIT-093 S2 | page/modules/editActions, page/modules/editPalette | marked + caret assertion | retype without delta -> fails |
| EDIT-093 S4 | page/modules/editPalette | completed (two placement tests) | fails on a placement break |
| EDIT-095 S2 | page/modules/editActions | completed | definitions not counted -> fails |
| EDIT-096 S1 | page/modules/editPalette | written | "See also" label changed -> fails |
| EDIT-096 S2 | page/runtimePaletteActions | marked | existing tests |
| EDIT-096 S4 | page/modules/editActions | completed | fence regex without ^ -> fails |
| EDIT-096 S5 | page/modules/editActions | marked | existing tests |
| EDIT-097 S2 | page/modules/editActions | marked | existing test |
| EDIT-098 S1 | page/modules/editPalette | written | title "Math" changed -> fails |
| EDIT-098 S3 | page/modules/editActions | marked | existing tests |
| EDIT-098 S4 | page/modules/editActions | marked | existing tests |
| EDIT-098 S5 | page/modules/editActions | marked | existing tests |
| EDIT-099 S3 | page/modules/editActions | completed | `lead = 0` -> fails |
| EDIT-100 S3 | page/modules/editPalette | written | last entry instead of first -> "the first of the two is inserted"; ctrlKey only -> "the edit is finished instead"; next < -1 -> "up from the first entry goes back to the filter" |
| EDIT-101 S3 | page/modules/editActions | completed | length <= 2000, backtick allowed in a selection -> "a selection with a backtick is refused" |
| EDIT-102 S4 | core/protocol/pageToHost, session/paletteReq.requirements | written + completed + marked | error message replaced; docReference regex /[`]/; envelope editId check removed |
| EDIT-103 S2 | page/modules/editActions | completed | /\s/ only -> "a,b"; missing !ctx.arg -> "a`b" |
| EDIT-103 S3 | page/modules/editActions | completed | /\s/ only -> "a,b"; missing !ctx.arg -> "a`b" |
| EDIT-104 S3 | page/modules/editActions | completed + marked | longest = 3 -> "one colon more than the longest fence" |
| EDIT-104 S4 | page/modules/editActions | completed + marked | longest = 3 -> "one colon more than the longest fence" |
| EDIT-104 S6 | integration/realWindowGaps, page/runtimePaletteActions | marked | existing test |
| EDIT-104 S8 | page/runtimePaletteActions | written | refusal status emptied -> fails |
| EDIT-105 S4 | page/runtimePaletteActions | written | no select -> "its text is selected" |
| EDIT-105 S6 | page/runtimePaletteActions | completed (lone image; also 106 S2) | focus moved to Source -> "the submit button has the focus" |
| EDIT-105 S8 | page/runtimePaletteActions | written | multiLine legend only; no isComposing; ctrl only |
| EDIT-105 S9 | page/modules/figureDirective, page/runtimePaletteActions | written | first problem not focused; message "One line." |
| EDIT-106 S1 | page/runtimePaletteActions | marked, S3 completed | end - 1; no setSelectionRange |
| EDIT-106 S2 | page/runtimePaletteActions | marked, S6 completed (":::::" fence and backtick fence) | `if (run >= 3)` broken -> fails |
| EDIT-106 S3 | page/runtimePaletteActions | marked, S3 completed | end - 1; no setSelectionRange |
| EDIT-106 S6 | page/modules/figureDirective | marked, S6 completed (":::::" fence and backtick fence) | `if (run >= 3)` broken -> fails |
| EDIT-107 S2 | core/mapping/mystTargets | marked | existing tests |
| EDIT-107 S5 | core/protocol/pageToHost, session/paletteReq.requirements | marked | existing tests |
| EDIT-108 S1 | session/paletteReq.requirements | written | search order swapped -> fails |
| EDIT-108 S2 | integration/mystPickers, session/paletteReq.requirements | marked | existing test |
| EDIT-108 S6 | core/protocol/pageToHost, session/paletteReq.requirements | marked + completed | `(error as Error).message` -> non-Error case fails; bibFailure type unknown. Section 3 repair "108 S4 S5 -> S3" done |
| EDIT-109 S4 | core/mapping/imageReference, core/mapping/imageReference.holes, core/protocol/pageToHost | marked | existing tests |
| EDIT-111 S1 | page/paletteReq.requirements, page/runtimePaletteActions | written | live selection used -> "'Replace this. Keep.\n\n![image.png]..."; status not restored -> "'Saving image…'" |
| EDIT-111 S2 | page/paletteReq.requirements, page/runtimePaletteActions | written + 2 existing tests marked (10 MB message now asserted whole) | last file sent instead of first -> deepEqual fails; limit 512 KB -> nothing posted for 1 MB |
| EDIT-112 S2 | session/paletteReq.requirements | written | reason: String(error) -> deepEqual fails |
| EDIT-112 S4 | page/paletteReq.requirements | written (3 tests) | no plain fallback -> "'say this now' !== 'say plain now'"; isCurrent removed -> "finishing"; position beyond the text sent to the start -> "'**rich**' !== 'cut**rich**'" |
| EDIT-112 S5 | core/protocol/pageToHost | marked (section 3 repair, moved from S3) | existing test |
| EDIT-113 S1 | core/paste/htmlToMarkdown, core/paste/htmlToMarkdown.holes | section 3 repair (one marker per row) + rows added | heading keeps markers / empty heading written / no default alt / empty link written / unchecked box dropped / never numbered / one indent only / rowspan ignored / nested table ignored / header needs th: each row fails |
| EDIT-113 S2 | core/paste/htmlToMarkdown, core/paste/htmlToMarkdown.holes | section 3 repair (one marker per row) + rows added | heading keeps markers / empty heading written / no default alt / empty link written / unchecked box dropped / never numbered / one indent only / rowspan ignored / nested table ignored / header needs th: each row fails |
| EDIT-113 S3 | core/paste/htmlToMarkdown | section 3 repair (one marker per row) + rows added | heading keeps markers / empty heading written / no default alt / empty link written / unchecked box dropped / never numbered / one indent only / rowspan ignored / nested table ignored / header needs th: each row fails |
| EDIT-113 S4 | core/paste/htmlToMarkdown | section 3 repair (one marker per row) + rows added | heading keeps markers / empty heading written / no default alt / empty link written / unchecked box dropped / never numbered / one indent only / rowspan ignored / nested table ignored / header needs th: each row fails |
| EDIT-113 S7 | core/paste/htmlToMarkdown | section 3 repair (one marker per row) + rows added | heading keeps markers / empty heading written / no default alt / empty link written / unchecked box dropped / never numbered / one indent only / rowspan ignored / nested table ignored / header needs th: each row fails |
| EDIT-114 S2 | core/paste/htmlToMarkdown | written row + existing row marked | title read -> both rows fail |
| EDIT-114 S3 | core/paste/htmlToMarkdown, core/paste/htmlToMarkdown.holes | written (+ holes:27 repaired to S3) | tel refused -> "tel:+331"; ftp accepted -> "ftp://a.b/" |
| EDIT-115 S2 | page/modules/slashMenu | completed (`</` closing tag case) | whitespace check removed -> "a path" |
| EDIT-115 S3 | page/modules/slashMenu | completed (paste/drop/replacement/composition input types, selection ending on the slash) | selection check removed -> "a selection that ends on the slash"; input type check removed -> "insertFromPaste" |
| EDIT-115 S4 | page/modules/slashMenu | marked | - |
| EDIT-116 S3 | page/modules/slashMenu, page/runtimeEditorFlush | completed + 2 written | variant arg dropped -> "heading:0 writes the same"; preferGroup undefined -> admonition-first deepEqual |
| EDIT-116 S6 | page/modules/slashMenu | completed (aria-disabled, Tab not consumed, erase closes) | aria-disabled "false" -> 'false' !== 'true' |
| EDIT-116 S8 | page/modules/inlineCodeAction | section 3 repair + assert | label "Inline span" -> "and Inline code after it" |
| EDIT-117 S2 | page/modules/slashMenu | marked | - |
| EDIT-117 S4 | page/modules/slashMenu | written (+ preferred group by the page tests of 116 S3) | setActive(active) kept -> highlight assert |
| EDIT-118 S2 | page/modules/slashMenu | marked | - |
| EDIT-118 S3 | page/modules/slashMenu | marked | - |
| EDIT-118 S6 | page/modules/slashMenu | completed | `typed.length > query.length` -> "the list of /t is longer than that of /ta" |
| EDIT-118 S7 | page/modules/slashMenu, page/runtimeEditorFlush | completed (value asserted) + written (blur, finishing the editor) | destroy removed in blockEditor.ts -> "the menu is closed"; blur clears value -> '' !== '/' |
| EDIT-118 S8 | page/modules/slashMenu, page/runtimeEditorFlush | completed + 2 written (Ctrl+B, Comment chord) | chord close removed -> "a chord closes it"; modifier list removed -> "Meta alone closes nothing"; comment shortcut Period -> "the chord is taken, so no slash is typed" |
| EDIT-119 S1 | page/modules/slashMenu | completed (aria-label "Commands") | "Command" -> aria-label assert; aria-controls not removed -> 1 !== 0 |
| EDIT-119 S2 | page/modules/slashMenu | completed (aria-label "Commands") | "Command" -> aria-label assert; aria-controls not removed -> 1 !== 0 |
| EDIT-119 S4 | page/modules/slashMenu | written | label.innerHTML -> '' !== '<img src=x>' |
| EDIT-120 S1 | page/modules/slashMenu, visual/scenarioDefinitions1 | section 3 repair (S5 S6 -> S1 S2 S4), max-height added; S1 also visual | MAX_HEIGHT 400 -> '400px' !== '320px' |
| EDIT-120 S2 | page/modules/slashMenu | section 3 repair (S5 S6 -> S1 S2 S4), max-height added; S1 also visual | MAX_HEIGHT 400 -> '400px' !== '320px' |
| EDIT-120 S4 | page/modules/slashMenu | section 3 repair (S5 S6 -> S1 S2 S4), max-height added; S1 also visual | MAX_HEIGHT 400 -> '400px' !== '320px' |
| EDIT-121 S3 | page/modules/slashMenu | written (+ 123 bonus checkbox) | bonus disabled -> deepEqual |
| EDIT-121 S4 | page/modules/editPalette, page/modules/slashMenu | written + 1 marked | scope filter and availability removed -> "the caret is outside a colour code" |
| EDIT-121 S5 | page/modules/slashMenu | written | hostDialog treated as plain -> "img: same Markdown" |
| EDIT-122 S4 | page/modules/pasteUrl | completed (http image, mailto and other paths stay links) + 2 marked | web-scheme test removed in isImageUrl -> '![](mailto:a@b.png)' |
| EDIT-123 S1 | page/modules/commentToggle, page/runtimeBlockEditor | section 3 repair (block editor test) + row marked for the caret | - |
| EDIT-123 S2 | page/modules/commentToggle | row added (two indented lines) + rows marked | indentation dropped -> "[<!-- a -->...]" |
| EDIT-123 S4 | page/modules/commentToggle, page/modules/slashMenu, page/runtimeBlockEditor | completed (Ctrl+/ and Cmd+/ in a table cell) + 2 marked | comment scoped to cells -> true !== false; Alt guard removed -> Ctrl+Alt+/ true !== false; "-->" guard removed -> inverse test fails |
| EDIT-125 S2 | page/modules/cardGridDirectives, page/runtimeDirectiveForms | completed (Cancel button, typing closes) + 1 marked | input no longer closes the form -> "typing in the text box closes the form"; cancel listener removed -> "Cancel closes" |
| EDIT-129 S2 | page/modules/editActions, page/modules/inlineMarkerRefusals | written row (italic between spaces) + rows marked | no pair between spaces -> undefined |
| EDIT-129 S3 | page/modules/editActions | marked | - |
| EDIT-129 S8 | page/modules/editActions, page/modules/inlineMarkerRefusals | written + 2 marked | run not stripped -> "whole run" fails; role refusal removed -> "sub over a backtick" |
| EDIT-129 S9 | page/modules/editActions | marked | - |
| EDIT-131 S4 | page/modules/slashMenu | written | vegaLite listed in MyST -> "myst button vegaLite" |
| EDIT-132 S2 | session/blockReq.requirements, session/toolbarReq.requirements | marked | - |