# CR-521 verification

Head: 31251f74b6bdd5b491d7ed8a4f277ce123e5148c

Base for comparisons: `d3fb82d9bc5336911bb4c6993b328188be59ba89` (origin/main). Date: 2026-12-01. Every claim below was
judged at the head (`31251f7`); none is carried from an earlier judgment. `<worktree>`: the CR worktree. `<base>`: a
detached worktree of `d3fb82d`, removed after the run. `<CR>`: this change's folder. Logs are in
`<CR>/work/scratch/v3/` unless said. Probes are in `<CR>/work/verifier/`, run from their worktree as
`fnm exec -- node --import ./scripts/register-myst-patches.mjs <CR>/work/verifier/<script> ...`
(`realflow.cjs <worktree> <out> <mode>`; `matrix.cjs <worktree> <out> <cases file> <set>`;
`kinds.cjs <worktree> <out> <set>`). They build the real preview page and bundles in headless Chromium, run the real
built-in engine and the real include host, export through the real `HtmlExportController`, and open that file with
JavaScript off.

Verdict in one line: the product does what the specification says, but the posted description and SwRS DIAG-032 say a
failing diagram hides its source in cases where the product shows it (claims 10 and 11).

## 0. Head under test: PASS

- `git log -1 --format=%H`: `31251f74b6bdd5b491d7ed8a4f277ce123e5148c`; `git status --short`: empty.
- `git ls-remote origin`: the CR branch is `31251f74...`, `refs/heads/main` is `d3fb82d9...`.
- `gh pr view 553`: `headRefOid` `31251f74...`, `isDraft` true, `state` OPEN (updated 2026-12-01T11:47:23Z).
- Commits since the base: `d74b8375`, `d657e8eb`, `b95208f9`, `cbb89f82`, `23f6b31d`, `31251f74`. Since the previous
  judgment (`0afb09d`) the only changed file under `src/` is `page/modules/plantumlDiagram.ts`.

## 1. A drawn figure shows no source panel; a failed one shows it closed and it opens on click: PASS

`realflow.cjs ... assert`, `v-assert-head.log` (state, `display`, summary height), engine built-in:

```text
preview
wmermaiddrawn rendered none 0     wmermaidfail  error       block 20 closed
wplantdrawn   rendered none 0     wplantrefused unavailable block 20 closed
wlitedrawn    rendered none 0     wplantmissing error       block 20 closed
wvegadrawn    rendered none 0     wlitefail     error       block 20 closed
wnoteddrawn   rendered none 0     wvegafail     error       block 20 closed
                                  wnotedfail    error       block 20 closed
clicks, six failed figures: openAfterClick true, codeVisible true, openAfterSecondClick false
export {"ok":true,"userGesture":true,"scripts":0}: the eleven rows and the six clicks equal the preview
jar engine, JAR absent: the three PlantUML figures unavailable, block 20, closed, preview and export
pending (no runtime): all eleven display none
pageErrors: none
```

Base (`v-assert-base.log`): Mermaid and PlantUML panels shown when drawn, failed and pending; chart panels hidden in the
preview, the failed ones too, and shown in the export. This matches the description's "Before" column.

## 2. Find bar: a hidden source is not matched, a shown one is: PASS

Same run, section `find`:

```text
head: wmermaiddrawn wplantdrawn wlitedrawn wvegadrawn wnoteddrawn : "No results"
      wplantrefused wplantmissing : "1 of 1" in myst-plantuml-source
      wlitefail wvegafail         : "1 of 1" in myst-vega-source
      wmermaidfail wnotedfail     : "1 of 2" in myst-mermaid-diagram and myst-mermaid-source
      openPanels 0 in every row
base: wmermaiddrawn, wplantdrawn, wnoteddrawn matched in their source; wlitefail and wvegafail "No results"
```

## 3. Built-in PlantUML engine failures end failed with the source shown; drawn diagrams stay drawn: PASS

Every row below: light and dark unless marked, preview and export, state and panel equal in both.

```text
mx-errors.log        errors 83/83, mismatches 0: syntax-error banner, unsupported kinds, JSON and YAML data that do not
                     parse (title, theme, background), @startjson5, @startjsonc, @startyaml_x, bad EBNF
                     (@startebnf, @startebnf2, @startebnfx, @startEBNF123), {uml}, indented in a list
mx-hunt.log          hunt 30/30 consistent: 24 error with the source shown, 1 refused include unavailable, 5 rendered
                     (a source drawn in part, Known gap 10, or a picture with no engine error)
mx-unsupported.log   9/9, mismatches 0: math, latex, ditaa, dot end error; u1, u2 (title or legend writes the
                     message) end rendered, as Known gap 5 says
mx-unsupported-base  (light) math, latex, dot ended rendered at base (source shown there), ditaa error
mx-drawn.log         drawn 25/25 rendered, panel hidden, mismatches 0
mx-drawninc.log      3/3 drawn through includes: rendered, panel hidden
k-drawn.log          43 per theme: 35 rendered; 8 error, all kinds the engine does not support
k-salt.log           28 per theme: 20 rendered (salt, mind map, title, note texts that write the messages), 8 error,
                     all unsupported kinds
k-errors*.log        per theme, 88 of 102 error with the panel shown; the 14 rendered pictures carry no engine error message
plant-base, plant-head (realflow.cjs ... plant): @startjson5 bad data is rendered at base, error at head
```

The `Syntax error!` EBNF pictures that failed the judgment at `0afb09d` now end `error` with the source shown.
The specification defines "fails to render" as the state `error` or `unavailable`; the rule holds in each case run.
Failures the page still does not recognise, where the source is hidden, were reproduced for Known gaps 4, 5 and 6
(`mx-gaps.log` g4 to g6, `mx-unsupported.log` u1, u2) and the partial draw of gap 10 (`mx-hunt.log`); the description
states them for the owner to judge.

## 4. Edit mode: the click on "Diagram source" of a failed figure opens the editor: PASS

Claim 1 run, section `editMode`:

```text
wmermaidfail   visible true  previewEditOpen [[13,17]]  disclosureOpen false  editor first line ```mermaid
wplantrefused  visible true  previewEditOpen [[30,36]]  disclosureOpen false  editor first line ```plantuml
wnotedfail     visible true  previewEditOpen [[85,91]]  disclosureOpen false  editor first line ```{mermaid}
```

## 5. The new and changed tests pass at the head; eight of them fail on the previous code: PASS

`fnm exec -- node scripts/node-test.mjs verif out/test/page/blockReq.requirements.test.js
out/test/page/chartCsp.test.js out/test/page/modules/chartError.test.js out/test/page/modules/findIndex.test.js
out/test/page/modules/plantumlDiagram.test.js out/test/page/plantumlErrorPicture.test.js`

```text
head (tests-head.log): exit 0, tests 84, pass 84, fail 0, skipped 0
base src with head test/ (tests-base-headtests.log): exit 1, tests 84, pass 76, fail 8, skipped 0
  only the broken chart shows its Chart source section, closed, in reading and edit mode, under its message
  the HTML export shows only the Chart source section of the broken chart, closed, and keeps the charts as inline SVG
  the preview sheet hides the three source panels and shows them for a failed figure; the export sheet adds no rule
  the source panel of a drawn or drawing figure is hidden and not searched
  the source panel of a failed figure is searched, and only that one
  an error picture keeps the error state from memory too, until a changed include draws the diagram
  an engine error picture is a failed render, whatever it draws around its message; ...
  the built-in engine's error picture is a failed render that keeps its source, in the preview and the export
```

The changed test "a click on Diagram source in edit mode opens the editor of the figure and not the disclosure" passes
on the base too (that behaviour is unchanged). The Test plan box that says the tests fail on the previous code is
unticked.

Visual: `renderFixtures`, then `uv run --no-sync --group docs python test/visual/capture.py` for
`diagrams/v04` to `v18` and `toolbar-navigation/v42`, `v43` (`capture-head.log`): v06 to v14, v17, v18, v42, v43
passed. v04 and v05 need a PlantUML JAR that is not here (`drawn_jar_check.py`, `drawn-jar-head.log`: v04 and v05
`PlantUML failures: []`). v15 and v16 fail; the base with base tests fails them the same way (`capture-base.log`).
Not the CR's.

## 6. Approved StRS DIAG-001 and DIAG-006 hold exactly the listed changes; requirements lint: PASS

`git diff --word-diff d3fb82d..HEAD -- requirements/tiers/strs`:

- DIAG-001: description and normative text ("available when the diagram fails to render"), `user_need` (", with the
  source one click away" removed), use case reply "picture", the "Reading" bullet, the Path S1 line, `approved_at`
  2026-11-25T15:37:43+01:00 to 2026-11-27T11:54:00+01:00, `verified.at`.
- DIAG-006: the "Reading" bullet, `approved_at`, `verified.at`.
- Both stay `approved`; the `approved_by` lines are unchanged. DIAG-009 and DIAG-015 are `proposed`, wording only.
- `just requirements-lint` (`reqlint.log`): exit 0; 1231 requirements, 0 errors, 26 broken-link warnings in files this
  change does not touch; 0 indexes, projections or files would change; 96 StRS checked, 625 SwRS citations valid; 94
  use case diagrams parse.

## 7. Local preflight gate: PASS

`<CR>/work/gates/preflight-31251f74.log`, first line `31251f74b6bdd5b491d7ed8a4f277ce123e5148c`:
check-no-merge-commits passed (6 commits); clip-kit 56 of 56; unit tests 5584, pass 5576, fail 0, skipped 8; security
116; Python 298 and 4 passed; `ci-static: passed`; "visual, viewer-graph, integration, acceptance, report and gallery
stages skipped on Windows; CI runs them". `log CR-521`, 2026-12-01T11:47:03Z: "before first push at 31251f7: just
preflight: pass". Not rerun here.

## 8. Review box "Review approved at 31251f7": PASS

`log CR-521`, 2026-12-01T11:42:43Z: "move 33438a1..31251f7 (conflict) inspector approved at
31251f74b6bdd5b491d7ed8a4f277ce123e5148c". It proves a review happened, not the code.

## 9. Changelog and user documentation: PASS

`git diff d3fb82d..HEAD -- CHANGELOG.md`: one line under `## Unreleased`, "A Mermaid or PlantUML diagram or a chart
that draws no longer has a source section under it, in the preview and in the HTML export; a figure that fails to render
still shows its source, closed, under its message (...)". It matches claims 1 and 3. `docs/user/charts.md` ("Errors")
and the export-html clip note say the same as the specification.

## 10. PR description, as posted: FAIL

`gh pr view 553 --json body` equals `<CR>/work/pr-body.md`; no change-request number or planning path.

**Known gap 3 is false.** "A failing JSON, YAML or EBNF diagram counts as drawn, source hidden, when its start line is
preceded on that line by a blank the page trims before drawing but the engine does not skip (for example an ideographic
space at the very start of the block). Read in code, not run." Run:

```text
mx-gaps.log, light and dark (U+3000 first character of the block, bad data):
  g3 ideographic space first line json  state error  preview block  export block  "Your data does not sound like JSON data"
  g3 ideographic space first line yaml  state error  preview block  export block  "Your data does not sound like YAML data"
  g3 ideographic space first line ebnf  state error  preview block  export block  "Syntax error!"
mx-blankstart.log, 12/12 light and 12/12 dark: U+2003, U+3000, U+FEFF, U+202F first: a valid sequence and valid JSON
  draw (rendered, hidden); bad JSON ends error, source shown in preview and export
```

Cause, in code: `render()` in `src/page/modules/plantumlDiagram.ts` takes `textContent?.trim()`; the same trimmed text
goes to the engine and to the error-picture check, so neither sees that blank. With a comment line before the blank, the
engine draws its banner: also `error`, source shown (`g3 comment then ...`).

**Known gap 1 has no proof and was not reproduced.** "A failing JSON, YAML or EBNF diagram counts as drawn, source
hidden, when that kind is reached only through `!include` (the diagram's own first `@start` line is another one)."
27 include forms, light and dark, real engine and include host (`mx-gaps.log` g1, g1b to g1e; `mx-include.log` i1 to
i12; `mx-include2.log` j1 to j10), among them the plain one, `@startuml` / `!include` of a whole bad `@startjson`,
`@startyaml` or `@startebnf` file / `@enduml`: `error`, source shown. Every form that drew an engine error message ended
`error`. The two that ended `rendered` draw no error message: i2 (include after `@enduml`, empty picture) and j2
(`@startyaml` around a whole JSON file, drawn as YAML text). Neither shows the stated mechanism.

Proved, the rest:

- Summary, Deliverables, CSS rule: claims 1 and 3 at base and head. Changes: claims 1 to 3.
- Approved requirements changed: claim 6; the owner's agreement is in `02-answers.md`.
- Requirements changed table: matches the diff and the `@implements_req` and `@tests_req` markers.
- Impacts (three bullets): claims 1 and 4. Blast radius: the `src/` diff touches only the styles, `findIndex.ts` and
  `plantumlDiagram.ts`.
- Autonomous decisions: code and claim 3. The find bar does not search again on a render-state change: no render-state
  code calls it, `refresh()` is called from `contentPatch.ts:135` only, and the other searches follow a user action in
  the bar (read in code).
- Known gaps 2 (the start-line reading, in code), 4, 5, 6, 7 (`mx-gaps.log` g7, `mx-falsealarm.log` 9/9), 8
  (`@plantuml/core` 1.2026.9 in `package.json`), 9, 10 (partial draw run, crash picture not produced), 11 and 12
  (read in code), 13 (the test skips where no Chromium starts; the stand-in replays captured pictures), 14.
- Test plan ticked boxes: claims 6, 7, 8, 9.

Not failures: "Before and after screenshots: provisional, to be added." and the unticked boxes. For whoever edits the
body: Known gap 2 says other characters before `@start` were not probed, while DIAG-032 scenario S8 lists some as
probed. No review is requested on the PR: its author is the owner's account.

## 11. SwRS DIAG-032 says what the product does: FAIL

`requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-032.md` (`proposed`) at the head:

- Line 145, Known issue: "a JSON, YAML or EBNF diagram reached only through an include counts as drawn when it fails."
  Not what the 27 include forms of claim 10 do.
- Line 127, S8 row: "@start after another space character (U+2003, U+3000, U+200B, U+FEFF, U+0085, U+202F) do not begin
  a start line, and the engine draws the banner". Untrue in the page for U+2003, U+3000, U+FEFF and U+202F at the start
  of the block: the page trims them and the diagram draws, or fails with its data message (`mx-blankstart.log`). It
  holds after a comment line. U+200B and U+0085 at the block start were not run here.

## 12. Screenshots before and after: PASS

In `<CR>/work/verifier/evidence/` (`before-after.md` there), before at `d3fb82d`, after at `31251f7`,
`realflow.cjs` modes `shots` and `plant`. Each opened: no username, no home folder. To attach:

| File | Caption |
| --- | --- |
| `before-preview-light.png` | Before, preview: "Diagram source" under the drawn and the failed Mermaid diagram, no "Chart source" under the charts. |
| `after-preview-light.png` | After, preview: nothing under drawn figures; a closed source section under the failed diagram and the failed chart. |
| `before-export-dark.png` | Before, HTML export from the dark theme: a source section under each of the four figures. |
| `after-export-dark.png` | After, HTML export from the dark theme: a source section under the two failed figures only. |
| `before-plantuml-preview-light.png` | Before, preview: "Diagram source" under a drawn PlantUML diagram and under `@startjson5` data that does not parse. |
| `after-plantuml-preview-light.png` | After, preview: the source section only under the `@startjson5` failure. |
| `before-plantuml-export-light.png` | Before, HTML export: "Diagram source" under both PlantUML figures. |
| `after-plantuml-export-light.png` | After, HTML export: the source section only under the failed one. |

## CI: not judged

The CI box is unticked; the run on this head is the Driver's.

## Left to do (not judged here)

Remove or correct Known gaps 1 and 3 in the description (or mark gap 1 UNVERIFIED and narrow it), and correct the two
statements of SwRS DIAG-032. No product change is needed for claims 10 and 11.

NOT VERIFIED
