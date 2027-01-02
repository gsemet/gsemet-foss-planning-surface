# Editing scenarios: a test for each unmarked one, markers checked

## Goal

Every scenario of the editing requirements names a test that proves it. Today 207 of the 732 scenarios name none, on 97 of the 140 editing SwRS.

The markers that exist today are checked too: a marker that names the wrong scenario is moved.

The strict coverage mode, the last change of the series, needs both.

The product does not change: nothing under `src/` is edited, and no StRS changes.

This change comes after `strs-walks-editing` (CR-705), which adds the use case walks and completes 14 real-window tests.

## Words

- **Scenario**: one `### Scenario S<n>` of a SwRS, declared in its `scenarios:`.
- **Marker**: the comment `@tests_req <SwRS-ID>#S<n>` at the test that proves the scenario.
- **Row**: one line of the Input / Outcome table of a scenario, or one case of a data-driven test.

## Decisions

| Decision | What it means here |
| --- | --- |
| The editing scope takes two changes (the owner, walks-editing-Q2, 2026-12-26) | The walks and acceptances are CR-705. The 207 scenarios are here, after it. |
| Existing tests first | An existing test that proves the scenario takes the marker. Else it is completed. A new test is only for a gap. |
| SwRS markers kept | A correct marker stays. A wrong one is moved, never just dropped to make a count right. |
| Strict marker rule | Every state and outcome that the scenario names is checked by the tests marked for it. A marker is never placed by guess. The part of the rule about steps made through the product is for the walks of a StRS path: by the project guidelines, a SwRS scenario may be tested on any bench. |
| CI unchanged | No job, no trigger, no raised limit. |
| The check of the existing editing markers is in this change | It left CR-705 with the scenarios. Section 3. |
| Running batch: batch-16. Spec critic: no | |

## State at `98d52a9f`

- 140 editing SwRS, all `proposed`, with 732 scenarios. 207 have no marker: 83 nominal, 72 boundary, 52 refusal.
- About 1,840 editing markers, in 218 test files.
- Many of the 207 already have a test that only lacks its marker. For example, `session/blockReq.requirements:154` checks EDIT-013 S7 and has no marker at all.

CR-685, CR-692 and CR-705 also touch editing. The coder counts again on the base of the pull request. An unmarked editing scenario added there since is part of this change.

## What changes

### 1. How each scenario gets its test

1. Read the test named in section 2 against the scenario: its GIVEN, its THEN and every row.
2. If it proves the scenario, add the marker.
3. If a row or an outcome is missing, add it, then the marker. Several tests may share a scenario when together they cover it.
4. If no test fits, write one beside the tests of the same SwRS, or on the cheapest bench that can see the behaviour. A test in real VS Code is only for what no other bench can see, since pull requests do not run it.

Rules:

- No existing assertion is weakened or removed.
- In a data-driven test, the marker goes next to the rows it names, not on the whole loop.
- A marker block names at most 3 requirement ids. A second block goes at the assertion it names.
- **Removal.** A scenario is removed only when another one says the same thing, or when no bench can observe it. Its `scenarios:` entry and its section go, and its id is not reused. Each removal is in the pull request with its reason, and in the log. Two to look at: EDIT-103 S2, whose two cases are rows of S3; and EDIT-056 S2, which says what EDIT-069 S1 and S2 say.
- **File size.** A test file has at most 1,500 lines. `editActions.test.ts` has 1,448, `runtimeBlockEditor.test.ts` 1,463 and `scenarioDefinitions1.ts` 1,477, and they receive many markers. A group of tests moves, unchanged and with its markers, to a file beside it, as `editActionsColour.test.ts` did. Notes that name the old file follow.

### 2. The 207 scenarios

Tests are named by path under `test/`, without `.test.ts`, with their line at `98d52a9f`. They were found by title, and only some were read in full: the coder decides. "To write" is what the notes call untested, or what no title or reading showed.

**Blocks (76)**

| EDIT- | Test to read first | To write |
| --- | --- | --- |
| 001 S3 | `core/edits/sourceEdits:91` | |
| 002 S4 S6 | `page/blockReq.requirements:98`, `page/runtimePageControls:204` | S4; the rows of S6 |
| 002 S7 S8 | `scenarioEditModeNoReflow` in `integration/realInput/editorWidgets.ts` | |
| 004 S4 | `page/runtimeBlockSelection:239`, `:622`, `:748` | rows not found there |
| 006 S3 | `page/runtimeBlockEditor:371` | |
| 007 S1 S2 S3 | `page/modules/textEditing:136`, rows "emphasis", "link label", "ambiguous" | S3: the caret at the end of the text |
| 008 S6 S12 | `page/blockReq.requirements:423`, `page/runtimeBlockEditor:294` | |
| 008 S8 S11 | | both; S11 needs a real layout (`visual/`) |
| 009 S5 | `host/previewTiming:421`, its last part | |
| 012 S3 | `session/blockReq.requirements:473`; the cancelled insertion of `integration/previewEditing` | |
| 013 S5 S7 | `session/blockReq.requirements:154` for S7 | S5 |
| 014 S4 S6 S7 | `page/modules/textEditing:52`, `:57`; `page/runtimeBlockEditor:135`, `:240` | |
| 015 S2 S3 S4 S7 | `page/runtimeBlockEditor:940`, `:1068`, `:1033`, `:926`, `:103` | |
| 016 S3 S8 | `page/runtimeBlockEditor:533`, `:861`, `:880`; `page/runtimeContentPatch:90` for S8 | S8: the entry is cleared |
| 017 S1 S3 S6 | `page/runtimeBlockMoves:27`, `:617`, `:699` | |
| 018 S6 | `core/mapping/insertion:56`, `:114` | |
| 019 S4 | `page/runtimeBlockEditor:1227` | |
| 020 S1 S6 S10 | `page/runtimeBlockMoves:57`, `:97`, `:137`; `page/runtimeBlockSelection:563` | |
| 021 S1 S2 | `core/mapping/blockMove:23`, `:33`, `:37`, `:45` | |
| 023 S9 | `core/edits/sourceEdits:217` | the clipboard left untouched |
| 024 S4 | `page/runtimeBlockMoves:234` | the focus and the reason shown |
| 025 S2 S3 S5 S6 S7 | `page/runtimeBlockSelection:81`, `:106`, `:148`, `:72`, `:123`, `:136`, `:239` | |
| 026 S5 | `page/runtimeBlockSelection:178` | |
| 027 S4 S6 S8 | `page/runtimeBlockSelection:409`, `:506`, `:516`, `:535`, `:462`, `:563`; `core/mapping/blockMove:129` | |
| 028 S3 S5 S6 | `page/runtimeBlockSelection:389`, `:308`, `:318`, `:337`, `:372` | S3: the return to the count; S6: the five seconds |
| 029 S2 | `core/mapping/blockRange:48` to `:87`; `core/edits/sourceEdits:293` | |
| 030 S3 S6 | `core/mapping/blockRange:101`, `:118`, `:128` | |
| 031 S1 | | in `session/blockReq.requirements` |
| 032 S1 S3 S9 S10 | `core/state/editLock:106`, `:37`, `:123`, `:172`; `host/previewTiming:371` | |
| 032 S5 | | beside the other content patch tests |
| 033 S4 S8 | `page/runtimeEditorFlush:150`, `:366`; `core/preview/flushWait:44` | S8: the warning really shown by the host |
| 034 S1 S2 S7 | `session/blockReq.requirements:52`, `:72`; `page/blockReq.requirements:578` | the other rows of S2 |
| 035 S2 S3 S4 S7 S9 | `page/fmtableReqFrontmatter.requirements:343`; `page/runtimeScroll:1317`; `session/blockReq.requirements:349`; `page/blockReq.requirements:605` | S2: the hidden table; S3; S7 |
| 039 S2 | `page/runtimeBlockEditor:1295` for its set-up | S2 |
| 042 S3 S8 | `core/protocol/pageToHost:176`, `:237` | |
| 047 S1 | `core/edits/blocksDelete:24`, `:53`; `session/emptiedBlockDelete:19` | |
| 051 S7 | `core/edits/blankRunContainerWrite:307`; `session/blankRunInContainerHost:54` | |
| 052 S5 | `core/mapping/quoteBlankRuns:153`; `core/mapping/blockRange:237` | |

**Raw copy (12)**

| EDIT- | Test to read first | To write |
| --- | --- | --- |
| 055 S2 | `page/runtimeRawCopy:137`, `:163`, `:175` | rows not found there |
| 056 S2, 057 S2 | `core/mapping/rawCopy:142`, `:158`; `core/mapping/rawCopyBalanceNesting:92` | |
| 058 S2 | `core/mapping/rawCopy:283` | |
| 059 S2 | `check_raw_copy_side_by_side` in `visual/capture_raw_copy.py` | |
| 060 S2 | | in `page/runtimeRawCopy` |
| 064 S1, 065 S1, 068 S1 | `core/mapping/rawCopy:12` for the pattern | the three, setting off |
| 067 S2, 068 S2 | `core/mapping/rawCopyBalanceBlocks:104`, `:120`, `:134`, `:154` | cases with both edges inside |
| 069 S3 | `core/mapping/rawCopy:36` | |

**Palette and pickers (74)**

| EDIT- | Test to read first | To write |
| --- | --- | --- |
| 072 S4 S5 S8 | `page/runtimeEditPalette:225`, `:848`, `:868`; `page/modules/editPalette:163`; `page/runtimePaletteActions:560`, `:739` | S8: the buttons of each mode |
| 074 S2 | `page/modules/tocAction:28` | |
| 076 S1 S3 S4 S5 | `page/runtimeEditPalette:944`, `:889`, `:922` | S5 |
| 077 S7 | captures `edit-palette-narrow-360` and `palette-slash/v18` | |
| 078 S2 S4 | `page/runtimeEditPalette:193`, `:177`, `:1088`, `:1105` | |
| 079 S5 | `page/runtimeEditPalette:688`, `:711` | |
| 080 S6 | `page/runtimeBlockEditor:970` | the refused action |
| 081 S3, 082 S2 S3 | `page/modules/editActions:260`, `:347` | |
| 083 S1 S3 S5 | `page/runtimeEditPalette:207`; `page/modules/editActions:326`, `:331` | S5: the name with a space |
| 084 S6 S7, 085 S2 | `page/modules/editActionsColour:65`, `:72`, `:77`, `:87`, `:99`, `:111` | |
| 085 S5 S6 | `page/modules/editPalette:983`; `page/runtimePaletteActions:462`, `:506` | |
| 086 S2 S4 S6 | `page/modules/editPalette:381`, `:423`, `:483`; `page/modules/editActions:598` | |
| 087 S3 S4 S5 S6 | `page/modules/editPalette:293`, `:304`, `:313`; `page/runtimeEditPalette:991`, `:1013`; `page/modules/editActions:586` | |
| 088 S2 | `page/modules/editActions:198` | |
| 089 S2 S5 | `page/runtimeEditPalette:494`, `:554` | |
| 090 S2 S4 S5 | `page/runtimeEditPalette:545`, `:562`; `page/modules/editActions:515`, `:1203`, `:1225`, `:1230` | |
| 091 S5 | `page/modules/editActions:1138` | |
| 093 S2 S4 | `page/modules/editPalette:559`, `:570`, `:649`, `:658`; `page/modules/editActions:665` | |
| 095 S2 | `page/modules/editActions:857` | |
| 096 S1 S2 S4 S5 | `page/modules/editActions:921`, `:950`, `:959`; `page/runtimePaletteActions:28` | |
| 097 S2, 098 S1 S3 S4 S5, 099 S3 | `page/modules/editActions:983`, `:352`, `:993`, `:1018` | |
| 100 S3 | `page/modules/editPalette:820` | the arrow keys |
| 101 S3 | `page/modules/editActions:1042` | the 200 characters; the selection with a backtick |
| 102 S4 | `core/mapping/mystTargets:68`; `session/paletteReq.requirements:314` | the other answers of the host |
| 103 S2 S3 | `page/modules/editActions:1060` | the comma, the empty key, the backtick, the angle bracket and the line break |
| 104 S3 S4 S6 S8 | `page/modules/editActions:1155`, `:1148`; `page/runtimePaletteActions:245`, `:359` | S8 |
| 105 S4 S6 S8 S9 | `page/runtimePaletteActions:215`, `:385`, `:312`; `page/modules/figureDirective:129` | S8; every message of S9 but the width |
| 106 S1 S2 S3 S6 | `page/runtimePaletteActions:280`, `:385`, `:303`; `page/modules/figureDirective:84`, `:113` | |
| 107 S2 S5 | `core/mapping/mystTargets:28`; `session/paletteReq.requirements:222`, `:257` | |
| 108 S1 S2 S6 | `integration/mystPickers`; `session/paletteReq.requirements:50`, `:245`, `:275`, `:284` | S6: the thrown value that is not an Error |
| 109 S4 | `session/paletteReq.requirements:303`; `core/mapping/imageReference:14`, `:27` | |

**Paste (12)**

| EDIT- | Test to read first | To write |
| --- | --- | --- |
| 111 S1 S2 | `page/runtimePaletteActions:775`, `:797`, `:813` | |
| 112 S2 S4 S5 | `page/runtimePaletteActions:876`; `core/protocol/pageToHost:276` | S2; in S4, the closed editor and the clamped positions |
| 113 S1 S2 S3 S4 S7 | the rows of `core/paste/htmlToMarkdown`; `core/paste/htmlToMarkdown.holes:12`, `:39` | |
| 114 S2 S3 | the rows "link, inline code" and "unsafe link" of the same file; `core/paste/htmlToMarkdown.holes:27` | |

**Slash menu (22)**

All in `page/modules/slashMenu`, unless another file is named.

| EDIT- | Test to read first | To write |
| --- | --- | --- |
| 115 S2 S3 S4 | `:141`, `:166`, `:188`, `:209`, `:153` | |
| 116 S3 S6 S8 | `:259`, `:466`, `:549`, `:561`; `page/modules/inlineCodeAction:229` | |
| 117 S2 S4 | `:324`, `:390` | |
| 118 S2 S3 S6 S7 S8 | `:422`, `:435`, `:486`, `:576`, `:549`, `:620`, `:590`, `:613`; `page/runtimeEditorFlush:64` for the lost focus | S7: the editor that finishes |
| 119 S1 S2 S4 | `:641`, `:664` | S4: a label that holds a tag |
| 120 S1 S2 S4 | `:681` | |
| 121 S3 S4 S5 | `:767`, `:247`, `:312`, `:498`, `:754`; `page/modules/editPalette:1062` | rows not found there |

**Other keys and actions (11)**

| EDIT- | Test to read first | To write |
| --- | --- | --- |
| 122 S4 | `page/modules/pasteUrl:29`, `:52` | |
| 123 S1 S2 S4 | `page/runtimeBlockEditor:970`, `:1022`; `page/modules/commentToggle:48`, `:54` | |
| 125 S2 | `page/runtimePaletteActions:1000`; `page/modules/cardGridDirectives:15` | typing while the form is open |
| 129 S2 S3 S8 S9 | the rows of `page/modules/editActions:83`; `:229`, `:1008`, `:1105` | S8: the selection that holds its markers |
| 131 S4 | `page/modules/slashMenu`, `page/modules/editPalette` | commands not checked there |
| 132 S2 | `session/toolbarReq.requirements:789`, its last part | |

### 3. The existing markers

The scopes were renumbered on 2026-12-16. The coder reads each `@tests_req` of the 140 editing SwRS against its test:

- a marker that names the wrong scenario moves to the right one;
- a marker on a test that proves no scenario of that SwRS is removed;
- a scenario left without a test by this gets one, by section 1.

These were already seen, by reading the test:

| Test | Marked | It checks |
| --- | --- | --- |
| `core/protocol/pageToHost:219` | 020 S4 S5, 042 S7 S10 | 042 S7 only |
| `core/protocol/pageToHost:237` | 042 S7 S9 | 042 S8, S9 and S10 |
| `core/protocol/pageToHost:276` | 112 S3 | 112 S5 |
| `core/protocol/pageToHost:438` | 042 S4 S5 | a properties save, not a block edit |
| `core/mapping/insertion:98`, `:114` | 018 S2; 018 S5 | 018 S4; 018 S6 |
| `core/paste/htmlToMarkdown`, all 13 rows | 113 S8 | each row its own scenario |
| `core/paste/htmlToMarkdown.holes:12`, `:19`, `:39` | 113 S9; S5 S6; S8 S9 | 113 S1; S5; S2 |
| `core/paste/htmlToMarkdown.holes:27` | 114 S1 | 114 S3 |
| `session/blockReq.requirements:52`, `:349` | 034 S6; 035 S1 S5 | 034 S2; 035 S4 S5 |
| `session/paletteReq.requirements:74` | 108 S4 S5 | 108 S3, not S4 |
| `page/paletteReq.requirements:41` | 105 S5 S10 | 105 S10 |
| `page/runtimeBlockEditor:970`, `:1295` | 123 S3; 039 S1 S3 | 123 S1; 039 S1 |
| `page/modules/editActions:644`, `:1148` | 093 S3; 104 S2 S7 | 093 S1; not 104 S7 |
| `page/modules/editActions:906`, `:1105` | 129 S6 S7; 129 S7 | 129 S7; 129 S6 and a case of S8 |
| `page/modules/inlineCodeAction:229`, `:270` | 116 S1; 116 S2 | 116 S8; 116 S7 |
| `page/modules/slashMenu:681` | 120 S5 S6 | 120 S1 S2 S4 |
| `page/modules/textEditing:136`, every row | 007 S4 | S1, S2 and S3 for the rows of section 2 |

### 4. Requirements

- The notes of a SwRS are corrected when they stop being true, such as "untested" where a test now exists. Some are already wrong: a test exists for the lost focus of EDIT-118 S7 and for the out-of-date answers of EDIT-108 and EDIT-109.
- The notes of 14 SwRS name `test/integration/realInput/markers.ts`, a file that no longer exists: EDIT-009, 011, 014, 015, 016, 017, 024, 027, 033, 035, 078, 105, 116 and 118. They name the file that holds the test.
- The statements and the kept scenarios are not reworded.
- `just requirements-update`, its generated files, and a dated entry in `requirements/tiers/log.md` with the removals.

### 5. Order of the commits

One commit per part of section 2, in that order: blocks, raw copy, palette and pickers, paste, slash menu, other keys. Each one holds the marker repairs of its SwRS, and leaves `just check` green.

## Where the tests run

- Most of the tests are unit tests. They run on every pull request, on Linux and on Windows.
- The checks of `test/visual/` run in the visual jobs. This pull request runs them, because it changes `test/page/`.
- `test/integration/` does not run on a pull request. If this change touches the code of a test there, and not only its markers, a heavy run on the branch proves it (`gh workflow run ci.yml --ref <branch> -f heavy=true`).

## Out of scope

- Any change under `src/`. A bug found on the way is reported, not fixed here.
- The text of any StRS, and the walks and acceptances of its paths (CR-705).
- The scenarios and markers of the other 12 scopes, table editing included. A test that carries markers of another scope keeps them.
- The switch of the coverage mode and the check that refuses an unmarked scenario: they are the last change of the series.
- A new CI job or trigger.

## Evidence

Every check reads the files of the head under test.

- **C1**: `okfreq trace requirements --json` gives the markers in `scenario_markers`. Compared with the `scenarios:` of the 140 editing SwRS, it leaves no scenario without a `tests` marker. The same count on the base of the pull request gives the number before.
- **C2**: the pull request has a table of the 207 scenarios, and of any added on the base: the test marked, completed or written, or the removal with its reason. The four numbers add up to the total.
- **C3**: on at least 20 scenarios chosen by the verifier, from all six parts and with some of each kind of outcome, the marked tests check every state, outcome and row of the scenario.
- **C4**: each written or completed test fails when its behaviour is broken. For each one the pull request names the temporary break in `src/` and the assertion that failed; the breaks are not committed.
- **C5**: the pull request gives the number of existing markers read and lists each correction, those of section 3 included. On 20 others chosen by the verifier, the marker names the scenario its test checks.
- **C6**: no existing assertion is lost. The difference with the base removes no `assert` line, except in a test moved to another file, where it is found again unchanged.
- **C7**: each removed scenario is gone from `scenarios:` and from the body of its SwRS, no marker names it, and it is in `requirements/tiers/log.md` with its reason.
- **C8**: no editing SwRS names a test file that does not exist, nor calls untested a case that a test now checks.
- **C9**: `just check` passes, `check-markers`, `check-limits` and `requirements-lint` included, with no growth of a baseline.
- **C10**: the pull request CI is green at the final head, the four visual jobs included. If the code of a test in `test/integration/` changed, the pull request links a green heavy run of the jobs that run it.
- **C11**: the difference with the base holds no file under `src/` or `.github/`, no text change in a StRS, and no reworded statement or scenario of a SwRS.

## The coder stops and reports when

- the product does not do what a scenario says: the coder reports the scenario and the failing test, changes neither `src/` nor the scenario, and goes on with the others;
- a scenario can be tested only by changing `src/`, and nothing else says the same thing;
- an editing SwRS has become `approved` and one of its scenarios would be removed;
- `strs-walks-editing` is not in the base when the change starts;
- the work does not fit in its rounds: the report names the parts of section 2 that are finished.

## Questions for the Chief of Staff

None.
