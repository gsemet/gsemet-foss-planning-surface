# CR-621 round 1: evidence (Evidence 1 to 4 of the specification)

Head under test: the worktree at `4ddfa499` plus the uncommitted round 1 changes (nothing committed). Base: `4ddfa499` (extracted with `git archive` to `work/scratch/base/`).

## Evidence 1: wording check

`uv run --no-sync --group requirements python scripts/check_requirement_wording.py requirements` (default run, exit 0), lines whose path is under `requirements/tiers/{strs,swrs}/{gfm,markdown-extensions,myst,diagrams}/`: **0**.

Warnings per rule, whole bundle:

| rule | base | head |
| --- | --- | --- |
| description-length | 261 | 232 |
| implementation-detail | 65 | 45 |
| one-shall | 154 | 139 |
| title-imperative | 6 | 6 |
| title-length | 197 | 176 |
| total | 683 (671 checked) | 598 (682 checked) |

Four scopes alone, base: 85 (29 description-length, 20 implementation-detail, 15 one-shall, 21 title-length, 0 title-imperative); head: 0. The sorted lines of the other scopes are identical at the base and at the head (`diff` of the two filtered outputs: empty, 598 lines).

## Evidence 2: rules the script cannot see (127 files of the eight folders, `work/scratch/evidence2.py`)

| rule | result |
| --- | --- |
| description has "Markdown OKF Studio SHALL", "the page SHALL" or "the host SHALL"; none of "the Studio/extension/preview SHALL" | 0 violations (after one fix: SwRS-MYST-021 read "Markdown OKF Studio reads ..., it SHALL"; now "When reading ..., Markdown OKF Studio SHALL ...") |
| StRS `user_need` is "A <actor> needs ... so that ..."; no I, me, my, we, our in a `user_need` or a Preserved stakeholder intent | 0 violations (23 StRS) |
| SwRS scenario heading with a kind; no `### Use case diagram`; no `### Rationale` in a SwRS | 0 violations |
| section order: SwRS Normative behavior, scenarios, Verification notes, Known issues, Related requirements, Links; StRS order of section 2 | 0 violations |
| `title` equals the `## ` heading; `description` equals the Normative behavior text | 0 mismatches |

## Evidence 3: markers by trace

`okfreq trace . --json` at the base and at the head. No missing id, duplicate, non-leaf or warning at either; SwRS with an implementing marker 565 -> 576 (+11 new parts), with a test marker 567 -> 576; accepted 22 -> 22; fragment-marker records 4701 -> 4701.

For every requirement not in a split (all scopes): sets of implementing, testing and accepting files and the count of fragment markers per verb and fragment are equal: **0 differences**.

Splits (files: implementing / testing; fragments: `tests#S<n>xN`, N lines; base original against head original and new parts):


### GFM-011 -> GFM-018
| id | impl files base | impl files head | tests files base | tests files head | fragments base | fragments head |
|---|---|---|---|---|---|---|
| GFM-011 | 3 | 3 | 3 | 1 | tests#S1x1, tests#S10x1, tests#S11x2, tests#S3x1, tests#S5x1, tests#S6x1, tests#S7x1, tests#S8x1, tests#S9x1 | tests#S1x1, tests#S3x1, tests#S5x1, tests#S6x1, tests#S7x1 |
| GFM-018 | 0 | 2 | 0 | 3 | - | tests#S1x1, tests#S2x1, tests#S3x1, tests#S4x2 |
- implemented files union, base minus head: none; head minus base: none
- tested files union, base minus head: none; head minus base: none

### GFM-014 -> GFM-019, GFM-020
| id | impl files base | impl files head | tests files base | tests files head | fragments base | fragments head |
|---|---|---|---|---|---|---|
| GFM-014 | 2 | 2 | 2 | 1 | tests#S1x1, tests#S3x2, tests#S4x2 | tests#S1x1 |
| GFM-019 | 0 | 1 | 0 | 2 | - | tests#S1x2, tests#S2x2 |
| GFM-020 | 0 | 1 | 0 | 0 | - | - |
- implemented files union, base minus head: none; head minus base: none
- tested files union, base minus head: none; head minus base: none

### MYST-004 -> MYST-027
| id | impl files base | impl files head | tests files base | tests files head | fragments base | fragments head |
|---|---|---|---|---|---|---|
| MYST-004 | 3 | 2 | 3 | 1 | tests#S2x1, tests#S3x1, tests#S4x2, tests#S5x2 | tests#S2x1, tests#S3x1 |
| MYST-027 | 0 | 2 | 0 | 2 | - | tests#S1x1, tests#S2x2 |
- implemented files union, base minus head: none; head minus base: none
- tested files union, base minus head: ['test/visual/scenarioDefinitions1.ts']; head minus base: none

### MYST-018 -> MYST-028
| id | impl files base | impl files head | tests files base | tests files head | fragments base | fragments head |
|---|---|---|---|---|---|---|
| MYST-018 | 2 | 1 | 1 | 1 | tests#S3x1, tests#S5x1, tests#S6x1 | tests#S3x1 |
| MYST-028 | 0 | 1 | 0 | 1 | - | tests#S1x1, tests#S2x1 |
- implemented files union, base minus head: none; head minus base: none
- tested files union, base minus head: none; head minus base: none

### MYST-020 -> MYST-029, MYST-030
| id | impl files base | impl files head | tests files base | tests files head | fragments base | fragments head |
|---|---|---|---|---|---|---|
| MYST-020 | 3 | 1 | 4 | 2 | tests#S1x2, tests#S2x3, tests#S3x1, tests#S4x1, tests#S5x2 | tests#S1x2, tests#S3x1, tests#S4x1 |
| MYST-029 | 0 | 1 | 0 | 3 | - | tests#S1x3, tests#S2x1 |
| MYST-030 | 0 | 1 | 0 | 1 | - | tests#S1x1, tests#S2x1 |
- implemented files union, base minus head: none; head minus base: none
- tested files union, base minus head: none; head minus base: none

### DIAG-001 -> DIAG-045, DIAG-046
| id | impl files base | impl files head | tests files base | tests files head | fragments base | fragments head |
|---|---|---|---|---|---|---|
| DIAG-001 | 10 | 10 | 17 | 13 | tests#S1x5, tests#S2x3, tests#S3x3, tests#S4x4, tests#S5x1, tests#S7x3, tests#S8x5, tests#S9x4 | tests#S1x5, tests#S2x3, tests#S3x3, tests#S4x4, tests#S5x1 |
| DIAG-045 | 0 | 4 | 0 | 6 | - | tests#S1x5, tests#S2x4 |
| DIAG-046 | 0 | 1 | 0 | 3 | - | tests#S1x3 |
- implemented files union, base minus head: none; head minus base: none
- tested files union, base minus head: none; head minus base: none

### DIAG-003 -> DIAG-047
| id | impl files base | impl files head | tests files base | tests files head | fragments base | fragments head |
|---|---|---|---|---|---|---|
| DIAG-003 | 5 | 5 | 7 | 7 | tests#S1x4, tests#S2x3, tests#S3x4, tests#S4x1, tests#S6x2, tests#S8x1 | tests#S1x4, tests#S2x3, tests#S3x4, tests#S4x1, tests#S6x2, tests#S8x1 |
| DIAG-047 | 0 | 1 | 0 | 0 | - | - |
- implemented files union, base minus head: none; head minus base: none
- tested files union, base minus head: none; head minus base: none

### DIAG-016 -> DIAG-048
| id | impl files base | impl files head | tests files base | tests files head | fragments base | fragments head |
|---|---|---|---|---|---|---|
| DIAG-016 | 4 | 4 | 9 | 9 | tests#S1x3, tests#S10x1, tests#S11x2, tests#S12x4, tests#S2x2, tests#S3x2, tests#S7x1, tests#S8x2, tests#S9x1 | tests#S1x3, tests#S12x4, tests#S2x2, tests#S3x2, tests#S8x2 |
| DIAG-048 | 0 | 1 | 0 | 2 | - | tests#S1x1, tests#S2x1, tests#S3x1, tests#S4x2 |
- implemented files union, base minus head: none; head minus base: none
- tested files union, base minus head: none; head minus base: none


Differences, all explained by the round (reading of the tables):

- The union of implementing files of each split (original plus parts) equals the base set; the union of testing files equals the base set, except MYST-004 -> 027 (below).
- Added `@implements_req` lines of the new parts: GFM-018 (`src/core/protocol/pageToHost.ts`, `src/session/features/hostRequests.ts`), GFM-019 (`mystEngine.ts`), GFM-020 (`mystTables.ts`), MYST-027 (`mystBlockTransforms.ts`, `mystNormalize.ts`, moved off 004), MYST-028 (`hostEvents.ts`, moved off 018), MYST-029 (`mystUnclosedFences.ts`, moved off 020), MYST-030 (`mystNestedBlockBreaks.ts`, moved off 020), DIAG-045 (4 files), DIAG-046 (1), DIAG-047 (`plantUmlRenderer.ts`), DIAG-048 (`plantUmlIncludes.ts`). MYST-004, 018 and 020 lose the implementing file they handed over; no other marker line is removed.
- Fragments followed to the new id: GFM-011 S8 to S11 -> GFM-018 S1 to S4 (S8 -> S1, S9 -> S2, S10 -> S3, S11 x2 -> S4 x2); GFM-014 S3, S4 -> GFM-019 S1, S2; MYST-004 S4, S5 -> MYST-027 S1, S2; MYST-018 S5, S6 -> MYST-028 S1, S2; MYST-020 S2 -> MYST-029 S1, S5 -> MYST-030 S1; DIAG-001 S7 -> 046 S1, S8 -> 045 S1, S9 -> 045 S2; DIAG-016 S7, S9, S10, S11 -> DIAG-048 S1 to S4.
- Marker changes that are not a pure follow (from the MYST coder's report, `r1-myst.md` section 4), all in splits of MYST: `mystFeatures.test.ts:375` MYST-004#S4 -> 004#S2 (the test checks the fence length, not the dropdown); `test/visual/scenarioDefinitions1.ts` line 248 `MYST-004#S4` removed (its fixture has no dropdown; so `test/visual/scenarioDefinitions1.ts` no longer tests 004: the only differing file in the union); `renderReq.syntaxErrors.requirements.test.ts`: five stale `MYST-020#S5` lines removed and three retargeted to S1 or S3. The trace counts equal (4701) because the other follows keep their lines. MYST-020 S2 and S5 stay unused (gaps).
- Markers added for new scenarios: none in this round (GFM-020 S1 and S2, DIAG-047 S1 are unmarked; no test is added, Q3 (a)). MYST-029 S2 and MYST-030 S2 are the new boundary scenarios of MYST-020 and carry a marker from an existing test (`renderReq.syntaxErrors.requirements.test.ts` 204, `blockBreakInContainer.test.ts` 34).

`just check-markers`: pass (15 companion files, 576 in-force SwRS marked, 12 files on the baseline; `scripts/marker-baseline.json` not changed). `okfreq validate requirements --check-links --project-root .`: 682 requirements, 0 errors, 41 warnings (all "Broken cross-link" of example text, same count as at the base). `just requirements-lint`: exit 0. `just requirements-ids-check`: passed (22 ids added, 67 refs compared; 11 SwRS added by this CR plus the ids of the restructure CR against `origin/main`).

## Evidence 4: no behaviour change

`git diff --name-only` (the working tree against `HEAD`), outside the four scopes' requirement folders:

- `requirements/tiers/log.md` (the entry), the generated indexes and Links blocks of the four scopes;
- Other requirement files (citations of a changed id or of a reworded title, each by hand or by `requirements-update`): `strs/preview/StRS-MDOKFSTUDIO-PREVIEW-001.md` (generated list of SwRS titles), `swrs/preview/SwRS-MDOKFSTUDIO-PREVIEW-007.md` and `PREVIEW-012.md` (generated parent titles), `swrs/editing/SwRS-MDOKFSTUDIO-EDIT-008.md` (DIAG-001 -> DIAG-046, a citation that follows the moved behaviour, 2 lines), `swrs/workspace/SwRS-MDOKFSTUDIO-WORK-011.md` (MYST-018 -> MYST-028, 1 line);
- `docs/security-evidence.md` (2 lines: DIAG-016 -> DIAG-048);
- 16 `src/` and 22 `test/` files (comment lines only); no other path (`git diff --name-only | grep -vE '^(requirements|src|test|docs)/'` is empty). Untracked: the 11 new SwRS files.

`git diff -U0 -- src test docs`, lines other than `@implements_req`, `@tests_req` and `@accepts_req` lines: 12 lines, all comments or documentation prose naming a SwRS id: `docs/security-evidence.md` (2 lines, 016 -> 048) and 5 block-comment line pairs in `src/core/render/mermaidFont.ts`, `src/page/modules/mermaidAuthorSize.ts`, `src/page/modules/mermaidDisplaySize.ts` and `test/page/mermaidCompact.test.ts` (`SwRS DIAG-001 S8` -> `DIAG-045 S1`, and the like). No code line, test assertion or test title changed.

Untracked and ignored, not in the diff: `node_modules` (a link to the main checkout's, made by the gfm coder); `work/scratch/` is in the planning folder.
