# CR-673 investigation (before round 1, base cc2e3a2b = head of PR 790)

Smallest change: in `editEqualityCorpus.ts`, widen `PROSE`, give a prose-less shipped document no edits, add one shared check (3 callers); add `scripts/equality-scope-paths.txt`, a second verdict in `visual-scope.sh`, and wire `equality=` into `ci.yml`; update tests, S5, WORK-015 and texts.
Questions for the user: none.
Risks: R1 shard 4 likely becomes the slowest; R2 revived page cases not yet run; R3 PR 793 (CR-671) rewrites `review-comments.md`; R4 `how-we-test.md` edits change too; R5 CR-669 tests the spec does not name.

## Names against this base

The CR-669 names in the spec are right: job `equality` (shards 1 to 4), `just ci-equality [SHARD]`, `EQUALITY_SHARDS`, `STUDIO_EQUALITY_SHARD`. New since the spec's `ea6babe6`: `checks` also needs `static-unit` and `static-windows-unit` (the "six / five skipped" rule still holds); `test/build/test_equality_job.py` and `equalityJobs.test.ts` exist.

## Measured here (in-memory probe, `prose_probe.js`; nothing built in the worktree)

- Widened pattern tried: `/^[A-Za-z][A-Za-z ,.'\n:;()"-]{50,}$/u`.
- `review-comments.md`: 0 paragraphs today, 10 widened (first, middle, last = parts 2, 52, 63). All 9 edits change the text.
- `how-we-test.md`: 2 today (19, 70), 5 widened; picks become 2, 70, 79. First and last edit other paragraphs than before.
- Neither document is cut into chunks: every shipped edit expects the `full` path, before and after. No picked paragraph is inside a fence.

## Files and entry points

- `test/page/editEqualityCorpus.ts`: `PROSE`, `shippedDocuments()`, export `SHIPPED`. Today no prose means `picks` are `undefined` and the edits are no-ops: return `edits: []`.
  - Factor `shippedDocument(name, source)` so the refusals run on prepared text (evidence 2).
  - Check `(document, cases)`: fails on no case; for a shipped document (`base === undefined`), fails on any of `document.edits` that leaves `textOf` unchanged (after `prepare`). Corpus included-file edits keep the text on purpose.
- `test/page/editEqualityInChromium.test.ts`: call in the document's `test()`, before `runDocument`.
- `test/host-web/editEqualityInChromium.test.ts`: call with `chosen(document)` in `runDocument`, before `launchHost`.
- `test/page/editEqualitySharding.test.ts`: call on `shippedDocuments()`, plus the prepared-text refusals; `@tests_req SwRS-MDOKFSTUDIO-WORK-015#S13`.
- `scripts/visual-scope.sh`: one list reader used twice, both lists read before any stdout; `visual=true` forces `equality=true`; non-PR events print both `true` without reading a list. The list: two documents plus itself.
- `.github/workflows/ci.yml`: `visual-scope` outputs (l.256), `equality.if` (l.500), `checks` env and script (l.1145-1172), comments above `visual-scope`, `equality`, `checks`.
- `justfile`: comments of `ci-visual-scope` ("Stdout is one line") and `ci-equality`; the recipe is unchanged.
- Tests to change: `test_visual_scope.py` (every `stdout ==`, stderr lists, job outputs, `VISUAL` env dict, `_checks`, `RUNS`), `test_equality_job.py:56` (the `if`), `visualScope.test.ts` (the two lists agree). Missing or empty list cases need the script copied to a scratch folder: it reads lists beside itself.
- Requirements: DELIV-035 S5 (also its "equality stage" row, which says "the `if` of the visual jobs", and the verification notes), WORK-015 verification notes, `requirements/tiers/log.md`.
- Texts: AGENTS.md l.109-117, CONTRIBUTING.md l.546 and 578-582, `ci.guidelines.md` rule 13 (l.95-108), `docs/how-we-test.md` (l.41, 56, 177-182, 391-410), `test-levels.svg` (desc, l.81-82), header of `visual-scope-paths.txt`.
- Derived values to search: "six" skipped jobs, "one line" on stdout, the shard figures "349, 280, 257 and 303 s" above `EQUALITY_SHARDS` (stale already: run 51473419657 sums are 329, 310, 274, 337).

## Risks

### R1 Shard 4 likely becomes the slowest

Widening moves no document by itself: shards are lists of names and no document is added. It adds Studio time to shard 4. Base run 51473419657 job times: shard 1 413 s, 2 379 s, 3 356 s, 4 402 s. Nine Studio cases at the 4.3 s each of `how-we-test.md` give about 40 s more (estimate), so shard 4 near 440 s and first by about 30 s. A move is therefore likely under spec section 3: one reference document (about 30 s Studio), for example `references: table of contents marker`, from shard 4 to shard 3. One run only; runs vary by more than 30 s, so decide on the pushed head's figures. A move or new comment figures mean a second push and CI run. The 14 minute limit is far.

### R2 Revived page cases not yet run

The nine page cases of `review-comments.md` and the new first and last cases of `how-we-test.md` have never run. A real difference triggers Decision of the Chief of Staff 2 (hand back). Run shard 4 early. The Studio ones are to-dos, so a failure there is silent: read their output, and their time (a case that waits for a timeout would inflate R1).

### R3 PR 793 (CR-671) rewrites `review-comments.md`

It adds about two dozen lines in the section on document changes; it is not in this base. After whichever lands second, the picked paragraphs can differ: rerun shard 4 on the rebased head.

### R4 `how-we-test.md` is edited by this change

Spec section 4 edits a corpus document, which can change what is picked. Edit the texts before the final `just ci-equality 4`. Evidence 8 "same cases as before" holds for case names, not for the edited paragraphs (see Measured); say so in the pull request.

### R5 CR-669 tests the spec does not name

`test_equality_job.py` asserts the old `if` of `equality`. It runs in `just release-tests`. In the equality-only case `visual` is skipped, so the apt cache is only restored from earlier runs: slower at worst.

## Evidence plan

Kind: tests and CI scope. Nothing to see: no screenshot or clip; evidence is command output and CI figures. Redact home-folder paths in saved logs.

Setup first: the worktree has no `node_modules`, `.venv` or `out`. Run `just dev` in it (Git's `sh`, `bash`, `cygpath` on PATH; it installs npm packages, Python groups, security environments, gitleaks, Playwright Chromium).

1. Gap caught: add the check and its test with the base `PROSE`, then `npm run compile` and `node scripts/node-test.mjs unit out/test/page/editEqualitySharding.test.js`: save the failure naming `review-comments.md`. Widen, rerun: pass.
2. Refusals on prepared text: same command.
3. Lists agree: `node scripts/node-test.mjs unit out/test/build/visualScope.test.js`.
4. Verdicts and gate (evidence 4 and 5): `just release-tests`.
5. Real run: `just ci-equality 4`, in the background with a bounded wait (CR-669's local shard 4 Studio tests alone summed about 390 s, so it can pass the 10 minute foreground limit). Count 9 page and 9 Studio cases for `review-comments.md` in `out/reports/equality/tests-equality.xml`.
6. `just requirements-update`, `just requirements-lint`, `just check` on the rebased head.
7. CI at the pushed head: all four shards green, durations beside the "before" of R1 (reports of the base run are in `work/investigator/ci-51473419657/`).

Cannot be shown: "equality alone" on the real CI (this PR changes `test/page/`, so the whole visual stage runs). Tests 4 prove it; the PR says so.
