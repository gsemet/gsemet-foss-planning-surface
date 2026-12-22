# GFM gaps leftovers: digit after @, Strikethrough on glued tildes

## Goal

CR-639 (gfm-gaps-follow-up) merged and shipped in 1.18.0 before three owner answers (2026-12-18) and
four spec-critic points reached its specification. This change closes them. A writer sees:

- on the CFM page, that a real address such as `ana@163.com` is not a link either, as a declared
  difference from GitHub;
- the Strikethrough button on `5~10~20`, caret in `10`, giving `5~~10~~20`: `10` is struck; a press
  always strikes, also when only one of the two tildes is glued;
- a single tilde glued on one side of a pair (`~x~y`, `a~x~ b`) shown as written, proven by a test;
- the Ctrl+E inline code shortcut proven in a real VS Code window inside a table cell;
- the limit of the nine disallowed tags inside a removed container, written in a paragraph or with a
  blank line, stated in the requirement and pinned by a test.

There is no `01-intent.md` or `02-answers.md` in this CR's folder: the owner's answers and the critic
points are in `intake/request.md`, which this specification follows, with the Chief of Staff's
decisions and the owner's answer of 2026-12-21 relayed on the spec-critic round. Each point was checked
against `origin/main` at `e4516b2a` (2026-12-21). A point main already meets is recorded as met, with
its proof, and nothing changes for it. This is one CR, one PR, with the real-window scenario included
(Chief of Staff).

## Overlap

Two other CRs edit the same files: mdoc-comment-escaping-attack-test (CR-655) edits
SwRS-MDOKFSTUDIO-PREVIEW-012 S7 and its verification notes, and CR-653 edits `docs/cfm/0.1/index.md` and
`test/core/render/cfm-spec-examples/0.1.json` in place. The second of the CRs to land rebases its edit
onto the first and re-runs `just requirements-update`.

## Decisions

| Source | Decision | State at `e4516b2a` | Section |
| --- | --- | --- | --- |
| Owner 1 (2026-12-18): "Garder la règle stricte" | Never an e-mail link when a digit follows the `@`, real addresses (`ana@163.com`, `x@1password.com`) included. A difference from GitHub, declared with an example on the CFM page | Code, tests, GFM-013, changelog and skill met; the CFM page has no real-address example | 1 |
| Owner 2 (2026-12-18): "Paires : 5~~10~~20" | Strikethrough on text between two glued single tildes turns both tildes into pairs and strikes the text; a press always strikes. A row in EDIT-129 (S4) | Open: the button inserts an empty pair inside `10` | 2 |
| Owner (2026-12-21): "a press always strikes" | Text between two single tildes of which only one is glued (`~x\|~y`, `a~[x]~ b`) is struck too: each single tilde becomes a pair | Open | 2 |
| Owner 3 (2026-12-18): "Garder, déclarer" | One of the nine disallowed tags inside a removed container written in a paragraph, or with a blank line inside the container: the container's tags go, the nine tags show as text and never run. The requirement states the limit and a test pins it | Behaviour as wanted by code reading; not stated as a scenario, not tested | 3 |
| Critic a | Quote `BLOCKED_HTML_TABLE_TAGS` whole; the evidence of the removed container in a table names svg, form, embed and object | Met in tests and GFM-017 | 5 |
| Critic b | Ctrl+E in a table cell proven in a real-window cell scenario | Open: only the simulated runtime test proves it | 4 |
| Critic c | A tilde glued on one side of a pair (`~x~y`, `a~x~ b`) stays as written when rendered; rows in GFM-014 S3 and a test | Behaviour met by code reading; no row, no test | 2 |
| Critic d | TABLE-012 S3 title "Cmd or Ctrl with B, I, K or E", and the notes quoting it | Met | 5 |
| Chief of Staff | The real-address example extends the existing address row of the CFM difference table; CFM stays 0.1, `0.1.json` unchanged | Open | 1 |
| Chief of Staff | The limit of owner answer 3 is stated in the requirement (PREVIEW-012), not on the CFM page | Open | 3 |

## 1. Digit after the `@`: the CFM page example

### Met on main

- `src/core/render/bareAddresses.ts`, `domainEnd` (comment lines 8 and 9, 66 to 69): no link when the
  first character after the `@` is an ASCII digit; the comment names `ana@163.com` (commit `fed8c274`).
- Tests: `test/core/render/bareAddresses.test.ts` (rows `ana@163.com` and `x@1password.com`, lines 67, 68
  and 85) and `test/core/render/bareUrlAutolink.test.ts` (line 86).
- SwRS-MDOKFSTUDIO-GFM-013 S4 has the row `react@19.0.0-rc`, `pkg@1.x`, `ana@163.com` and
  `x@1password.com`: no link.
- `CHANGELOG.md` (1.18.0) and `skills/writing-for-markdown-okf-schema-studio/SKILL.md` (line 37) state
  the rule. `requirements/tiers/log.md` (line 76) names `ana@163.com` as a known limit.

Nothing changes in code, tests, these requirements, the changelog's 1.18.0 section or the skill.

### Open: the CFM page

`docs/cfm/0.1/index.md`, "Where CFM 0.1 differs from GFM" (line 124), states the rule but its address
row (line 128) gives only version numbers as examples. The owner asks for the deviation to be declared
with an example, real addresses included. The existing address row is extended; no row is added:

| Written | GFM | CFM 0.1 |
| --- | --- | --- |
| `react@19.0.0-rc`, `pkg@1.x`, `lodash@4.17.21`, `ana@163.com` or `x@1password.com` | GitHub links all but `lodash@4.17.21`, and the wording of the GFM specification links all five | Text: an address is a link only if its last character is a letter and the part after the `@` does not start with a digit, even for a real address |

**Version.** CFM 0.1 is published since `v1.18.0` (2026-12-18). By the version rule of "The CFM
specification" in `CONTRIBUTING.md`, a clearer sentence keeps the version, and a changed rule or a
changed example result makes a new one. This row change states no new rule (line 128 already says "the
part after the `@` does not start with a digit") and touches no numbered example, so the page stays 0.1
and `test/core/render/cfm-spec-examples/0.1.json` does not change (Chief of Staff).

## 2. Strikethrough and glued single tildes

### The button (owner answers of 2026-12-18 and 2026-12-21)

`src/page/modules/inlineEditActions.ts`, `toggleStrikethrough`. Today, with the caret in `10` of
`5~10~20`, the word at the caret is `10`, the tildes around it are glued (`isGluedSingleTilde` of
`src/core/syntax/gluedTilde.ts`), so neither removal branch applies and the collapsed branch inserts an
empty pair at the caret: `5~1~~|~~0~20`. With `10` selected, it wraps: `5~~~10~~~20`, three tildes,
which never strike. Neither result strikes `10`. The same holds when only one of the two tildes is
glued (`~x~y`, `a~x~ b`): the removal branch refuses because one tilde does not strike, and the text is
not struck.

The rule: when the word at the caret, or the selection, sits between two single tildes (each a run of
one tilde) and at least one of them is glued (`isGluedSingleTilde` true), Strikethrough adds one tilde to
each, so both become pairs and the text between them is struck. A press always strikes. When neither
tilde is glued, the single pair already strikes and the press removes it, as today. Notation of
`test/page/modules/toggleStrikethrough.test.ts`: `|` is the caret, `[` `]` a selection.

| Input | Outcome |
| --- | --- |
| `5~1\|0~20` (caret in `10`, both tildes glued) | `5~~1\|0~~20`: `10` struck, the caret stays at the same place in the word |
| `5~[10]~20` | `5~~[10]~~20`, `10` still selected |
| `5[~10~]20` (the glued tildes selected with the text) | `5~~[10]~~20`, `10` selected |
| `a~\|b~c`, `1~2~3\|~4` (letters, or a longer chain) | `a~~\|b~~c`, `1~2~~3\|~~4`: only the two tildes around the word become pairs |
| `~x\|~y` (only the closing tilde glued) | `~~x\|~~y`: `x` struck |
| `a~[x]~ b` (only the opening tilde glued) | `a~~[x]~~ b`: `x` struck, still selected |
| `say ~fo\|o~ now` (a single pair that strikes, no tilde glued) | `say fo\|o now`, unchanged: the press removes the pair |

The cell editor's Strikethrough button calls the same function, so the rule holds in a table cell.
The comment above `toggleStrikethrough` (lines 346 to 351) is rewritten to state the rule.

A second press on `5~~1|0~~20` meets an ordinary `~~` pair: main's removal branch removes it and gives
`51|020`. That path does not change (answer recorded by the Chief of Staff as the owner's), and a test row
pins it.

### Rendering: a tilde glued on one side of a pair (critic c)

`~x~y`: the closing tilde has `x` before it and `y` after it, so it is glued and closes nothing.
`a~x~ b`: the opening tilde is glued between `a` and `x` and opens nothing. Both stay as written on both
parser paths (`scripts/myst-patches.mjs`, `STRIKE_PATCHED`, and `isGluedSingleTilde` for the page
readers). No code change is expected; if a test shows a strike, the coder makes the reader agree with
`isGluedSingleTilde` and says so in the PR. This is why the button turns such tildes into pairs: as
written, they do not strike.

## 3. The nine tags inside a removed container, in a paragraph or across a blank line (owner answer 3)

`src/core/render/mystRawHtml.ts`, `expandRawHtmlElements` (line 335) tokenizes each `html` node apart
(the loop at line 361). In `tokenize`, an opening tag of `DROPPED_WITH_CONTENT` (`object`, `embed`,
`noscript`, `template`, `svg`, `math`, `frameset`, `applet`) skips to its closing tag inside the same node
only. So:

- **In a paragraph**, `a <object><script>T</script></object> b`: each tag is its own inline `html` node.
  `<object>` finds no closing tag in its node and goes; `<script>` and `</script>` are disallowed and
  become literal text; `T` stays; `</object>` is not an allowed tag and goes. The reader sees
  `a <script>T</script> b` as text.
- **With a blank line inside the container**, `<object>\n\n<script>T</script>\n\n</object>`: three HTML
  blocks. The first and the last go; the middle one shows `<script>T</script>` as text.

The owner keeps this behaviour and declares it: the container's tags go, the nine tags and the text
between them show as text, no such element is in the page and nothing runs. No code change. The limit
is stated in the requirement, not on the CFM page, whose "Raw HTML" section does not describe
containers (Chief of Staff).

SwRS-MDOKFSTUDIO-PREVIEW-012 S7 gets a row:

| Input | Outcome |
| --- | --- |
| one of the nine tags inside an element of `object`, `embed`, `noscript`, `template`, `math`, `frameset` or `applet` written in a sentence or as a raw block cut by a blank line, or inside an `svg` element written in a sentence | the container's tags go; the nine tags and the text between them are shown as text, and the page holds no such element (a limit: the container's content is not removed in these forms) |

A raw block that starts with `<svg>` is the SVG picture feature (`svgPictures.ts`). Its blank-line form,
`<svg>\n\n<script>T</script>\n\n</svg>`, joins the existing row "one of the nine tags inside an `svg`
block, which is an SVG picture", with its own outcome: an `svg` element is in the page, the nine tags are
removed and not shown as text, and `T` stays only for `title`.

Its verification note "Limit: one of the nine tags inside an inline removed element of a sentence is not
tested, and the content of such an element stays." is replaced by the test that now pins it.

## 4. Ctrl+E in a table cell, in a real window (critic b)

Met in the code and in simulation: `src/page/features/tableCellEditor.ts` calls `paletteShortcut`
(`src/page/features/textControls.ts`), `inlineCode` has `scopes: ["block", "cell"]`
(`src/core/palette/paletteActions.ts`), and `test/page/runtimePaletteActions.test.ts` ("T35: the inline
code shortcut (Ctrl+E / Cmd+E) works in an open cell editor and stays out of the browser") proves it.
TABLE-012 S3 has the row "Text selected in a cell and Cmd+E (Ctrl+E on other platforms)".

Of the critic's two ways (a real-window scenario, or a note that only the simulation proves the row),
this change takes the real-window scenario (Chief of Staff): Ctrl+E is a VS Code key binding (Quick Open
on Windows and Linux), so whether the webview keeps it is exactly what a simulation cannot show.

- `test/integration/realInput/blockKeys.ts`: a scenario built like `scenarioTableCellBold` (a new one,
  for example `scenarioTableCellInlineCode`, or a step added to it): open the cell `one`, select its
  text, press `${MOD}+e`; the cell text box reads `` `one` ``, the cell editor is still open and focused,
  and no Quick Open widget is shown; Enter saves `` | alpha | `one` | `` to the buffer. It carries
  `@tests_req SwRS-MDOKFSTUDIO-TABLE-012#S3`.
- A new scenario is registered in `test/integration/realInput/run.ts`, `test/shared/realInputNames.ts`
  and, with its capture, `test/shared/captureRegistry.ts` (group `table-editing`).
- TABLE-012's verification note on `scenarioTableCellBold` (line 102) names the Inline code row and the
  scenario that proves it.

Host matrix of this proof:

| Host | Key | Proven by |
| --- | --- | --- |
| Windows | Ctrl+E | the real-window scenario, run locally |
| Linux | Ctrl+E | the real-window scenario, in the `integration` CI jobs (the batch's heavy CI on the stack) |
| macOS | Cmd+E | the simulated runtime test only; the TABLE-012 note says so |

## 5. Critic points met

- **a. `BLOCKED_HTML_TABLE_TAGS`** (`src/core/render/mystTables.ts`, line 28) is, as it is: `embed`,
  `form`, `iframe`, `object`, `script`, `style`, `svg`. `iframe`, `script` and `style` are among the nine
  and are turned into text before parse5 reads the table, so the removed containers of a table are svg,
  form, embed and object. `test/core/render/disallowedHtml.test.ts` covers the four: "one of the nine tags
  inside a raw table element that is removed with its content goes with it" (`object`, `form`, `svg`) and
  "a raw embed element in a table cell is removed, and as a void element it holds nothing" (`embed`).
  GFM-017 S5 has the row "svg, form, embed or object elements in a cell". Nothing changes.
- **d. TABLE-012 S3 title**: the frontmatter (line 24) and the heading (line 67) read "Cmd or Ctrl with B,
  I, K or E", and the verification notes (lines 100 and 102) quote it. Nothing changes.

## 6. Requirements, changelog, docs

| Requirement | Lifecycle | Change |
| --- | --- | --- |
| SwRS-MDOKFSTUDIO-EDIT-129 | proposed | S4: the rows of the table in section 2 (button) and the second-press row. The owner allowed GFM-014 or EDIT-129; EDIT-129 S4 is the button's own input and outcome table |
| SwRS-MDOKFSTUDIO-GFM-014 | proposed | S3: a row "`~x~y` and `a~x~ b` (a tilde of the pair glued between two letters or digits): not a pair, the text stays literal". Criteria: the clause "and for the button" is rewritten: a glued single tilde opens and closes nothing on the page, in a cell being edited and in the copy, and the button turns two single tildes around the text, at least one of them glued, into pairs, so the text is struck. Its verification note on `toggleStrikethrough.test.ts` follows the new button rows |
| SwRS-MDOKFSTUDIO-PREVIEW-012 | proposed | S7: the new row of section 3, the `svg` blank-line outcome added to the SVG picture row, and the limit note replaced |
| SwRS-MDOKFSTUDIO-TABLE-012 | proposed | Verification note: the real-window scenario for the Inline code row, and macOS proven by simulation only |

No approved StRS changes. `just requirements-update` runs after the change, and
`requirements/tiers/log.md` gets a dated entry naming the owner's answers (2026-12-18 and 2026-12-21)
and the critic points closed or met.

- `CHANGELOG.md`, "Unreleased": a `fix:` line for the button ("Strikethrough on a word between two single
  tildes glued to the text, as in `5~10~20`, now strikes it: `5~~10~~20`"), in the form of the other
  lines. The CFM row and the tests need no line.
- `skills/writing-for-markdown-okf-schema-studio/SKILL.md`: no change; no rendered syntax changes, and
  line 37 already states both rules.
- `docs/cfm/0.1/index.md`: the address row of section 1, extended in place.

## Out of scope

- Any change to the address rule or to the renderer's tilde rule.
- The second press on a pair the button made: main's removal stays (section 2).
- The button on a word with a single tilde on one side only and none on the other (`5~1|0 and`).
- Removing the content of a container in the forms of section 3 (the owner keeps them).
- A new row in the CFM difference table, a numbered CFM example, a change to `0.1.json` and CFM 0.2.
- Stating the container limit on the CFM page.
- A real-window proof of Cmd+E on macOS.

## Evidence

Each behaviour change has a test that fails on `e4516b2a`; each changed assertion is explained in the
PR. A test that guards a shipped file reads that file at the head under test, not a copy.

1. **Button:** `test/page/modules/toggleStrikethrough.test.ts` covers every row of section 2, including
   `~x|~y` and `a~[x]~ b`, and the second press on `5~~1|0~~20` (`51|020`), in block scope and in
   `scope: "cell"`. The rows `5~1|0~20` and `5~[10]~20` of the existing test "the strikethrough button
   does not remove single tildes glued between two letters or digits" change to the new outcome, and the
   test name follows. Tags: `SwRS-MDOKFSTUDIO-EDIT-129#S4` and `SwRS-MDOKFSTUDIO-GFM-014#S3`. Each striking
   result is rendered with `renderMyst` and holds one `del` with the word; the unstrike rows
   (`say ~fo|o~ now` and the second press) are exempt from that check.
2. **One-side glued tildes, rendered:** `test/core/render/strikethrough.test.ts`, on both parser paths
   (`bothPaths`): `~x~y`, `a~x~ b`, `x~y~` stay as written and `~x~ b` is still struck (no glued tilde).
   The same rows in `test/page/cellInlineMarkdown.test.ts` and `test/core/mapping/rawCopyTildes.test.ts`,
   which agree with the renderer.
3. **Removed containers:** `test/core/render/disallowedHtml.test.ts`, through `shown` (rendered HTML and
   final page are safe), for each of the nine tags:
   - each of the seven containers `object`, `embed`, `noscript`, `template`, `math`, `frameset` and
     `applet`, in the sentence form and the blank-line form of section 3, plus `svg` in the sentence
     form: the text shows the nine tags and `T`, the page holds no such element and no container element,
     and the text around stays. Tag: `SwRS-MDOKFSTUDIO-PREVIEW-012#S7`. If main does not give this
     result, the coder stops and reports it: the owner kept today's behaviour;
   - `svg` in the blank-line form, in the SVG picture test: an `svg` element is in the page, the nine
     tags are removed and not shown as text, and `T` stays only for `title`. The coder pins what main
     gives here and does not stop on it.
4. **Ctrl+E:** the real-window scenario of section 4 passes on Windows, run alone with
   `STUDIO_REAL_INPUT_SCENARIO=<its name> npm run test:integration -- --trusted-only` (CONTRIBUTING.md),
   and in the `integration` jobs of the batch's heavy CI on the stack, with its capture in the report.
5. **CFM page:** `test/core/render/cfmSpecExamples.test.ts` passes with `0.1.json` unchanged; the address
   row of the difference table of `docs/cfm/0.1/index.md`, at the head under test, holds `ana@163.com` and
   `x@1password.com`, and the table has the same three rows as before.
6. **Requirements:** `just requirements-lint` and `just requirements-update` pass; the log entry is there.
7. `just preflight` passes, and CI is green on a head that contains `origin/main`.

## Questions for the Chief of Staff

None open.

1. Second press on `5~~1|0~~20`: decided, recorded as the owner's answer: main's removal stays
   (`51|020`), pinned by a test row.
2. Where the real-address example goes on the CFM page: decided by the Chief of Staff: the existing
   address row is extended; CFM stays 0.1 and `0.1.json` is unchanged.
3. Where the container limit is stated: decided by the Chief of Staff: in SwRS-MDOKFSTUDIO-PREVIEW-012,
   not on the CFM page.
