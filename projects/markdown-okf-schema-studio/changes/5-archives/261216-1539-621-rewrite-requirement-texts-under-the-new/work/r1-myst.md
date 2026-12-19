# CR-621 round 1, scope myst: coder report

Worktree: `C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-15-CR-621`. Nothing committed, `log.md` untouched, `just requirements-update` not run (Links blocks, `derived_by`, `implemented_in_files`, `tested_in_files` and indexes are stale until the later step). Helper scripts: `work/scratch/myst_lib.py`, `myst_step1.py`, `myst_step2.py`, `myst_markers.py`.

## 1. SwRS read and decision

Every one of the 26 SwRS was read in full. Description, title and heading were rewritten for all (subject "Markdown OKF Studio", no backticks or code, one SHALL, at most 60 words). Sections were reordered where needed to Normative, scenarios, Verification notes, Known issues, Related requirements (001, 002, 006, 008, 011, 012, 013, 019, 022, 023, 024, 025 and others).

| SwRS | Decision | Reason |
| --- | --- | --- |
| 001, 002, 003, 005, 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016, 017, 019, 021, 022, 023, 024, 025, 026 | one behaviour | The extra clauses of the old descriptions (refusals, boundaries, details) are already scenarios; they were cut from the statement, not from the body. 012: validation and answer of the message are cases of the one rename. 008: failure, active content and scroll clauses stay scenarios S4 to S9. |
| 004 | split | Nest and map as one block, versus collapse of dropdowns: two observable behaviours. |
| 018 | split | Problems view publishing, versus re-render on a conf.py change (different trigger and outcome). |
| 020 | split (3) | Raw source of a construct, versus unclosed fence before a heading (warning, partial source), versus +++ line in a container. |

Titles changed: 004, 008, 014, 018, 020. All others keep their title.

## 2. Splits

| Original | Keeps | New SwRS | Scenario moves |
| --- | --- | --- | --- |
| 004 "Admonitions nest and map as one block" | S1, S2, S3 | 027 "Dropdown admonitions collapse under their title" (StRS-007, proposed) | old 004 S4 -> 027 S1 (boundary), old 004 S5 -> 027 S2 (nominal) |
| 018 "Extension warnings appear in the Problems view" | S1 to S4 | 028 "A conf.py change re-renders the previews it governs" (StRS-004) | old 018 S5 -> 028 S1, old S6 -> 028 S2 |
| 020 "A construct the parser cannot build shows as source code" | S1, S3, S4 (S4 loses the closed-fence row) | 029 "An unclosed fence before a heading shows only its opening line" (StRS-002) | old 020 S2 -> 029 S1; new 029 S2 (boundary) made from the removed S4 row (closed fence, or unclosed with no heading) |
| | | 030 "A +++ line inside a container renders as text" (StRS-002) | old 020 S5 -> 030 S1 (without the root row and the card row); new 030 S2 (boundary) holds those two rows (root +++ stays a block break, card footer split, SwRS-MYST-024) |

`relates_to` was added in both directions (004-027, 018-028, 020-029, 020-030). New files were created with `okfreq new swrs --lifecycle proposed`; 020 S2 and S5 ids are now unused (gaps allowed).

### Marker changes (src and test; only marker lines changed, checked with `git diff -U0`)

`@implements_req`:
- `src/core/render/mystBlockTransforms.ts:51` 004 -> 027 (dropdown `details` range)
- `src/core/render/mystNormalize.ts:258` 004 -> 027 (dropdown directive handler)
- `src/core/render/mystUnclosedFences.ts:35` 020 -> 029
- `src/core/render/mystNestedBlockBreaks.ts:44` 020 -> 030
- `src/session/hostEvents.ts:182` 018 -> 028
- unchanged: `admonition.ts:26` (004), `mystNormalize.ts:199` (003, 004), `mystDirectiveErrors.ts:10` (020), `diagnostics.ts:31` (018, 019)

`@tests_req`:
- `test/core/render/mystFeatures.test.ts`: 645 004#S4 -> 027#S1; 646 and 678 004#S5 -> 027#S2; 375 004#S4 -> 004#S2 (marker fix, see section 4)
- `test/page/runtimeLineMarkerPlacement.test.ts:163` 004#S5 -> 027#S2
- `test/visual/scenarioDefinitions1.ts:248` 004#S4 removed (see section 4); `:1404` 020#S2 -> 029#S1
- `test/integration/mystDiagnostics.test.ts:47,48` 018#S5, #S6 -> 028#S1, #S2
- `test/core/render/alertSourceLines.test.ts:311` 020#S2 -> 029#S1
- `test/core/render/blockBreakInContainer.test.ts:28` 020#S5 -> 030#S1; `:34` 020#S5 -> 030#S2
- `test/core/render/renderReq.syntaxErrors.requirements.test.ts`: 158 020#S2 -> 029#S1; 184 020#S2 -> 029#S1 (020#S1 kept); 204 020#S2 -> 029#S2; 215 020#S2 -> 029#S1 (020#S1 kept); stale 020#S5 lines dropped at 29, 36, 92, 101, 127; 49 and 110 S5 -> S1; 80 S5 -> S3

Cross-citations updated: `swrs/workspace/SwRS-MDOKFSTUDIO-WORK-011.md:111` (018 -> 028); StRS-MYST-007 Main paths (dropdown option -> 027); StRS-MYST-004 Main paths (new step with 028 and its refusal option); StRS-MYST-002 Main paths (029 and 030). Left as they are: TRUST-001 line 122 (Problems view, still 018) and PREVIEW-029 line 74 (cites 004 for panel colour and title line).

## 3. Approved StRS changed

None. No myst StRS is approved (all `req_lifecycle: proposed`; no `approved_by` / `approved_at`). Section 4 of the spec had nothing to do for myst. The 10 StRS were rewritten as proposed ones:

| StRS | New title | New description | user_need |
| --- | --- | --- | --- |
| 001 | unchanged | one SHALL, "Markdown OKF Studio" | unchanged |
| 002 | A writer sees constructs a build resolves as labelled placeholders (was "Constructs the preview cannot build stay visible and labelled") | adds the unbuildable fence | third person "A writer needs ..." |
| 003 | A writer reads typeset maths offline and keeps bad formulas readable | | idem |
| 004 | A writer learns of Sphinx configuration gaps before building | banner detail moved out (stays in Rationale) | "A writer needs ... so that ..." (was "As a Sphinx author, I want ...") |
| 005 | unchanged | 67 words cut to under 60, one SHALL | idem |
| 006 | A writer sees a toctree list its documents and mark missing ones | | idem |
| 007 | A writer reads admonitions and context tags as distinct callouts | 2 SHALL cut to 1 | idem |
| 008 | A writer lays out grids, cards and tabs in the preview | | idem |
| 009 | A writer sees figures and tables as the source sizes and shapes them | | idem |
| 010 | A writer reads typeset definition lists and inline roles | 2 SHALL cut to 1 | idem |

"Preserved stakeholder intent" is now third person in 002, 003, 004, 006 (other StRS already were or got "Writers want ..."). Also fixed stale "Taken from StRS-MDOKFSTUDIO-MYST-007 ..." lines in StRS-007 to 010 (see section 4).

## 4. Meaning corrected

- StRS-007, 008, 009, 010 Rationale cited "StRS-MDOKFSTUDIO-MYST-007" as the source of the content, but 007 is a live StRS of its own: the citation is replaced by "an earlier, broader StRS of the MyST scope (retired)".
- `mystFeatures.test.ts:375`: the test of nested backtick and colon delimiters carried 004#S4 (dropdown); it checks the fence length, so 004#S2.
- `scenarioDefinitions1.ts:248` (scenario admonitions-dark-titled): marked 004#S4 (dropdown collapse), but its fixture `02-admonition-gallery.md` holds no dropdown and its assertions check titles and colours. The marker is removed rather than guessed to another scenario.
- Stale `020#S5` markers on tests of the S1, S3, S4 behaviour (unclosed directives): removed or retargeted (section 2).
- 018 Verification notes now state that entries carry the code `myst-extension` and the source Markdown OKF-Schema Studio (the details removed from the description).
- 020 Known issue now points to SwRS-MYST-029 for the one case with a diagnostic.

## 5. Uncovered scenarios (no `@tests_req` with the fragment)

001 S2, S4; 002 S3; 003 S2, S7; 004 S1; 005 S5, S7; 006 S4; 009 S2, S4, S5, S6; 010 S3, S4; 011 S4, S9, S10; 012 S5, S6; 015 S1, S6, S7; 016 S6; 017 S2, S4; 018 S1, S2, S4; 019 S3, S5; 024 S4. The new 027 to 030 are fully covered. Not changed: markers are never added by guess. 016 and 017 CRLF and CR line-break cases remain untested (existing notes).

## 6. Requirements in the wrong scope (not moved, for the later step)

- 021 (fence and front matter reading rules, derives from the preview use case): `gfm` or `preview`.
- 026 (standalone page KaTeX fonts): `embed`.
- 018, 019 and 028 (Problems view, banner, watcher): `workspace` or `preview`.
- 011 and 012 (label rename from the anchor icon): `editing`.

Other observations: StRS-MYST-001 has an empty "Main paths" section but declares scenario S1; SwRS-MYST-022 and 023 carry `project: MDOKFSTUDIO` instead of `markdown-okf-schema-studio`. Both left as is.

## 7. Wording script, filtered to myst

`uv run --no-sync python scripts/check_requirement_wording.py requirements | grep -ci myst` gives `0` (before: 3 StRS and 21 SwRS warnings: implementation-detail, description-length, one-shall, title-length). The 4 new SwRS are included.

Rules the script cannot see, checked with a Python pass over the 10 StRS and 30 SwRS: title equals heading; description equals the Normative paragraph; subject "Markdown OKF Studio" (012 uses "the host", its actor); scenario headings carry a kind and body ids equal frontmatter ids; section order; StRS user_need "A writer needs ..."; no LF/CRLF mix. Result: no failure (3 remaining hits of "the extension" are narrative Main-paths text of StRS-003, StRS-004 and SwRS-008 S3; StRS-004's was reworded).

## 8. Commands run and results

- `uv run --no-sync --group requirements okfreq validate requirements --check-links --project-root .`: pass, `682 requirements, 0 errors, 41 warnings` (all W2 broken cross-links of example links in text, none new; the myst one is the `a.md` example of SwRS-001 S7).
- `just check-markers`: pass, `15 companion file(s), 576 in-force SwRS marked, 12 files on the marker baseline` (baseline not grown).
- `uv run --no-sync --group requirements okfreq trace . --json`: 576 implemented, 576 tested, 0 missing ids, 0 duplicates, 0 warnings.
- wording script: see section 7.
- Not run (not mine): `just requirements-update`, `just preflight`, any commit.
