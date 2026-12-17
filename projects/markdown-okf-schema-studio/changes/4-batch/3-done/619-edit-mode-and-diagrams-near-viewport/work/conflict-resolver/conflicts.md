# Restack of CR-619 onto chantier/batch-15/cr-630-rewrite-requirement-texts-part-3b-review (97045517)

`git rebase --onto <cr-630 head> origin/main`; commits 8233f4cd, 6eafad8e, 4b7f9274 replayed as 34ca30d5, fb95fafd, 2b06277e.

## Commit 8233f4cd (perf: build edit handles near the view)
- SwRS-EDIT-134/135/136 (add/add): CR-630's three SwRS (rule click, outside change, list item handle) keep their ids and text (the CR-630 side). CR-619's three SwRS are added as 138/139/140, byte for byte the content of 6eafad8e (the renumbering CR-619 already had planned after the CR-630 ones). Both intents kept.
- StRS-EDIT-007 (derived_by list and Links list): CR-630's 136 kept, CR-619's added as 138, 139, 140, in numeric order.
- SwRS-EDIT-020: CR-630's reworded form ("Markdown OKF Studio SHALL ...", Related requirements moved after the verification notes) kept; CR-619's "near the viewport, and of every block once the first Tab has built them" worked into the description and the normative sentence; its Related line added at the end of CR-630's Related list as SwRS-EDIT-138.
- swrs/editing/index.md: CR-630's lines kept, the three CR-619 lines (138 to 140) appended.
- Auto-merged without conflict: CHANGELOG, requirements/tiers/log.md, src and test files.

## Commit 6eafad8e (number the edit handle requirements after the others)
- Git paired the 134-136 -> 138-140 renames with CR-630's files (rename collision) and deleted CR-630's 134-136: restored from HEAD. 138-140 already held the final content.
- StRS-EDIT-007, SwRS-EDIT-020, index.md: already at the final state from the first commit: took the HEAD (resolved) version. The marker renames in src/test (6 files) and log.md applied as in the original commit.

## Commit 4b7f9274: no conflict.

## After the rebase (not committed: I may not commit)
- `okfreq lint` rewrote the index line of SwRS-EDIT-020 (its description changed): staged in `requirements/tiers/swrs/editing/index.md`.
- `requirements/tiers/log.md`: the CR-619 section followed CR-630's last bullet without a blank line (the two sections merged); one blank line added before `### CR-619` (unstaged). Needed by test_requirements_log.
- CR-619's three new SwRS keep the pre-rewrite wording ("the page SHALL"), not CR-630's "Markdown OKF Studio SHALL" form: left to the Driver or the Inspector if wanted.

## Fast gate
Command as run: `just check` in the worktree (logs in work/scratch/check.log and check2.log), after the two uncommitted fixes above.
- First run: requirements-lint and release-tests failed on log.md (`line 45: a heading needs exactly one blank line before it`): fixed as above.
- Second run: every step passed (format, check-limits, check-exports, check-markers, embed-api-check, check-browser, clip-kit-test, compile, contracts, check-boundaries, release-tests, requirements-lint, security) except `unit`: 1 fail of 7440, `a final save with a real change in a CR LF file keeps every other byte and the CR LF` (test/host/editLineEndings.test.ts, patch count 0 instead of 1). Re-run alone with `node scripts/node-test.mjs unit out/test/host/editLineEndings.test.js`: 10 of 10 pass. Not reproduced alone, so I take it as a load flake of the parallel run; the file is untouched by CR-619 and CR-630. The wrapper `just check` was cut by my own `timeout 900` after unit had already failed, so no later step is unrun.
- Not run: CI jobs, visual, integration, perf.
