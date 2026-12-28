# CR-712 verification

Result: VERIFIED (full pass; PR description not judged)
Head: 071b7e3f58809168820e159d8d2f544941442c56
open: none
Read with: C15 as amended by the owner's walk-series rules (see C15); real-window proof carried from e1277d2 (C6, C8, C10, C11).

## Scope and proof

- Judged SHA: `071b7e3f` unless a line says otherwise. Base: `7f437c17` (`git merge-base`). `git ls-remote origin` on the branch gives the head; `git status --porcelain` in the CR worktree is empty.
- PR CI run 52330276764 at `071b7e3f`: success (`gh pr checks 854`: every PR job passes; integration, acceptance, perf and stress skipped).
- Heavy run 52306897971 at `e1277d26`: success. Reused below as `carried from e1277d2`: the branch was rebased on a moved base since; `git diff e1277d26 071b7e3f` over the CR's 4 `src/` files, `links.ts`, `frontmatter.ts`, `frontmatterEdit.ts` and `frontmatter-schema.acceptance.ts` is empty, and the only change to the acceptance helper (`support.ts`, an optional `written` argument) is not used by this group. Of the completed tests' files, the base changed `textEditing.ts` (other scenarios) and one marker line of `qa210Replays.ts`.
- Way out used (the CR adds these checks): I ran `test/walks/frontmatter.test.js` locally, and broke `src/` for C4. No suite, gate or lint was run by me.
- Files: `verifier/evidence/` (`before-after.md`, `walks-head.txt`, `walks-before.txt`, `breaks.txt`, `pages-tested-accepted.txt`, 5 screenshots).
- Not judged (PR description, per the card): the search of C5, the tables and lists of C11 and C12, the run link and times of C10 and C14.

## Claims

C1 MET (071b7e3). Command: own script `scratch/verifier/counts.py <worktree> 7f437c17 071b7e3f`. Output: base `all-scope paths=184 without tests_req=11 ... without accepts_req=10`, head `without tests_req=0 ... without accepts_req=0` (11 and 10 fewer); frontmatter `paths=11 with tests_req in test/walks=11 with accepts_req=11`.

C2 MET (071b7e3). Command: `okfreq generate-report requirements --html-chunks <scratch> --folder-links --require-diagrams` (exit 0), then `chunkcount.py` over the seven FM use case pages. Output: `paths: 11`, each with `Tested by=1 [test/walks/frontmatter.test.ts]` and `Accepted by=1 [...]` (`pages-tested-accepted.txt`).

C3 MET (071b7e3). Windows, `STUDIO_REQUIRE_CHROMIUM=1`, `node scripts/node-test.mjs walks "out/test/walks/frontmatter.test.js"`: exit 0, `tests 16, pass 16, fail 0, skipped 0` (11 path walks and 5 checks, `walks-head.txt`). Linux: the `visual-3` log of run 52330276764 lists the same 16 as passed (1.1 to 2.7 s each).

C4 MET (071b7e3). Command: `scratch/verifier/breaks.py` on a detached worktree, one temporary break at a time (compile, bundle, the walk alone, file restored; `src after the breaks: clean`). Every one of the 11 path walks turned red, with a failure that names the broken behaviour (`breaks.txt`). The four named files each have at least one: `session/features/frontmatter.ts` (FM-001 S2, FM-004 S2, untrusted), `session/features/links.ts` (FM-004 S1), `core/edits/frontmatterEdit.ts` (FM-006 S1, FM-006 S2, FM-007 S1), `page/features/frontmatterEditor.ts` (FM-001 S2, FM-006 S2).
Note, no effect on the claim: with the schema-order placement of an added field disabled (`addPlacement` not passed), the FM-006 S2 walk stays green, because its document ends on `owner`, so appending gives the same line. A wrong placement and an editor that does not open both turn it red.

C5 MET (071b7e3). `grep -E "postMessage|handlePageMessage|ForTest|controller|manager\.|previewSession|PreviewManager|dispatchEvent|executeCommand|\.evaluate\("` on the walk and the new acceptance file: only `.evaluate(` lines, which read the DOM or set the walk's own `walkMark`, `walkSeen`, `walkStates` on `window`. The same words without `.evaluate(` on the added lines of `git diff 7f437c17 071b7e3f -- test/integration test/walks/frontmatter.test.ts`: no match.

C6 MET (bench 071b7e3; real window carried from e1277d2: heavy run, same product and acceptance files). Own run: `FM-001 S2 on the bench: render 1 before the edit and 1 when the new value appeared, then 2`. Heavy log: `FM-001 S2 in VS Code: render 1 before the edit and 1 when the new value appeared, then 2`. With the 300 ms analysis off (`FRONTMATTER_DEBOUNCE_MS` 600000) the bench walk fails: `the table changed before the document was rendered again`.

C7 MET (071b7e3). Both FM-002 S1 walks, read: the schema is saved, after 1 s the description still reads `What the task delivers.`, then a body edit and it reads `What the task ships.`. `bench.ts:516` passes `nodeSchemaFiles`. Bench passes (C3); a schema cache that is never rechecked turns it red.

C8 MET (bench 071b7e3; real window carried from e1277d2: heavy run). Bench asserts `["valid","pending","valid"]`, `line 2`, and `host.shown` = `evidence/implementation.py` line 1 (zero-based); passes. Heavy log: `FM-004 S1 in VS Code: link states valid, pending, valid; opened .../evidence/implementation.py at line 2`.

C9 MET (071b7e3). Bench: `assert.equal(walk.documentText(), crlf.replace(EDGE_TITLE, ...))` on a CRLF text, passes. Real window (`qa210Replays.ts`, read): the whole text equals `source.replace(...)`, for an LF and a CRLF document; `passed: real-input/field-blur-minimal-diff` in the heavy log (carried from e1277d2: heavy run, see Scope).

C10 MET (carried from e1277d2: heavy run on the branch, see Scope). `gh run view 52306897971 --json jobs`: `acceptance (frontmatter-schema)` success 70 s, `integration (1..3)` success 552, 566, 248 s, `stress (1)`, `stress (2)` success 478, 532 s. Logs: `STEP done` for `fm-001-s1-properties`, `fm-001-s2-changed-value`, `fm-002-s1-nearest-schema`, `fm-002-s2-no-type`; the completed ones: `preview-editing` done (both of its steps), `passed: real-input/readable-link-diagnostics`, `frontmatter-title`, `frontmatter-rename`, `field-blur-minimal-diff`. `ci.yml` differs from base only by the group in the matrix; the 70 s shard fits its 4 minute limit.

C11 MET (diff 071b7e3; captures carried from e1277d2: heavy run, see Scope). `git diff 7f437c17 071b7e3f` of the five files of the completed tests, read: the removed assertion lines are moved to `test/shared/frontmatterDocuments.ts` constants, to a function, or replaced by a stronger whole-text comparison. Heavy log: `PASS real-input screenshot: frontmatter-editing/r02` to `r05` and `r14`; `preview-editing` done.

C12 MET (071b7e3). `counts.py`: base `SwRS=37 scenarios=245 unmarked=63`, head `unmarked=0`, `markers naming an undeclared FM/TRUST-001 scenario: 0`. The marker repairs of section 5 are all in the diff.

C13 MET (071b7e3). `work/check-rebased.log` (first line `check: format passed (1.5 s)`; Driver's note `just check at 071b7e3f: pass`): `requirements-lint passed`, `check-markers passed`, `check-limits passed`, `check: passed`. No baseline, allowlist or ignore file in the diff. `handoff CR-712`: no long gate in chantier.yaml.

C14 MET (071b7e3). PR CI run 52330276764 green; `visual-3` success in 352 s (5m52s), under 540 s.

C15 MET as amended (071b7e3). `git diff 7f437c17 071b7e3f -- requirements/tiers/strs`: empty; no `acceptance_exemption: true`. `src/` holds 4 files, which the letter of C15 excludes: `contentPatch.ts`, `frontmatterEditor.ts`, `linkTooltip.ts`, `contentMorph.ts`, the three product fixes. The owner's rule for the walk series allows them: `3-done/703-strs-walks-workspace/02-answers.md` ("Toujours corriger", "a small fix with a test inside the CR ... reported to the owner, not asked"). The SwRS row changed with the behaviour kept (FM-034 S9, 1 s page wait, matches `blockEditor.ts:604`) falls under "Toujours l'exigence" (`3-done/710-strs-walks-myst/02-answers.md`).

C16 MET (071b7e3). `SwRS-...-FM-003.md:67` reads `The table is generic`; `FM-006.md:97` reads `No schema is looked up; the generic table ...`; no frontmatter SwRS says fields cannot be edited in Restricted Mode; the bench test `an untrusted workspace looks up no schema and keeps the fields editable` passes (C3) and turns red when schema resolution is allowed.

## Product fixes by their real flow

Before is `src/` of `7f437c17` with the head's tests, after is `071b7e3f`, built page in Chromium (`before-after.md`).

- Table patch, then a page reload: MET. Before, FM-001 S2 loses its window mark; after, it passes. Removing only the `contentMorph.swapped` call turns it red. (Two further probes of mine, a body edit after a patch and after link resolution, did not reload on the base either: they prove nothing and are not counted.)
- Focus kept on a frontmatter link across table updates: MET. Before, `after a frontmatter edit, the link has the focus: false`; after, passes. Screenshots `link-after-edit-before.png` / `-after.png`.
- Tooltip of an out-of-view focused link stays open: MET. Before, `the tooltip is still there: 0 !== 1`; after, passes. Screenshots `scrolled-link-before.png` / `-after.png`.
- Escape-closed tooltip stays closed: MET at head (passes; red when the focus restore is removed). Before it fails on the lost focus, not on a tooltip coming back.

## Images

The five screenshots of `verifier/evidence/` were opened: table, link, tooltip and toolbar only; no user name, no home folder. The PR body and diff carry no image.
