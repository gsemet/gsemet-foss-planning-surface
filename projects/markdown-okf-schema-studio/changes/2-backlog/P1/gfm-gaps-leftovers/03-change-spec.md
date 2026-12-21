# GFM gaps leftovers: digit after @, Strikethrough on glued tildes

## Goal

CR-639 (gfm-gaps-follow-up) merged and shipped in 1.18.0 before three owner answers (2026-12-18) and
four spec-critic points reached its specification. This change closes them. A writer sees:

- on the CFM page, that a real address such as `ana@163.com` is not a link either, as a declared
  difference from GitHub;
- the Strikethrough button on `5~10~20`, caret in `10`, giving `5~~10~~20`: `10` is struck;
- a single tilde glued on one side of a pair (`~x~y`, `a~x~ b`) shown as written, proven by a test;
- the Ctrl+E inline code shortcut proven in a real VS Code window inside a table cell;
- the limit of the nine disallowed tags inside a removed container, written in a paragraph or with a
  blank line, stated in the requirement and pinned by a test.

There is no `01-intent.md` or `02-answers.md` in this CR's folder: the owner's answers and the critic
points are in `intake/request.md`, which this specification follows. Each point was checked against
`origin/main` at `e4516b2a` (2026-12-21). A point main already meets is recorded as met, with its
proof, and nothing changes for it.

## Decisions

| Source (`intake/request.md`) | Decision | State at `e4516b2a` | Section |
| --- | --- | --- | --- |
| Owner 1: "Garder la règle stricte" | Never an e-mail link when a digit follows the `@`, real addresses (`ana@163.com`, `x@1password.com`) included. A difference from GitHub, declared with an example on the CFM page | Code, tests, GFM-013, changelog and skill met; the CFM page has no real-address example | 1 |
| Owner 2: "Paires : 5~~10~~20" | Strikethrough on text between two glued single tildes turns both tildes into pairs and strikes the text; a press always strikes. A row in EDIT-129 (S4) | Open: the button inserts an empty pair inside `10` | 2 |
| Owner 3: "Garder, déclarer" | One of the nine disallowed tags inside a removed container written in a paragraph, or with a blank line inside the container: the container's tags go, the nine tags show as text and never run. The requirement states the limit and a test pins it | Behaviour as wanted by code reading; not stated as a scenario, not tested | 3 |
| Critic a | Quote `BLOCKED_HTML_TABLE_TAGS` whole; the evidence of the removed container in a table names svg, form, embed and object | Met in tests and GFM-017 | 5 |
| Critic b | Ctrl+E in a table cell proven in a real-window cell scenario | Open: only the simulated runtime test proves it | 4 |
| Critic c | A tilde glued on one side of a pair (`~x~y`, `a~x~ b`) stays as written; rows in GFM-014 S3 and a test | Behaviour met by code reading; no row, no test | 2 |
| Critic d | TABLE-012 S3 title "Cmd or Ctrl with B, I, K or E", and the notes quoting it | Met | 5 |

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

`docs/cfm/0.1/index.md`, "Where CFM 0.1 differs from GFM" (line 124), states the rule but its only
examples are version numbers. The owner asks for the deviation to be declared with an example, real
addresses included. A new row goes under the address row:

| Written | GFM | CFM 0.1 |
| --- | --- | --- |
| `ana@163.com` or `x@1password.com` | GitHub links both | Text, by the same rule: the part after the `@` starts with a digit, even for a real address |

**Version.** CFM 0.1 is published since `v1.18.0` (2026-12-18). By the version rule of "The CFM
specification" in `CONTRIBUTING.md`, a clearer sentence keeps the version and a changed rule or a changed
example result makes a new one. This row changes no rule (line 128 already says "the part after the `@`
does not start with a digit") and no numbered example, so the page stays 0.1 and
`test/core/render/cfm-spec-examples/0.1.json` does not change. Question 2 asks whether the owner wanted a
numbered example instead, which would make CFM 0.2.

## 2. Strikethrough and glued single tildes

### The button (owner answer 2)

`src/page/modules/inlineEditActions.ts`, `toggleStrikethrough`. Today, with the caret in `10` of
`5~10~20`, the word at the caret is `10`, the tildes around it are glued (`isGluedSingleTilde` of
`src/core/syntax/gluedTilde.ts`), so neither removal branch applies and the collapsed branch inserts an
empty pair at the caret: `5~1~~|~~0~20`. With `10` selected, it wraps: `5~~~10~~~20`, three tildes,
which never strike. Neither result strikes `10`.

The rule: when the word at the caret, or the selection, sits between two single tildes that are glued
(each a run of one tilde, `isGluedSingleTilde` true), Strikethrough adds one tilde to each, so both
become pairs and the text between them is struck. A press always strikes. Notation of
`test/page/modules/toggleStrikethrough.test.ts`: `|` is the caret, `[` `]` a selection.

| Input | Outcome |
| --- | --- |
| `5~1\|0~20` (caret in `10`) | `5~~1\|0~~20`: `10` struck, the caret stays at the same place in the word |
| `5~[10]~20` | `5~~[10]~~20`, `10` still selected |
| `5[~10~]20` (the glued tildes selected with the text) | `5~~[10]~~20`, `10` selected |
| `a~\|b~c`, `1~2~3\|~4` (letters, or a longer chain) | `a~~\|b~~c`, `1~2~~3\|~~4`: only the two tildes around the word become pairs |
| `say ~fo\|o~ now` (a single pair that strikes) | `say fo\|o now`, unchanged |

The cell editor's Strikethrough button calls the same function, so the rule holds in a table cell.
The comment above `toggleStrikethrough` (lines 346 to 351) is rewritten to state the rule.

A second press on `5~~1|0~~20` meets an ordinary `~~` pair: main's removal branch removes it and gives
`51|020`. This specification does not change that path; question 1 asks the owner.

### A tilde glued on one side of a pair (critic c)

`~x~y`: the closing tilde has `x` before it and `y` after it, so it is glued and closes nothing.
`a~x~ b`: the opening tilde is glued between `a` and `x` and opens nothing. Both stay as written on both
parser paths (`scripts/myst-patches.mjs`, `STRIKE_PATCHED`, and `isGluedSingleTilde` for the page
readers). No code change is expected; if a test shows a strike, the coder makes the reader agree with
`isGluedSingleTilde` and says so in the PR.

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
between them show as text, no such element is in the page and nothing runs. No code change.

SwRS-MDOKFSTUDIO-PREVIEW-012 S7 gets a row:

| Input | Outcome |
| --- | --- |
| one of the nine tags inside an element of `object`, `embed`, `noscript`, `template`, `math`, `frameset` or `applet` written in a sentence, or inside such a raw block cut by a blank line | the container's tags go; the nine tags and the text between them are shown as text, and the page holds no such element (a limit: the container's content is not removed in these two forms) |

Its verification note "Limit: one of the nine tags inside an inline removed element of a sentence is not
tested, and the content of such an element stays." is replaced by the test that now pins it. A block
that starts with `<svg>` is the SVG picture feature (`svgPictures.ts`) and has its own row; the test
records what main does for `svg` in both forms, and the coder adds `svg` to the row only if it matches.

## 4. Ctrl+E in a table cell, in a real window (critic b)

Met in the code and in simulation: `src/page/features/tableCellEditor.ts` calls `paletteShortcut`
(`src/page/features/textControls.ts`), `inlineCode` has `scopes: ["block", "cell"]`
(`src/core/palette/paletteActions.ts`), and `test/page/runtimePaletteActions.test.ts` ("T35: the inline
code shortcut (Ctrl+E / Cmd+E) works in an open cell editor and stays out of the browser") proves it.
TABLE-012 S3 has the row "Text selected in a cell and Cmd+E (Ctrl+E on other platforms)".

Of the critic's two ways (a real-window scenario, or a note that only the simulation proves the row),
this specification takes the real-window scenario: Ctrl+E is a VS Code key binding (Quick Open on
Windows and Linux), so whether the webview keeps it is exactly what a simulation cannot show.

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
| Linux | Ctrl+E | the real-window scenario, in the `integration` CI jobs |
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
| SwRS-MDOKFSTUDIO-EDIT-129 | proposed | S4: the rows of the table in section 2 (button). The owner allowed GFM-014 or EDIT-129; EDIT-129 S4 is the button's own input and outcome table |
| SwRS-MDOKFSTUDIO-GFM-014 | proposed | S3: a row "`~x~y` and `a~x~ b` (a tilde of the pair glued between two letters or digits): not a pair, the text stays literal". Its verification note on `toggleStrikethrough.test.ts` follows the new button rows |
| SwRS-MDOKFSTUDIO-PREVIEW-012 | proposed | S7: the row of section 3; the limit note replaced |
| SwRS-MDOKFSTUDIO-TABLE-012 | proposed | Verification note: the real-window scenario for the Inline code row, and macOS proven by simulation only |

No approved StRS changes. `just requirements-update` runs after the change, and
`requirements/tiers/log.md` gets a dated entry naming the owner's three answers and the critic points
closed or met.

- `CHANGELOG.md`, "Unreleased": a `fix:` line for the button ("Strikethrough on a word between two glued
  tildes, as in `5~10~20`, now strikes it: `5~~10~~20`"), in the form of the other lines. The CFM row and
  the tests need no line.
- `skills/writing-for-markdown-okf-schema-studio/SKILL.md`: no change; no rendered syntax changes, and
  line 37 already states both rules.
- `docs/cfm/0.1/index.md`: the row of section 1.

## Out of scope

- Any change to the address rule or to the renderer's tilde rule.
- The second press on a pair the button made (question 1), and the button on a word with a glued tilde
  on one side only (`5~1|0 and`).
- Removing the content of a container in the two forms of section 3 (the owner keeps them).
- A numbered CFM example and CFM 0.2 (unless question 2 says otherwise).
- A real-window proof of Cmd+E on macOS.

## Evidence

Each behaviour change has a test that fails on `e4516b2a`; each changed assertion is explained in the
PR. A test that guards a shipped file reads that file at the head under test, not a copy.

1. **Button:** `test/page/modules/toggleStrikethrough.test.ts` covers every row of section 2, block scope
   and `scope: "cell"`. The rows `5~1|0~20` and `5~[10]~20` of the existing test "the strikethrough
   button does not remove single tildes glued between two letters or digits" change to the new outcome,
   and the test name follows. Tags: `SwRS-MDOKFSTUDIO-EDIT-129#S4` and `SwRS-MDOKFSTUDIO-GFM-014#S3`. Each
   result is rendered with `renderMyst` and holds one `del` with the word.
2. **One-side glued tildes:** `test/core/render/strikethrough.test.ts`, on both parser paths
   (`bothPaths`): `~x~y`, `a~x~ b`, `x~y~` and `~x~ b` (the last still struck: no glued tilde). The same
   rows in `test/page/cellInlineMarkdown.test.ts` and `test/core/mapping/rawCopyTildes.test.ts`, which
   agree with the renderer.
3. **Removed containers:** `test/core/render/disallowedHtml.test.ts`, through `shown` (rendered HTML and
   final page are safe): for each of the nine tags and each element of `DROPPED_WITH_CONTENT`, the
   sentence form and the blank-line form of section 3. The text shows the nine tags and `T`, the page
   holds no such element and no container element, and the text around stays. Tag:
   `SwRS-MDOKFSTUDIO-PREVIEW-012#S7`. If main does not give this result, the coder stops and reports it:
   the owner kept today's behaviour.
4. **Ctrl+E:** the real-window scenario of section 4 passes on Windows, run alone with
   `STUDIO_REAL_INPUT_SCENARIO=<its name> npm run test:integration -- --trusted-only` (CONTRIBUTING.md),
   and in the `integration` jobs of a heavy run on the branch
   (`gh workflow run ci.yml --ref <branch> -f heavy=true`), with its capture in the report.
5. **CFM page:** `test/core/render/cfmSpecExamples.test.ts` passes with `0.1.json` unchanged; the
   difference table of `docs/cfm/0.1/index.md` at the head under test holds `ana@163.com`.
6. **Requirements:** `just requirements-lint` and `just requirements-update` pass; the log entry is there.
7. `just preflight` passes, and CI is green on a head that contains `origin/main`.

## Questions for the Chief of Staff

1. **Answered by the owner (2026-12-21): A, keep main's removal (`51|020`), pinned by a test row.** Second press on `5~~1|0~~20`. The owner's answer covers the first press. A second press meets an
   ordinary `~~` pair, and main removes it: `51|020`, the numbers' separators are gone. The button cannot
   tell a pair it made from one the writer typed. *Recommended:* keep main's removal (the button does not
   remember), pinned by a test row; the alternative is that a second press gives back `5~1|0~20`.
2. **Where the real-address example goes on the CFM page.** Decided by the Chief of Staff (2026-12-21):
   the row in the difference table; CFM stays 0.1.
3. **"The specification states this limit" (owner answer 3).** Decided by the Chief of Staff
   (2026-12-21): the requirement (SwRS-MDOKFSTUDIO-PREVIEW-012) only.
