# CR-581 verification

Head: 6c926a7ae634592806c43df391c7782733d7c17c

Claims are judged at `6c926a7` unless a line says `carried from`. Commands run in the CR worktree. Previous judgment: VERIFIED at `5dea2a7`, carried by `ship` to `a080744`. Built from clean: ignored `out/` and `dist/` removed, then `npm run compile` (exit 0) and `npm run bundle` (exit 0).

## The move 5dea2a7..6c926a7 (rebase after CR-579 merged, then restack on CR-582)

- `git range-diff 5e18bc12..5dea2a76 6a9102d5..6c926a7a`: commits 2 to 4 `=`; commit 1 differs only in the context of `CHANGELOG.md` (CR-582's line now above). Same result from `6a5e2928..a0807443`.
- `git diff --stat 5e18bc12 6a9102d5` (what the base brought): `CHANGELOG.md`, `requirements/` (log, BLOCK-014, MYST-013, CORE-012), `mystBoxLines.ts`, `mystContextTags.ts` and two of their tests. No file of the CR's source or tests.
- `git diff 6a9102d5 HEAD -- CHANGELOG.md requirements/tiers/log.md`: one CR-581 entry in each, blank lines in place.

## Judged again at 6c926a7 (the base's render change can reach these)

### A pending link keeps today's look (F1, description "Impacts: no visual change"): MET

- Command: `node --import ./scripts/register-myst-patches.mjs out/test/visual/renderFixtures.js`, then `uv run --no-sync --group docs python test/visual/capture.py --scenario frontmatter-schema/v03-links-loading-dark-900`; pixel difference (PIL) with `verifier/evidence/pending-link-before-b7efd4fe.png`.
- Output: `passed: frontmatter-schema/v03-links-loading-dark-900`; `diff px 0 box None`. Image opened: `verifier/evidence/pending-link-after-6c926a7.png`, no username or home folder.

### Tests of the CR, the look test included: MET

- Command: `node scripts/node-test.mjs t` on `pendingLinkLookInChromium`, `propertiesTable`, `linkFiles.memory`, `links`, `linkEnrichment`, `diagReq.links.requirements`, `runtimeFrontmatterFields` (built `.test.js`).
- Output: tests 114, pass 114, fail 0, skipped 0.

### P1. A real pointer click on a pending link opens its target, in a real VS Code window: MET

- Command: `STUDIO_REAL_INPUT_SCENARIO=pending-link-click`, `node out/test/integration/run-tests.js --trusted-only` (Windows; no other app-window test running).
- Output: `passed: real-input/pending-link-click (2037 ms)`, exit 0. Log: `scratch/pending-link-click-6c926a7.log`.

### P2. A Studio tab hidden then shown ends with the link valid: MET

- Command: the same with `pending-link-hide-show`.
- Output: `passed: real-input/pending-link-hide-show (1856 ms)`, exit 0.

### P5. Requirements lint, ids do not collide, no merge commit: MET

- Commands: `just requirements-lint`; `just requirements-ids-check origin/chantier/batch-13/cr-582-...` and `origin/main`; `just check-no-merge-commits`.
- Output: lint passed (last step: 99 StRS diagrams parse); `passed (0 ids added, 29 refs compared)` twice; `passed (6 commits since origin/main, no merge commit)`.

### P6. CI at the head (read on the forge): MET

- `gh pr checks 661`, `gh run view 48423467941` (pull_request, attempt 1, head `6c926a7`): success: `static`, `static-windows`, `security`, `visual-scope`, `viewer-graph`, `visual`, `visual-2`, `visual-3`, `visual-4`, `report`, `checks`. Skipped: `integration`, `acceptance`, `perf`, `stress`, release jobs.
- `gh run view 48423467941 --log`: 35 distinct `passed: frontmatter-schema/...` lines, 0 `failed:`.
- `gh pr view 661`: head `6c926a7`, base CR-582's branch, draft, MERGEABLE, CLEAN.

## Carried

- F3, SwRS-MDOKFSTUDIO-FMSCHEMA-063 reads as delivered. carried from 5dea2a7: the CR's requirement files are unchanged by the range-diff.
- F4, the four autonomous decisions are listed. carried from 5dea2a7: that section of the posted body is unchanged.
- The look test fails without the style change. carried from 5dea2a7: test and styles unchanged.
- The look in the other theme modes and the forced-colours gap (probe). carried from 5dea2a7: styles and table markup unchanged, and the base touched neither.
- P3, tests of Evidence 1 to 5 fail on the base without the fix (98 pass, 14 fail). carried from cd73e25: `src/session`, `src/core/frontmatter` and those tests are unchanged, and the base brought no file they exercise for these behaviours.
- P4, failed resolution and changed results. carried from cd73e25: as P3 (the tests pass again above).

## Posted description (PR 661, at `6c926a7`)

- Command: `gh pr view 661 --json body`; `gh api repos/gsemet/markdown-okf-schema-studio/pulls/661 -H "Accept: application/vnd.github.html+json" --jq .body_html`. Output: sections render as headings, the mermaid block is there, no image.
- "stacked on #663 and merges after it": `gh pr view 663` is `OPEN`, head `6a9102d5`, which is this pull request's base.
- "Review (approved at 6c926a7)": `$CHANTIER log CR-581`: `move a080744..6c926a7 (restack) inspector approved at 6c926a7`.
- "`just check` pass": the Driver's note, before first push at `5dea2a7`; the CR's patch is unchanged since, and CI `static` and `static-windows` pass at `6c926a7`.
- "visual capture frontmatter-schema 35 scenarios pass": P6. "two real-window integration scenarios pass": P1, P2.
- "CI green" is unchecked: the heavy run is not done. "The full real-window CI run has not run on this commit": true now, `gh run view 48424529119` is `queued`.
- Known gap "look test skipped in CI": `grep -n pendingLinkLook package.json` gives nothing (not in `test:breakout`). The skip in the static jobs: carried from 5dea2a7 (no workflow or test change).
- Summary, Deliverables, Changes, Blast radius: carried from 5dea2a7: the patch they describe is unchanged.

Wording: Test plan: "Local gates: `just check` pass," -> "Local gates: `just check` pass at 5dea2a7 (carried: patch unchanged, CI static jobs pass at 6c926a7),"

## What is not proven (no failed claim)

- The heavy run at `6c926a7` (48424529119) is queued: integration, acceptance, perf and stress in a real VS Code on Linux are unproven at this head. The release gate, a green heavy run, is not met yet.
- The pending link's colour is proven in Chromium, not in a real VS Code window.
- CI does not run the main look test (see Known gaps in the description).

## Gate

`$CHANTIER handoff CR-581`: "long gate passed ... none in chantier.yaml"; no long gate log to cite.

VERIFIED
