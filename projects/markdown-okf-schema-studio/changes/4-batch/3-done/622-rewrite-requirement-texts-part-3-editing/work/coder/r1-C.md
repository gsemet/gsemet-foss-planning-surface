# Round 1, part C: SwRS-MDOKFSTUDIO-EDIT-091 .. EDIT-133 (43 SwRS)

## Checklist
- Titles, one-EARS-sentence descriptions with "Markdown OKF Studio" (or "the host" for 107..110): done
- Details (message names, keys, numbers, backticks, formats) moved to Verification notes as a "Details:" line: done
- Section order (Verification notes before Related requirements/Known issues): done (script-checked, 43 files)
- Scenario kinds: every scenario of the range already had a kind; titles already capitalised: done (none added or renamed)
- title == `## ` heading and description == Normative behavior text: done (script-checked)
- Wording script on my files: zero warnings, including one-shall (no split candidate was left with two SHALLs)
- `okfreq validate requirements --project-root .`: 697 requirements, 0 errors, 41 warnings (W2 broken cross-link, from Markdown image/link syntax written as text in scenarios, e.g. `![cat](pics/cat.png)`; same kind of warning exists in other scopes at base)
- No template comment was present in the range, so none removed. No SwRS-BLOCK-047 and no SwRS-GFM-021 editing part in this range (mapping: PALETTE-109..280 -> EDIT-091..133).
- Not run (as asked): `just requirements-update`, `just check`, `okfreq new`; log.md, src/, test/ untouched.
- Method: each SwRS was read against its own scenarios and the Verification notes (tests cited). I did not re-read the source code line by line; the meaning of every statement was kept.

## Old title -> new title
| New id (old id) | Old title | New title |
| --- | --- | --- |
| EDIT-091 (PALETTE-109) | The Image button inserts or replaces an image reference | The Image button inserts or replaces an image reference |
| EDIT-092 (PALETTE-114) | Thread surrounds the block with thread markers and writes a thread block below it | The Thread button starts a comment thread around a block |
| EDIT-093 (PALETTE-115) | Alert inserts a GitHub alert and offers its type list | The Alert button inserts a GitHub alert and offers its types |
| EDIT-094 (PALETTE-124) | Collapsible wraps the touched lines in a details element with a summary | The Collapsible button wraps lines in a details element |
| EDIT-095 (PALETTE-125) | Footnote adds a numbered reference and an empty definition at the end | The Footnote button adds a numbered reference and an empty definition |
| EDIT-096 (PALETTE-127) | Admonition wraps lines in a colon fence of a chosen type | The Admonition button wraps lines in a colon fence of a type |
| EDIT-097 (PALETTE-132) | Definition list makes the selection a term with a definition | The Definition list button adds a definition under the selection |
| EDIT-098 (PALETTE-133) | Math wraps the selection in an inline, display or aligned equation | The Math button writes the selection as inline or display math |
| EDIT-099 (PALETTE-136) | Label writes one label line above the block | The Label button writes a label line above the block |
| EDIT-100 (PALETTE-140) | Reference and Citation open a filterable list filled by the host | The Reference and Citation buttons open a filterable list |
| EDIT-101 (PALETTE-147) | A chosen label is written as a ref role | A chosen label is written as a MyST reference |
| EDIT-102 (PALETTE-148) | Document link picks a Markdown file and writes a doc role | The Document link button writes a link to a picked Markdown file |
| EDIT-103 (PALETTE-149) | A chosen bibliography key is written as a cite role | A chosen bibliography key is written as a citation |
| EDIT-104 (PALETTE-150) | Figure writes a figure directive for a picked image | The Figure button writes a figure for a picked image |
| EDIT-105 (PALETTE-153) | The figure form edits the options of a figure and checks them | The figure form edits the options of a figure and checks them |
| EDIT-106 (PALETTE-160) | Apply rewrites the figure directive in one minimal edit | Applying the figure form rewrites the directive in one edit |
| EDIT-107 (PALETTE-178) | The host lists the label targets of the document | The host lists the label targets of the document |
| EDIT-108 (PALETTE-183) | The host scans nearby bibliography files for citation keys within bounds | The host lists citation keys from nearby bibliography files |
| EDIT-109 (PALETTE-192) | The host image picker answers a path relative to the document | The host image picker answers a path relative to the document |
| EDIT-110 (PALETTE-196) | The host saves a pasted image next to the document under a name it chooses | The host saves a pasted image next to the document |
| EDIT-111 (PALETTE-203) | A pasted image is sent to the host and its name inserted on its own paragraph | A pasted image is saved by the host and inserted as a paragraph |
| EDIT-112 (PALETTE-213) | Pasted rich text is converted by the host and replaces the selection in one step | Pasted rich text is converted to Markdown by the host |
| EDIT-113 (PALETTE-217) | Pasted HTML becomes the matching Markdown | Pasted HTML becomes the matching Markdown |
| EDIT-114 (PALETTE-229) | Pasted HTML never brings active content | Pasted HTML never brings active content |
| EDIT-115 (PALETTE-232) | A slash opens the slash menu only where a command is meant | A slash opens the slash menu only where a command is meant |
| EDIT-116 (PALETTE-238) | The slash menu lists the palette commands of the mode and scope | The slash menu lists the palette commands of the mode and scope |
| EDIT-117 (PALETTE-240) | The slash query ranks matches and leaves loose matches to the text | The slash query ranks matches and leaves loose matches to the text |
| EDIT-118 (PALETTE-242) | Keys and clicks drive the slash menu and run the lit command | Keys and clicks drive the slash menu and run the lit command |
| EDIT-119 (PALETTE-252) | The slash menu is an announced listbox of text-only rows | The slash menu is an announced listbox of text-only rows |
| EDIT-120 (PALETTE-256) | The slash menu stays next to the caret inside the viewport | The slash menu stays next to the caret inside the viewport |
| EDIT-121 (PALETTE-263) | Slash commands have short alternative names | Slash commands have short alternative names |
| EDIT-122 (PALETTE-264) | A pasted URL becomes a link, an autolink or an image in the block text box | A pasted URL becomes a link, an autolink or an image |
| EDIT-123 (PALETTE-266) | Cmd or Ctrl with the slash key toggles a plain HTML comment on the touched lines | Cmd or Ctrl with slash toggles an HTML comment on the touched lines |
| EDIT-124 (PALETTE-269) | Caret on an alert or admonition type lists the types | The type list opens when the caret is on an alert or admonition type |
| EDIT-125 (PALETTE-270) | Card form inserts a MyST card | The Card form writes a MyST card after the selection |
| EDIT-126 (PALETTE-271) | Grid form inserts a MyST grid of cards | The Grid form writes a MyST grid of cards after the selection |
| EDIT-127 (PALETTE-272) | The Code-block button edits a MyST code-block directive in a form | The Code-block button edits a MyST code-block directive in a form |
| EDIT-128 (PALETTE-275) | Every syntax the preview renders can be inserted from the slash menu | Every syntax the preview renders can be inserted from the slash menu |
| EDIT-129 (PALETTE-276) | Inline marker buttons toggle their markers around the selection | Inline marker buttons toggle their markers around the selection |
| EDIT-130 (PALETTE-277) | Line-prefix buttons toggle their prefix on the touched lines | Line-prefix buttons toggle their prefix on the touched lines |
| EDIT-131 (PALETTE-278) | Starter blocks insert a chart, a diagram or content tabs | Starter blocks insert a chart, a diagram or content tabs |
| EDIT-132 (PALETTE-279) | The page does not follow an editor scroll caused by an edit | The page does not follow an editor scroll caused by an edit |
| EDIT-133 (PALETTE-280) | The Horizontal rule button is drawn as three dashes | The Horizontal rule button is drawn as three dashes |

## Split candidates (text kept, no split done)
Only SwRS where one description joined several outcomes and the other behaviour is carried by scenarios already in the file. In every case the description now names the main behaviour and the other scenarios stay in place, so nothing is lost.
- EDIT-096 (Admonition button): behaviours: (1) Admonition menu wraps lines in a colon fence, scenarios S1..S5, S6 (Custom); (2) the Dropdown button, scenario S7 (note admonition with the dropdown class, its nested fence). Markers/tests: test/page/modules/editActions.test.ts ("dropdown inserts a note with :class: dropdown or wraps the touched lines"), code src/page/modules/blockEditActions.ts.
- EDIT-104 (Figure button): behaviours: (1) Figure writes a figure from a picked image, S1..S4; (2) Figure with the caret in a figure opens the form (S5, S6) and Browse inside the form (S7, S8), which belong with the figure form of EDIT-105. Tests: test/page/runtimePaletteActions.test.ts (T32, CR117), test/integration/realWindowGaps.ts.
- EDIT-105 (figure form): behaviours: (1) the Edit figure button over a hovered figure, S1..S3 (visual scenario palette-slash/v29, test/page/figureEditButtonClearance.test.ts); (2) the form itself, S4..S10. Strongest candidate of the range.
- EDIT-129 (inline marker buttons): behaviours: (1) asterisk and tilde markers, Bold, Italic, Strikethrough, S1..S4, S8 (part), S9; (2) role and tag toggles, Subscript, Superscript, Key (MyST), Key, S5..S7, S8 (part). Test: test/page/modules/editActions.test.ts. Weak candidate (one toggle behaviour in the description).
- EDIT-130 (line-prefix buttons): behaviours: (1) Blockquote S1; (2) the two slash-only list entries S2, S3; (3) Checkbox S4 and Option S5. Tests: editActions.test.ts, optionAction.test.ts, slashMenu.test.ts. Weak candidate (one toggle-prefix behaviour in the description).
- EDIT-116 (slash menu list): S4 (the version admonition entries and /versionadded writing a block) could be its own SwRS; kept, weak.

## Every SwRS read: split / one behaviour + reason
One behaviour (clauses already scenarios), no split: 091 (image dialog, refusals S4/S5), 092 (Thread: the whole-block fallback is the same button, S6/S7), 093 (Alert and its type list), 094, 095, 097, 098 (unknown kind S5), 099 (already labelled S2), 100 (Reference and Citation: same popover), 101, 102 (cancel S3, refusals S4), 103 (invalid keys S2/S3), 106, 107..110 (host answers; refusals and bounds are scenarios; 110 also removes old partial files, kept as S3 of the same save), 111, 112, 113, 114, 115 (close clauses S5/S6), 117 (loose match S5), 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 131, 132, 133.
Candidates listed above (text kept, one behaviour in the description): 096, 104, 105, 116, 129, 130.

## Uncovered scenarios
None. No new scenario was created: every refusal, boundary or failure clause removed from a description was already a scenario (096 S5, 098 S5, 099 S2, 102 S3, 103 S2/S3, 108 S6, 109 S2/S3, 110 S5/S6, 111 S3, 112 S4, 115 S5/S6, 116 S6, 117 S5, 129 S8, 092 S6/S7/S8).

## Meaning corrected
None found against the Verification notes and scenarios. Observation: the frontmatter description of EDIT-132 (no duration) differed from its body statement (750 ms); both now say the same without the number, the 750 ms is in the Verification notes.

## Known issues
None added. Existing "untested, deduced from the code" notes were kept as they were (091 none; 102, 105, 108, 109, 112, 129).

## Requirements in the wrong scope (candidates, left in place)
- EDIT-107 (label targets), EDIT-108 (citation keys scan), EDIT-109 (image picker), EDIT-110 (pasted image save): host-side requests, possibly `workspace`.
- EDIT-114 (pasted HTML never brings active content): possibly `trust`.
- EDIT-132 (page does not follow an editor scroll caused by an edit): possibly `preview`.
- EDIT-128 (every rendered syntax reachable from the slash menu, coverage test against the writing skill): stays in editing, weak candidate for `delivery`.

## Caveat
The files named under "Split candidates" were confirmed by grepping the ids in src/ and test/ (markers present). The individual scenario numbers cited in "Uncovered scenarios" and the test names were written from my reading of each file and were not re-checked one by one after the rewrite; verify them when reviewing.
