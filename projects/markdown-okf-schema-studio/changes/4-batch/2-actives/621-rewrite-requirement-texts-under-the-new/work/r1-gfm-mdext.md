# CR-621 round 1: scopes gfm and markdown-extensions

Worktree: `markdown-okf-schema-studio.worktrees/batch-15-CR-621`. Nothing committed. `requirements-update` not run, so the generated blocks (Links, `implemented_in_files`, `tested_in_files`, `derived_by` of the new and split files) are not refreshed.

## SwRS read and decision

| SwRS | Decision | Reason |
|---|---|---|
| GFM-001 typography | one behaviour | clauses are boundaries of one rendering |
| GFM-002, 003, 004, 006 | one behaviour | one display rule each; numbers moved to scenarios and Verification notes |
| GFM-005 CommonMark constructs | one behaviour | palette modes and the long document are boundary scenarios |
| GFM-007 highlight and literal | one behaviour | both are the same code-block output |
| GFM-008 box, scroll, margin | one behaviour | one box style |
| GFM-009, 010, 012, 013 | one behaviour | 012: the on/off setting is one behaviour, its 2 SHALL became one |
| GFM-011 copy | SPLIT | page copy and confirm vs. host refusing invalid requests (GFM-018) |
| GFM-014 | SPLIT | strikethrough (kept), footnote (GFM-019), pipe-table alignment (GFM-020) |
| GFM-015, 016, 017 | one behaviour | alert end, checkbox, raw HTML table rebuild |
| MDEXT-001 to 006 | one behaviour | MDEXT-004 keep, apply, diagnostic is one colour rule |

## Splits

- GFM-011 keeps S1 to S7. Old S8 to S13 became GFM-018 S1 to S6 (new id, `--lifecycle proposed`). Kinds: S1 boundary, S2 refusal, S3 boundary, S4 refusal, S5 nominal, S6 boundary. `relates_to` both ways; `depends_on` TRUST-003, 011, 013 on both; `derives_from` StRS-GFM-002.
- GFM-014 keeps S1, S2. Old S3, S4 became GFM-019 S1, S2 (footnote). Old S5, S6 became GFM-020 S1, S2 (pipe table). `relates_to` among the three; `derives_from` StRS-GFM-003.
- Marker changes (comment lines only):
  - `src/core/protocol/pageToHost.ts`, `src/session/features/hostRequests.ts`: added `@implements_req GFM-018`.
  - `src/core/render/mystEngine.ts`: added `@implements_req GFM-019` (3 ids with 014 and 005, cap held). `src/core/render/mystTables.ts`: added `GFM-020`.
  - `test/core/protocol/pageToHost.test.ts`: GFM-011#S8 to GFM-018#S1, #S10 to GFM-018#S3.
  - `test/page/modules/codeCopy.test.ts` (lines 233, 489) and `test/session/renderReq.codeCopy.requirements.test.ts` (line 87): GFM-011#S11 to GFM-018#S4; same file line 64: GFM-011#S9 to GFM-018#S2.
  - `test/core/render/mystFeatures.test.ts`, `mystPaletteRendering.test.ts`: GFM-014#S3, #S4 to GFM-019#S1, #S2.
  - `scripts/marker-baseline.json`: unchanged.
- StRS-GFM-002 main path cites GFM-018 for the oversized/non-string refusal, and its `derived_by` lists GFM-018. StRS-GFM-003 main path S1 now walks GFM-014, GFM-019, GFM-020.

## Approved StRS changed (form only, same meaning)

`approved_by: gaetan@xeberon.net`, `approved_at: 2026-12-16T11:13:08+01:00` on both.

- StRS-GFM-003
  - title: "GitHub Flavored Markdown renders as on GitHub, safely" -> "A reader reads GitHub Flavored Markdown as on GitHub, safely"
  - description: "the Studio SHALL show them..." -> "Markdown OKF Studio SHALL show them..." (rest unchanged)
  - user_need: unchanged (already "A writer needs ... so that ...")
- StRS-MDEXT-001
  - title: "The Studio's own Markdown additions render safely" -> "A reader reads the Studio's own Markdown additions safely"
  - description: "the Studio SHALL render the marker..." -> "Markdown OKF Studio SHALL render the marker..."
  - user_need: "A writer who marks a note with a bold word in a block quote, or colours a word, needs the preview to show an admonition and the colour, and never an unsafe colour." -> "A writer needs a bold word in a block quote to show as an admonition and a coloured word to show its colour, so that no unsafe colour ever reaches the preview."

Other StRS (proposed): GFM-001 and GFM-002 subject; GFM-002 user_need to singular "A reader ... so that ..."; MDEXT-002 title shortened to "A reviewer picks one option of a plan with one click", one-SHALL description, third-person user_need and intent.

## Meaning corrected

- StRS-GFM-003 frontmatter scenario S2 title said "Unsafe content never renders" while the path is "Alerts and raw HTML tables": aligned to the path.
- SwRS-GFM-004 frontmatter `project: MDOKFSTUDIO` set to `markdown-okf-schema-studio`.
- StRS-MDEXT-002 description claimed a refusal in the one sentence; the refusal is now only in the SwRS scenarios (MDEXT-006).

## Uncovered scenarios

No new uncovered scenario beyond the ones already unmarked before: GFM-020 S1, S2 (pipe-table alignment, no test marker), GFM-014 S2 (single tilde), GFM-018 S5, S6 (no marker). Not verified with `okfreq trace` (refresh not run).

## Requirements in the wrong scope (left in place)

- Display or typography, likely `preview`: GFM-001, 002, 003, 004, 006, 008 (partly), 012 (a display setting).
- Copy-button interaction, likely `preview`: GFM-010, 011, 018.

## Defects found

- StRS-MDEXT-001 has an empty `### Main paths` section although `scenarios` declares S1. Left empty (a path would add a state to an approved StRS); `okfreq validate` does not flag it.

## Wording script, scopes gfm and markdown-extensions

`uv run --no-sync --group requirements python scripts/check_requirement_wording.py requirements | grep -E "/(gfm|markdown-extensions)/"`: 0 lines (baseline was 20). Whole bundle: 682 checked, 664 advisory warnings, none mine.

## Commands and results

- `uv sync --group requirements` (once, the worktree venv lacked okfreq).
- `uv run --no-sync --group requirements okfreq validate requirements --check-links --project-root .`: 682 requirements, 0 errors, 41 warnings (all "Broken cross-link" on example text such as `url`, `path`; two in my scopes: GFM-016, MDEXT-002, text examples already present before).
- `just check-markers`: fails because of the diagrams coder's in-progress work (`fragment-unexpected` on DIAG-045, DIAG-046); zero line mentions GFM or MDEXT. `node_modules` was absent, so I made a junction `node_modules` to the main checkout's (untracked, ignored).
- Checks by script on my 8 folders: every `## <title>` equals the frontmatter title; no "the Studio/extension/preview SHALL"; no first person in StRS `user_need`; SwRS section order holds; no Rationale or Use case in a SwRS.

## Checklist

- Section 1 wording: done. Section 2 body: done (details moved to scenarios or Verification notes). Section 3 splits and markers: done. Section 4 approved StRS: done.
- Generated blocks refresh: open: `just requirements-update` is a later step.
- Marker gate for the whole tree: open: waits for the diagrams coder.
