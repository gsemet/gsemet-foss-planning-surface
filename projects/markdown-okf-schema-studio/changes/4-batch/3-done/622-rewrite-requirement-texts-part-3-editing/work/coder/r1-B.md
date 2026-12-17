# Round 1, part B: SwRS-MDOKFSTUDIO-EDIT-046..090

## Checklist

- Title third person, 70 characters or fewer, no imperative: done (45 of 45)
- Description one EARS sentence, one SHALL, 60 words or fewer, subject Markdown OKF Studio: done (45 of 45)
- No message name, attribute, setting key, px/ms or backtick in a description: done; details moved to Verification notes or scenarios
- Every scenario heading `### Scenario S<n> (<kind>): Title`, frontmatter `scenarios:` rebuilt from the headings: done
- Section order Normative behavior, scenarios, Verification notes, Known issues, Related requirements; template comments removed: done
- `title` equals the `##` heading and `description` equals the Normative behavior text (checked by script for all 45): done
- No SwRS split, no `okfreq new`, no edit of log.md, src/, test/, or Links blocks: done
- Notes filled from the cited tests: done, with a `Note:` or `Method:` line where a case is deduced from code
- Mapping-id BLOCK-047 (Rationale to remove): open: not in my range (EDIT-046..090), nothing to do

## Split candidates

- EDIT-072: S7+S10 start mode and stored choice, S8 cell formatting group (TABLE-012), S9 slash commands per mode (EDIT-131). Description keeps the main behaviour.
- EDIT-077: S5 caret kept in view and S6 native scroll padding, versus placement and stick (S1-S4, S7-S9).
- EDIT-079: a press keeps the text-box focus (S2, S3) versus leaving the frame saves once (S1, S4, S5, S6).
- EDIT-088 (weak): running the shortcut (S1, S2, S4, S5) versus naming it in the tooltip (S3, S6); tests editActions.test.ts and runtimeEditPalette.test.ts carry both.
- EDIT-068 (three element kinds) and EDIT-070 S4 (no sibling hover rule) read as one rule each, not split.

## Uncovered scenarios (no `@tests_req` marker or no test)

- EDIT-051 S7 (new: block typed inside a quote or container takes its markers). Likely tests: test/core/edits/blankRunContainerWrite.test.ts, test/core/mapping/blankRunContainer.test.ts, test/session/blankRunInContainerHost.test.ts. No marker yet.
- EDIT-052 S5 (new: quote runs and the final line break). Tests exist (test/core/mapping/quoteBlankRuns.test.ts, blockRange.test.ts) without a marker.
- EDIT-076 S5 (composition), deduced from code, no test.
- Untested cases named in the notes: EDIT-072 same-mode case and cell group follow-ups; EDIT-077 scroll padding and the 520 px media rule; EDIT-080 manual splice fallback, no edit of a matched shortcut, slash menu without reason; EDIT-083 S5 invalid language name (deduced from insertCodeFence); EDIT-090 S3 unbalanced parentheses (deduced from linkEdit).

## Meaning corrected

None. EDIT-071 only had its malformed scenario headings fixed.

## Known issues

- EDIT-056: two limits moved from S2 into a Known issues section (a tight-list heading, and a definition list with display math).

## Requirements in the wrong scope

- The raw-copy group EDIT-054..069 (derived from the raw-copy StRS, setting for edge balancing) is a candidate for scope `preview`; it is copy behaviour, not editing. Not moved (no id change allowed here).

## Every SwRS read: split / one behaviour + reason

- EDIT-046: one behaviour: the editor closes and nothing is written (page compare, host done answer are two sides of it; S1..S3)
- EDIT-047: one behaviour: placeholder, alert and container cases are scenarios S3..S5
- EDIT-048: one behaviour: refusals (include, stale, frontmatter) are scenario S4
- EDIT-049: one behaviour: showing blank lines; the places where nothing is shown are S6
- EDIT-050: one behaviour: keyboard and pointer reach; Delete needs selection and exclusion from ranges are S3
- EDIT-051: one behaviour: S7 added for the quote and container clause of the old text; empty Done, Cancel, stale are scenarios
- EDIT-052: one behaviour: S5 added for the quote run and final line break clause
- EDIT-053: one behaviour: the page and the host answers are its two sides; the failures are S2
- EDIT-054: one behaviour: host posts and page drops are the two ends of one hand-over of the source text
- EDIT-055: one behaviour: the take-over of a native copy; the cases that stay native are S2
- EDIT-056: one behaviour: the verbatim cut; the two known limits moved to Known issues
- EDIT-057: one behaviour: whole-construct copy
- EDIT-058: one behaviour
- EDIT-059: one behaviour
- EDIT-060: one behaviour
- EDIT-061: one behaviour: setting on balances, off is verbatim (S1 is the off case)
- EDIT-062: one behaviour: both edges inside one construct is S2
- EDIT-063: one behaviour
- EDIT-064: one behaviour: both edges inside copies the code alone (S2)
- EDIT-065: one behaviour: cell and rows are the two sizes of the same table copy
- EDIT-066: one behaviour: item marker and shift
- EDIT-067: one behaviour: marker for ATX, underline for setext
- EDIT-068: one behaviour: framing lines of three element kinds (candidate for a later split by element kind, not one distinct behaviour: same balancing rule)
- EDIT-069: one behaviour: S3 is the refusal case
- EDIT-070: one behaviour: show the bar under the pointer; S4 (no sibling hover rule) is the constraint on how, kept as a refusal scenario
- EDIT-071: one behaviour: S2 is the host side of the same refusal
- EDIT-072: one main behaviour kept (description was already the main behaviour); SPLIT CANDIDATE, see notes: S7+S10 start mode, S8 cell group, S9 slash commands per mode
- EDIT-073: one behaviour
- EDIT-074: one behaviour: the listing per mode is S2
- EDIT-075: one behaviour: drop writes references; the refusals and boundaries are S3 and S4
- EDIT-076: one behaviour; S5 (composition) deduced from code, no test
- EDIT-077: one main behaviour (placement and reach); SPLIT CANDIDATE: S5 caret kept in view and S6 native scroll padding are a separate behaviour
- EDIT-078: one behaviour: popover life cycle; the alert list under the caret is S1
- EDIT-079: two clauses of one focus rule kept in one sentence; SPLIT CANDIDATE: press keeps text-box focus (S2, S3) vs leaving the frame saves once (S1, S4, S5, S6)
- EDIT-080: one behaviour: applying an action; no-edit cases are S3..S5
- EDIT-081: one behaviour
- EDIT-082: one behaviour
- EDIT-083: one behaviour: Code block language fence (menu list S1-S2, wrap S3-S4, no language S5)
- EDIT-084: one behaviour: picker applies a safe colour span (contents S1, apply S2-S6, refusals S3, S7)
- EDIT-085: one behaviour: colour code button; hidden cases are S2 table
- EDIT-086: one behaviour: picker (S1-S4) and the action it calls (S5-S6)
- EDIT-087: one behaviour: size grid; 9 by 9 and the Table size label are carried by S1, S2
- EDIT-088: one behaviour: shortcut keys with their tooltip; SPLIT CANDIDATE (weak): running the shortcut (S1, S2, S4, S5) vs naming it in the tooltip (S3, S6)
- EDIT-089: one behaviour
- EDIT-090: one behaviour

## Old title to new title

| Id | Old title | New title |
| --- | --- | --- |
| EDIT-046 | A block editor left without a change, or whose final save writes nothing, always closes | A block editor left without a change closes and writes nothing |
| EDIT-047 | An emptied top-level block or list item is deleted with its separator when the writer commits it | An emptied block or list item is deleted with its separator |
| EDIT-048 | Delete block deletes the blocks of a selection with one separator in one undo step | A block selection is deleted with one separator in one undo step |
| EDIT-049 | Edit mode shows each shown blank line as a blank-line block | Edit mode shows each blank line as a blank-line block |
| EDIT-050 | A blank-line block takes the arrows, Enter and a click | A blank-line block takes the arrows, Enter and a click |
| EDIT-051 | Typing or pasting in a blank-line block writes the text in place of that blank line | Typing or pasting in a blank-line block replaces that blank line |
| EDIT-052 | Removing a blank-line block removes that one blank line | Removing a blank-line block removes that one blank line |
| EDIT-053 | Every final save of a block or cell editor ends | Every final save of a block or cell editor ends |
| EDIT-054 | The host gives the page the source text of the render it shows | The page holds the source text of the render it shows |
| EDIT-055 | The raw copy takes over a native selection except where the browser's copy must stay | A copied native selection puts the source text on the clipboard |
| EDIT-056 | Each edge of a copied selection maps to a character of the source and the cut is verbatim | A copied selection is the source cut verbatim between its two edges |
| EDIT-057 | A copied selection gives the source of generated content and included blocks whole | A copied selection gives generated and included content as source |
| EDIT-058 | Select all and copy gives the whole source exactly | Select all and copy gives the whole source exactly |
| EDIT-059 | A copied selection never holds interface chrome nor the text of an old-side card | A copied selection leaves out interface chrome and old-side cards |
| EDIT-060 | The raw copy puts Markdown as plain text and the rendered selection as HTML | A copy sets plain text to Markdown and HTML to the rendered selection |
| EDIT-061 | The raw copy balances its edges only when the opt-in setting is on | The raw copy balances its edges only when the opt-in setting is on |
| EDIT-062 | An inline construct cut by an edge is balanced with its delimiters | An inline construct cut by an edge is balanced with its delimiters |
| EDIT-063 | A container cut by an edge is balanced with its opening and closing lines | A container cut by an edge is balanced with its framing lines |
| EDIT-064 | A code block cut by an edge is balanced with its fences | A code block cut by an edge is balanced with its fences |
| EDIT-065 | A table cut by an edge is copied as whole rows or as one cell | A table cut by an edge is copied as whole rows or as one cell |
| EDIT-066 | A list item cut by an edge keeps its marker and a shifted indentation | A list item cut by an edge keeps its marker and shifted indent |
| EDIT-067 | A heading cut by an edge keeps its marker or its underline | A heading cut by an edge keeps its marker or its underline |
| EDIT-068 | A definition, an HTML block or a footnote cut by an edge is balanced | A definition, an HTML block or a footnote cut by an edge is balanced |
| EDIT-069 | An edge the alignment cannot place snaps to its whole element | An edge the alignment cannot place snaps to its whole element |
| EDIT-070 | The block actions bar follows the pointer without a sibling hover rule | The actions bar of the block under the pointer is shown |
| EDIT-071 | An edit too big to save from the preview is refused with a message | An edit too big to save from the preview is refused with a message |
| EDIT-072 | The palette mode decides the button sets, in registry order | The palette mode decides the button sets, in registry order |
| EDIT-073 | Every edit bar button shows the slide-in tooltip | Every edit bar button shows the slide-in tooltip |
| EDIT-074 | The Table of contents action inserts a [TOC] marker | The Table of contents action inserts a [TOC] marker |
| EDIT-075 | Files dropped from the Explorer become links or images at the drop point | Files dropped from the Explorer become links or images |
| EDIT-076 | Cmd/Ctrl+Shift+M reaches the mode select and Escape or Enter returns to the text | A key chord moves focus to the palette mode select and back |
| EDIT-077 | The palette is a toolbar above the editor that sticks over a tall editor | The palette sits above the editor and sticks over a tall one |
| EDIT-078 | Palette popovers open in the frame, one at a time, and Escape or typing closes them | A palette popover opens in the frame and closes on Escape or typing |
| EDIT-079 | Leaving the frame from a palette control saves once and a press keeps the text box focus | A palette control press keeps the focus, leaving the frame saves once |
| EDIT-080 | A palette action edits in one undo step or leaves the text unchanged and says why | A palette action edits in one undo step or leaves the text as is |
| EDIT-081 | The Heading list sets the heading level of the touched lines | The Heading list sets the heading level of the touched lines |
| EDIT-082 | Horizontal rule puts three dashes between blank lines | Horizontal rule puts three dashes between blank lines |
| EDIT-083 | The Code block list wraps lines in a fence of a highlighted language | The Code block list wraps lines in a fence of a highlighted language |
| EDIT-084 | The Colour picker wraps the selection in a safe colour span | The Colour picker wraps the selection in a safe colour span |
| EDIT-085 | The Colour code button edits a colour code at the caret | The Colour code button edits a colour code at the caret |
| EDIT-086 | The Emoji picker filters and inserts one pictograph | The Emoji picker filters and inserts one pictograph |
| EDIT-087 | The Table button opens a 9 by 9 size grid and inserts a table of the chosen size | The Table button opens a size grid and inserts a table of that size |
| EDIT-088 | Cmd or Ctrl with B, I or K runs Bold, Italic or Link on the platform's command key | Cmd or Ctrl with B, I or K runs Bold, Italic or Link |
| EDIT-089 | The Link button opens a labelled link panel prefilled from the selection | The Link button opens a link panel prefilled from the selection |
| EDIT-090 | The link panel writes a safe inline Markdown link | The link panel writes a safe inline Markdown link |

## Gate results

- `uv run --no-sync --group requirements python scripts/check_requirement_wording.py requirements`, filtered on EDIT-046..090: no line for my files (no one-shall, length or implementation-detail warning).
- `uv run --no-sync --group requirements okfreq validate requirements --project-root .`: no error in my range. Warnings only (W2 broken cross-link) on example link text inside tables of EDIT-075, 080 and 090, in the same style as other files outside my range (GFM-016, MDEXT-002, MYST-001, REVIEW-046).
- Structure script `work/scratch/r1B/verify.py` (title and description equality, section order, scenario ids and kinds, no subject other than Markdown OKF Studio): pass for all 45 files.
