Head: 76c8ac94583e5c15829303aed0d1ec077a0d1ade

# CR-573 verification at the pushed head of PR #650

Base: `970f3d095e33c922781f6c21a3e189aa9eb41a96` (origin/main; the head contains origin/main, `git merge-base --is-ancestor origin/main HEAD` true).
Logs are in `verifier/` (paths made anonymous: `<home>`, `<user>`).

## 1. Unit tests: pass at head, fail on base (judged at d2d83472)

- Head: `npx tsc -p .` then `node scripts/node-test.mjs unit out/test/page/widthModeScenarios.test.js out/test/page/runtimePageControls.test.js`
  -> exit 0, `ℹ tests 64 / pass 64 / fail 0`; the ten `S10:` tests and `T10b: a wide block nested in a container is not measured` pass (`verifier/head-unit.txt`).
- Base (my own detached worktree at `970f3d09`, the head's two test files, `imageParagraphBreakout.test.ts`, `pngFixture.ts` and `widthVerdictsInChromium.test.ts` copied in, same command)
  -> exit 1, `tests 64 / pass 58 / fail 6` (`verifier/base-unit.txt`). Failing on base:
  - `S10: a paragraph holding only a linked image of 900 px is marked wide` (linked image; `null !== ''`: not marked)
  - `S10: a paragraph of a 400 px image then a 900 px image widens to the widest, not the first` (wide second image)
  - `S10: a paragraph of two linked images, 400 px and 900 px, is marked wide` (two linked images)
  - also `an image sized in a percentage adds nothing`, `the author's pixel width ... replaces its intrinsic width`, `a paragraph holding a 3000 px image is capped`.
  The other four S10 rows (all-relative, 1 px gain, hidden image, image in a `span`) and the S9 nested row pass on base too, as expected: they guard what must not change.
- The worktree and its `node_modules` junction were removed after use (junction first, `node_modules` of the CR worktree still has 539 entries).

## 2. Real Chromium tests: pass at head (judged at d2d83472)

`STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs breakout out/test/page/imageParagraphBreakout.test.js out/test/page/widthVerdictsInChromium.test.js out/test/page/codeBlockBreakout.test.js`
-> exit 0, `tests 9 / pass 9 / fail 0 / skipped 0` (`verifier/head-chromium.txt`), including
`Auto widens a linked image and a paragraph of several images to its widest image, in a real browser`
(diagnostic: `column 644, available 1168, paragraphs linked 1000, pair-narrow 1000, links-narrow 1000, huge-narrow 1168`),
`Auto measures an image paragraph again when its second image changes to a wider one` and the six code block tests.
On base (same two new files copied in): `tests 3 / pass 1 / fail 2`; `linked is marked wide` and `the paragraph is measured again and widens to its second image` fail (`verifier/base-chromium.txt`).

## 3. Requirements: pass at head (judged at d2d83472)

- `uv run --no-sync --group requirements okfreq validate requirements --check-links --project-root .` -> exit 0, `1259 requirements, 0 errors, 41 warnings` (41 W2 broken-link warnings, none in `LAYOUT-023`, none in a file the CR touches).
- `okfreq lint requirements --check --check-links --project-root .` -> exit 0, `0 indexes would change`, `0 requirement OKF projections would change`.
- `okfreq update-coverage requirements --check` -> exit 0, `0 files would change`.
- `scripts/requirements_log.py --check requirements/tiers/log.md` -> `requirements-log: passed`; `scripts/check_main_paths.py requirements` -> `99 StRS checked, 658 SwRS citations, all valid`; `npm run check:markers` -> `13 companion file(s), 487 in-force SwRS marked`.
- `git diff origin/main...HEAD -- requirements`: LAYOUT-023 has scenario `S10` (front matter and `### Scenario S10 (nominal): Image paragraphs`, all eleven rows of the spec), the first Known issue ("A linked image alone ... first image's sizes") is removed, S9 has the linked-image row, `tested_in_files` lists `test/page/imageParagraphBreakout.test.ts` (and already `widthModeScenarios`, `widthVerdictsInChromium`, `runtimePageControls`); `@tests_req SwRS-MDOKFSTUDIO-LAYOUT-023#S10` is in the three files (10, 1 and 1 markers), `#S9` on the nested test; a dated entry is in `requirements/tiers/log.md`; `@implements_req` on `imagesOf` and `wrapperOf`.

## 4. Before and after screenshots (before: `970f3d09`, after: `d2d83472`)

`verifier/evidence/before-auto-base-970f3d09.png`, `verifier/evidence/after-auto-head-d2d83472.png`, described in `verifier/evidence/before-after.md`.
Probe `verifier/capture.mjs` (real renderer, runtime and stylesheet of each worktree, Chromium, 1200 px pane, Auto, column 644):
- before: both paragraphs `wide:false`, width 644.
- after: both paragraphs `wide:true`, `--sphinx-preview-breakout: 356px`, width 1000 (the widest image, 1000 px).
I opened both images: they show a striped orange, blue and green picture on a white page, headings and sentences of the probe page only; no username, no home folder, no path.

## 5. The PR description (judged at d2d83472; posted body equals `work/pr-body.md` up to a trailing newline)

- Summary, Deliverables table, Changes, Blast radius and Test plan are consistent with the code and the specification (the table uses the S10 values: 700 px column, 1000 px pane).
- Impacts still reads "Before and after screenshots ...: to be added once verified." Replace that line with the two captures above, uploaded the way the project does (see `help pr-images`; they pass the look), for example:

  > In Auto (1200 px pane, 644 px column), a page with a linked 1000 px image and a paragraph of a 300 px then a 1000 px image:
  > before (`before-auto-base-970f3d09.png`): both paragraphs stay at the column width, the wide images are squeezed to 644 px;
  > after (`after-auto-head-d2d83472.png`): both paragraphs break out to 1000 px (breakout 356 px), each image keeps its ratio, the narrow one stays on its own line, and the text stays in the column.
  > Margin and Full width modes, tables, code blocks and diagrams do not change.

  Say that the screenshots use a 1200 px pane, so their breakout (356 px) differs from the 200 px of the Deliverables table (1000 px pane).
- The Test plan boxes are the Driver's to tick, as the brief says.
- The Tests evidence the spec asks to quote (the failing rows on base): not in the body today; add the three failing S10 test names of section 1 to "Changes > Tests" or the Test plan.

## Not mine

- Gate: no long gate is named in `chantier.yaml` for this project (`handoff CR-573` shows the gate line unticked, "ask the steering session"); I ran none. `before first push at 9dee59b: just check: pass` (`work/check-9dee59b2.log`, last lines `check: total wall time 232.1 s`, `check: passed`) is cited, not rerun. `just preflight` is the Driver's.
- Forge check list at d2d83472 (`gh pr checks 650`): static, static-windows, security, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope, report, checks pass; integration, acceptance, perf, stress, toc-loop, gallery, pages, release, release-check, tag-release skipping by design on a PR. `mergeStateStatus` CLEAN, PR is a draft.
- No background task or server started; no port to check.


## 6. Short description pass on the posted body (judged at d2d83472)

Command: `gh pr view 650 --repo gsemet/markdown-okf-schema-studio --json body,headRefOid` -> `headRefOid` d2d83472c4986dba8cdc09ee5599a84687b5ee8e.
This supersedes the Impacts remark of section 5: the posted body now has Summary, Deliverables (table and flowchart), Changes, Impacts (two screenshots), Blast radius, Test plan and a last "Internal references" section.
- Template headings all present and in order; Deliverables and Impacts are filled (no template comment left).
- Internal ids: only `CR-573 auto-width-images` in the last section; no CR, round, scenario (S10) or planning path in the body text. `LAYOUT-023` is a requirement of this repository, defined on first use.
- Claims against this file: 6 of 64 unit tests fail on base (section 1), 2 of 3 real-browser tests fail on base (section 2), 64 unit and 9 real-browser tests at d2d83472 (sections 1, 2), `just check` at 9dee59b2 15 steps pass (`work/check-9dee59b2.log`: 15 `check: <step> passed (` lines, `check: passed`), Deliverables values from S10 (700/1000 px), screenshots 1200 px pane, 356 px breakout (section 4), CI list (section 5 "Not mine").
- Images: both raw.githubusercontent.com URLs return HTTP 200 `image/png` (65251 and 40158 bytes); I opened both: striped orange, blue and green pictures on a white page, probe page text only, no username, no home folder.
- Non-blocking: the body does not end with the Claude Code attribution line the guideline mentions after "Internal references".

## 7. Restack to 7449e854 (old head d2d83472, new base 458cdc39 = CR-570 head)

Judged at 7449e85416867f0fe1a93239c76875d0ea0bb43d.
- `git range-diff 970f3d09..d2d8347 458cdc39..7449e85`: commit 1 differs only by the context of `requirements/tiers/log.md` (CR-570 entry now above), commit 2 `=`.
- `git diff d2d8347 HEAD --name-only -- src` -> empty. `git diff d2d8347 HEAD --stat`: only `requirements/tiers/log.md`, `SwRS-MDOKFSTUDIO-REVIEW-227.md`, `test/core/render/commentMarkers.test.ts`, `test/page/commentHighlightBlocksInChromium.test.ts` (the base's CR-570 files, none run by sections 1 and 2).
- Section 1 (unit) and 2 (Chromium): carried from d2d8347: no src or CR test file moved, the base brought only comment-highlight tests and requirements.
- Section 4 screenshots, section 5/6 description: carried from d2d8347 (code unchanged).
- Section 3 (requirements) judged again at 7449e85:
  - `okfreq validate requirements --check-links --project-root .` -> exit 0, `1259 requirements, 0 errors, 41 warnings` (pass).
  - `okfreq lint requirements --check --check-links --project-root .` -> `0 indexes would change`, `0 requirement OKF projections would change` (pass).
  - `uv run --no-sync python scripts/requirements_log.py --check requirements/tiers/log.md` -> **`requirements-log: line 11: a heading needs exactly one blank line before it; run just requirements-update` / `requirements-log: FAILED`** (FAIL).
    `git show 458cdc39:requirements/tiers/log.md` through the same command -> `requirements-log: passed`: the base is green, the red is this CR's. `git diff 458cdc39 HEAD -- requirements/tiers/log.md` shows the `### CR-573: ...` heading added directly after the CR-570 `- Verified:` line, with no blank line (the blank line that stood before `## 2026-12-08` in the old head went missing at the restack).
  - CI at 7449e85 (`gh run view 48293759509 --json headSha` -> 7449e854...): `gh pr checks 650`: `static` fail, `static-windows` fail, `checks` fail; log of `static`: `check: release-tests FAILED`, `test/build/test_requirements_log.py::test_the_shipped_log_passes_the_check_and_is_not_written - AssertionError: requirements-log: line 11: a heading needs exactly one blank line before it`. security, viewer-graph, visual 1-4, report pass.
  - Fix for the Coder: add one blank line before `### CR-573:` in `requirements/tiers/log.md` (or `just requirements-update`), then `just check`.

Result at 7449e854: `just check` (requirements-lint and release-tests) is red because of the log.md line; the rest of the claims hold.


## 8. Fix at 76c8ac94583e5c15829303aed0d1ec077a0d1ade (blank line before `### CR-573:`; the code commit is now 4a891c27 on the CR-570 base 458cdc39)

Judged at 76c8ac94583e5c15829303aed0d1ec077a0d1ade.
- Rebase changed nothing the CR touches: `git diff --name-only chantier/batch-13/cr-570-...(base) HEAD` lists CHANGELOG.md, LAYOUT-023.md, layout-width/index.md, `src/page/modules/widthMode.ts`, five test files (and `requirements/tiers/log.md`); `git diff d2d8347 HEAD -- <those files except log.md>` -> 0 bytes. `git diff d2d8347 HEAD -- requirements/tiers/log.md` is only the CR-570 entry (base's) added above CR-573's; the CR's own log diff against its base is the CR-573 entry with its blank line.
- Screenshots (section 4), description (sections 5, 6): carried from d2d8347: rebase onto CR-570 changed no file the CR touches (the 0-byte diff above).
- Unit at head: `npx tsc -p .` (exit 0), `node scripts/node-test.mjs unit out/test/page/widthModeScenarios.test.js out/test/page/runtimePageControls.test.js` -> exit 0, `tests 64 / pass 64 / fail 0 / skipped 0` (`verifier/head-unit-76c8ac94.txt`). Base-side failures (6 of 64, section 1) carried from d2d8347: same test and source files.
- Chromium at head: `STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs breakout out/test/page/imageParagraphBreakout.test.js out/test/page/widthVerdictsInChromium.test.js out/test/page/codeBlockBreakout.test.js` -> exit 0, `tests 9 / pass 9 / fail 0 / skipped 0` (`verifier/head-chromium-76c8ac94.txt`).
- Log blank line: `awk 'prev!="" && /^### /{print NR} {prev=$0}' requirements/tiers/log.md` -> no output (every `### ` has a blank line before it); `uv run --no-sync python scripts/requirements_log.py --check requirements/tiers/log.md` -> `requirements-log: passed` (was FAILED at 7449e85). `okfreq lint requirements --check --check-links --project-root .` -> `0 indexes would change`, `0 requirement OKF projections would change`.
- Forge at the head: `gh pr view 650 --json headRefOid` -> 76c8ac94583e5c15829303aed0d1ec077a0d1ade; the run at that SHA is `success`; `gh pr checks 650`: static, static-windows, security, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope, report, checks pass; integration, acceptance, perf, stress, gallery, pages, release, release-check, tag-release, toc-loop skipping by design on a PR.
- Driver's pre-push `just check` at 76c8ac94: pass (`work/check-r4.log`, first line `check: format passed (0.9 s)`, last lines `check: total wall time 280.1 s`, `check: passed`); cited, not rerun. `handoff CR-573` shows head 76c8ac9, no long gate named in the project (none run by me).
- No background task or server started; the new logs hold no home folder or username (grep count 0).

VERIFIED
