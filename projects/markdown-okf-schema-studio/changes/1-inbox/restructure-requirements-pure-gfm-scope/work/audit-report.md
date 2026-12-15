# Audit of requirements/ (2026-12-15, Opus sub-agent, read-only)

"In force" = proposed, approved or draft. "Retired" = superseded or deprecated. Counts after moves are estimates (±5).

## A. Inventory

1336 requirement files: StRS 160 (102 in force: proposed 86, approved 16; 56 superseded, 2 deprecated); SwRS 1176 (562 in force, all proposed; 550 superseded, 64 deprecated). 58% of the files are retired and the site counts them.

| Scope (token) | StRS total / in force (approved) | SwRS total / in force | Real content |
|---|---|---|---|
| rendering-core (CORE) | 8 / 6 (1) | 104 / 49 | Rendering pipeline, include, placeholders; ~27 SwRS are about site, CI, release, skill (not the product) |
| code-blocks (CODE) | 4 / 2 | 40 / 8 | Highlighting, copy button, captions |
| gfm (GFM) | 5 / 3 (1) | 41 / 9 | Autolinks, strikethrough, pipe tables, footnotes, alerts, task lists, raw HTML tables, colour spans, radio lists |
| myst (MYST) | 18 / 9 | 103 / 24 | Directives, roles, admonitions, grids, cards, tabs, figures, toctree, maths |
| diagrams (DIAG) | 18 / 8 (2) | 145 / 44 | Mermaid, PlantUML, charts, Excalidraw, draw.io |
| frontmatter-schema (FMSCHEMA) | 18 / 4 | 93 / 22 | Schema discovery, validation, diagnostics |
| frontmatter-editing (FMEDIT) | 11 / 3 | 87 / 12 | Properties table and field editors |
| layout-width (LAYOUT) | 9 / 3 (2) | 44 / 10 | Width modes, wide tables, sticky headings |
| theme-zoom (THEME) | 3 / 3 | 14 / 9 | Themes, zoom, standalone page theme (THEME-057/058) |
| toolbar-navigation (TOOLBAR) | 9 / 9 | 55 / 36 | Toolbar, outline, folding, find, links, export to HTML |
| block-editing (BLOCK) | 10 / 9 (3) | 99 / 73 | Edit mode, block editors, write-back |
| palette-slash (PALETTE) | 10 / 9 (1) | 81 / 62 | Edit bar, slash menu, palette modes, forms |
| table-editing (TABLE) | 10 / 8 (1) | 45 / 27 | Cell editor, row/column handles, table bar, conversion |
| review-annotations (REVIEW) | 8 / 8 (4) | 93 / 77 | Comment threads, change bars, diffs, picture frames |
| lifecycle-sync (LIFE) | 12 / 11 | 92 / 69 | Opening, source/Studio pair, settings, sync, embedded web Studio (LIFE-204..217) |
| trust-security (TRUST) | 7 / 7 (1) | 40 / 31 | Sanitizer, CSP, Restricted Mode; also VSIX and gitleaks packaging (TRUST-074, 075, 092..095) |

Marker lines (src, test, sphinx, scripts, skills): about 1,912 `@implements_req` and 7,404 `@tests_req` lines in about 1,260 files, plus `@accepts_req` (BLOCK 5, LIFE 10, TRUST 5, REVIEW 4, TABLE 4, others 1-2). IDs also appear in `requirements/tiers/log.md` (740 mentions), docs/ (9 files), skills/ (4), .agents/ (3), CHANGELOG.md and the external planning surface.

Places that name scopes, groups or folders: `requirements/config.yml`; `test/shared/e2eGroups.ts` (GROUPS, INTEGRATION_TESTS); `test/site/e2eGroups.test.ts` (16 groups, 563 visual scenario ids); `test/visual/*` (scenario ids `<group>/vNN-...`, `gallery.json`, SwRS verification notes cite them); `test/site/requirementsViewer/model.ts:359-378` (`buildAreas`: area titles from GROUPS, fixtures in cards/home/model tests); `.github/workflows/ci.yml:615-622` (acceptance matrix `group: [trust-security]`) and `justfile:642`; `requirements/guidelines/project.guidelines.md:204-206`; `AGENTS.md`; `docs/how-we-test.md`; `.agents/guidelines/release-process.guidelines.md:423`; test/build (`runnerArgs.test.ts`, `selectAcceptanceAttempts.test.ts`, `test_select_e2e_run.py`, `test_visual_parts.py`, `test_workflows.py`); hard-coded requirement paths in `test/build/perfKpi.test.ts:49` and `test/core/frontmatter/requirementSchemas.test.ts:40-41`; `scripts/check-marker-companions.mjs` (`ACCEPTANCE_OUTSIDE_VSCODE`: CORE-007, CORE-008, TRUST-014, LIFE-025); `EXAMPLE_SWRS_ID` in `test/site/requirementsViewer/model.ts:13` (home page example).

Coupling scope/e2e group: by convention, only two mechanical links (site area titles from GROUPS; acceptance file name and CI shard keyed by group). A scope that is not a group degrades to its raw id with no description on the site; nothing fails. The groups key 563 frozen visual scenarios: keep them, decouple the scopes.

## B. GFM purity

Engine: `myst-parser` 1.8.1 (markdown-it 13) in `src/core/render/mystEngine.ts`. Tables, footnotes, task lists are on by default; strikethrough is enabled by the project (`MYST_PARSE_OPTIONS`, GFM-008); bare-URL autolinks are a custom transform (GFM-001; e-mail autolinks deliberately not linked although the spec links them); checkboxes custom (`checkboxMarkers.ts`); alerts custom (`mystGithubAlerts.ts`); tagfilter not implemented (the sanitizer allow-list is stricter). No GFM/CommonMark spec conformance suite exists (no spec.json); all GFM tests are hand-written. The gfm page is thin because (1) it counts 32 retired SwRS (in force: 3 StRS, 9 SwRS) and (2) the requirements specify only what the project adds or changes, trusting the parser for the rest; this is written nowhere. The palette mode `gfm` (default) means "what github.com renders plus Studio extras", which explains GFM-040 sitting in gfm.

In-force gfm requirements: GFM-001 autolinks (GFM; documented deviation: no e-mail autolinks; scenario S6 is editor behaviour); GFM-008 strikethrough + footnotes + pipe tables (strikethrough/tables GFM; footnotes are github.com, not spec 0.29); GFM-009 alerts (github.com feature, not in the spec; legacy `**Note**` form is custom); GFM-016 task-list checkboxes (GFM for list items; checkboxes in paragraphs, table cells, directive bodies, admonition titles are custom); GFM-021 toggle a checkbox (extension UI); GFM-031 raw HTML table allow-list (sanitizer subset, custom); GFM-034 colour spans (custom); GFM-040 radio list (custom); GFM-041 choosing an option (custom). StRS: GFM-002 (approved, README-style rendering, mixed), GFM-003 toggling checkboxes (extension UI), GFM-005 radio (custom).

GFM constructs elsewhere: CORE-088 (CommonMark in every palette mode), CORE-077, LAYOUT-032/044 (wide tables), TABLE-111, TABLE-121, BLOCK-282, BLOCK-285 (footnote editing), CORE-071 (README HTML like GitHub), PALETTE-115/124/125/264/078, StRS-PALETTE-020. Already moved out: GFM-022, 025, 026, 029, 030, 033.

## C. Table editing

In force: 8 StRS and 27 SwRS (numbers go up to 127, 45 files exist). About 21 SwRS are pipe-only or form-neutral (001, 006, 013, 018, 025, 034, 048, 064, 085, 091, 094, 106, 111, 119..121, 123..127); 002, 007, 055, 094 cover pipe and list-table; 122 (conversion), 115 (`{table}` caption), 117 (HTML table) are cross-form. Handles, bar, conversion and insertion are one interaction model for all forms.

## D. Misplaced, duplicated, process

1. Process/site/CI/skill in rendering-core: StRS-CORE-006, 007, 008 and about 27 SwRS (site viewer CORE-069, 080..087, 091..093, 095, 096, 098, 100, 101; release and CI 075, 076, 078, 094, 097, 099; skill 073, 074). CORE-087 and 090 derive from StRS-TRUST-014.
2. Packaging in trust-security: TRUST-074, 075, 092..095.
3. Embedded web Studio spread over 7 scopes (parent StRS-LIFE-025): CORE-102..104, TRUST-098..101, TOOLBAR-139, BLOCK-287..289, REVIEW-256, LIFE-204..215 (LIFE-216, 217 are release/process).
4. Export split: TOOLBAR-134..137, THEME-057/058, TRUST-096; FMSCHEMA-091 and DIAG-128 derive from StRS-TOOLBAR-014.
5. Near-duplicates: PALETTE-078 vs TABLE-106; StRS-PALETTE-020 vs StRS-TABLE-016; Find CORE-043 vs TOOLBAR-009/010; wikilinks CORE-010 vs TOOLBAR-098; links TOOLBAR-077..117 vs FMSCHEMA; CORE-071 vs GFM-031.
6. Odd parents: MYST-097 derives from StRS-CORE-001; SwRS-TRUST-005 derives from 10 StRS.

## E. Wording (all 664 in-force requirements)

| Measure | StRS (102) | SwRS (562) |
|---|---|---|
| Title starts "The/A/An" | 77 | 331 |
| Truly imperative title | 1 (LIFE-025) | ~4 (REVIEW-252..255) |
| Title over 80 characters | 11 | 78 |
| More than one SHALL | 6 | 148 (26%) |
| Subject of SHALL | "the Studio" 97 | "the extension" 339, "the page" 76, "the host" 18, "the preview" 17, others |
| Description starts When / While / Where | 90 / 6 / 1 | 511 / 35 / 0 |
| Description words median / p90 / max | 53 / 75 / 116 | 56 / 97 / 322 (REVIEW-009) |
| Inline code, px or ms in description | 0 | 43 / 22 |
| user_need "As a ..., I ..." | 87 (15 in another form: CODE-001, CORE-001/002/003, DIAG-015..018, TOOLBAR-002/003, CORE-007, CORE-008) | none |
| Sections | Normative behavior, Preserved stakeholder intent, Rationale and constraints, Main paths 102 each; Use case diagram 100 | Normative behavior, Verification notes 562; Related requirements 294; Known issue 72; Use case diagram 2 (wrong tier) |
| Scenario kinds | | nominal 1444, boundary 1005, refusal 559, failure 21; ~22 headings without kind; GIVEN/WHEN/THEN upper case in 544 of 562 |

Good examples: SwRS-TABLE-055, SwRS-PALETTE-280, StRS-MYST-012. Bad: SwRS-REVIEW-009 (322 words, multi-SHALL, long comma-joined title), SwRS-DIAG-084 (313 words, implementation detail), BLOCK-268, BLOCK-271 (two subjects), StRS-TOOLBAR-003 ("The reader", no EARS trigger). Actors (writer, reader, editor, reviewer, maintainer, developer of a web application) are not defined in the glossary.

## F. Target structures and migration

okfreq has no move, rename or renumber command (`new`, `supersede`, `archive`, `retire`, `trace`, `validate`, `lint`, `update-coverage`, ...). `id_policy: scope-prefix-sequence`: the token names the scope, so changing scope means a new ID.
- Path 1 (okfreq native): `new` in the new scope, then `supersede`: keeps history, adds ~660 files (about 1,270 retired), every marker still rewritten.
- Path 2 (scripted clean start): delete retired files (git keeps them), new IDs from 001, rewrite `id`, `derives_from`, `depends_on`, `superseded_by`, Related requirements links, markers in ~1,260 files (keep `#S<n>`), `ACCEPTANCE_OUTSIDE_VSCODE`, `perfKpi.test.ts:49`, `requirementSchemas.test.ts:40-41`, site fixtures, docs, skills, .agents; run `update-coverage` and `lint`; commit an old-to-new mapping table. Conflicts with constitution section 1 and the baseline ("IDs never reused", "retire only drafts"); needs a written one-time exception; the 16 approved StRS need the owner's confirmation. Leave CHANGELOG, release notes and `log.md` as history (plus the mapping table). Proof of no loss: `okfreq trace` before/after, per-requirement implements/tests/accepts counts equal under the mapping; `okfreq validate`. Effort ~1-2 days.

Option 1 (about 12 scopes by product area; chosen): gfm 2/5, markdown-extensions 3/8, myst (+code-blocks) 11/33, diagrams 8/44, frontmatter 7/34, preview 18/75, editing 19/136, tables 8/27, review 8/76, workspace 10/55, trust 7/21, embed 1/24, delivery 3/~35 (StRS / SwRS in force, estimates).
Option 2: keep 16 scopes, purify only (17-18 scopes). Option 3: 7 coarse scopes (gfm purity becomes a title prefix, scopes of 160-200 SwRS).
Decoupling from the e2e groups needs a title/description source for the site (scope `description` in config.yml or a map) and rewording of the guideline and AGENTS.md.

## G. Proposed authoring rules (from the audit)

1. One system name per tier: StRS "the Studio", SwRS "the extension"; "the page" and "the host" only in SwRS about the page/host protocol, defined in the glossary.
2. Closed actor list in `.agents/glossary/common.md`: writer, reader, reviewer, agent, host application developer; maintainer only in delivery.
3. Description = one EARS sentence (When / While / Where / If-then), exactly one SHALL, at most 60 words; checked by a lint script.
4. No code, attribute or message names, pixel or millisecond values in the title or description (they go in Verification notes), except a number that is the requirement itself.
5. Titles: third-person present tense, actor or construct first, no final period, at most 70 characters; no imperative, no bare noun phrase.
StRS: title `A <actor> <does something>`; description `When <situation>, the Studio SHALL <outcome>.`; user_need `As a <actor>, I <need> so that <benefit>.`; body as today. SwRS: title `<Subject> <verb>s <object> [condition]`; description `When <trigger>, the extension SHALL <one observable response>.`; scenarios `### Scenario S<n> (<kind>): <title>` with upper-case GIVEN/WHEN/THEN, every scenario has a kind; no Use case diagram in an SwRS; table SwRS name the forms they cover.
Scope rules: every scope in `config.yml` has a one-sentence "holds / does not hold" statement shown on the site; a process or project requirement never goes in a product scope.

## H. Auditor's open questions (with its recommendation)

1 alerts and footnotes (markdown-extensions); 2 clean start vs supersede (clean start with exception); 3 table split (keep one tables scope); 4 decouple scopes from e2e groups (yes); 5 process requirements (delivery scope); 6 embedded Studio scope (own `embed` scope for the host contract); 7 re-approval of the 16 approved StRS (one batch on the mapping table); 8 GFM spec-example test set (yes, small and fixed, documented deviations); 9 wording clean-up after the renumbering (separate pass).
