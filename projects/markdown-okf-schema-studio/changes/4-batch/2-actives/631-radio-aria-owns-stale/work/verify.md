Head: 17f83ec077ad82394994e508736889b119a80ada

# CR-631 verification (full pass, with the PR description check)

Judged at 17f83ec (`git rev-parse HEAD` in the worktree; `git status --short` empty). Evidence folder: `work/verifier/evidence/`
(paths sanitised: home folder `<home>`, login `<user>`). No image captured or judged. The red runs were made on a scratch copy
(`git archive HEAD` plus a junction on the worktree's node_modules, since removed) with `src/page/modules/contentMorph.ts`
replaced; the CR worktree source was never edited (only its ignored `out/` was rebuilt by `tsc` and `npm run bundle`).

## 1. Page fix in a real Chromium, red without the fix, green with it (17f83ec)

- `STUDIO_REQUIRE_CHROMIUM=1 node --import ./scripts/register-myst-patches.mjs --test out/test/page/contentPatchDeltaInChromium.test.js`
  at the worktree after `npx tsc -p .`: 9 tests, pass 9, fail 0, skipped 0 (`evidence/green-chromium-head.txt`). The two new
  tests ("a radio group keeps naming its options when a line is added above it and then removed" = sequence A,
  "a radio group a patch carries again after a line was added above it names the ids of its new lines" = sequence B) are among them.
- Test code read (`git diff base...HEAD -- test/page/contentPatchDeltaInChromium.test.ts`): `patchesOneAfterTheOther` asserts, per patch,
  that a delta exists, where the group is (`delta.replaceHtml.includes('role="radiogroup"')` equals the expected `carried[at-1]`, and for the
  kept case `suffixElements > 0 && suffixLineDelta !== 0`), then after each patch `aria-owns` equals the option ids, the radios equal those of a
  fresh load, and the content equals the fresh load. A is `[false,false]` (group kept both times), B is `[false,true]` (second delta carries the
  group, with a change to another block of its chunk). `applyPatch` now reads the last `previewReady` and sends `revision + 1`.
- RED, base `contentMorph.ts` (from `chantier/batch-15/cr-619-edit-mode-and-diagrams-cost-what-is-near`, tests of head, scratch copy):
  `evidence/red-chromium-base-contentMorph.txt`: pass 7, fail 2; sequence A and B both fail "after patch 1, aria-owns names the ids of the
  options" (actual `myst-radio-812 myst-radio-813`, expected `myst-radio-814 myst-radio-815`).
- RED, point 1 only (head's file minus the one line `shiftRecordedKey(recorded, delta.suffixLineDelta);`): `evidence/red-chromium-point1-only.txt`:
  sequence A passes, sequence B fails at "after patch 2, the radios are those of a load" (actual `myst-radio-814 myst-radio-815`, expected
  `myst-radio-812 myst-radio-813`). So B is not stopped at its first check, as the spec required.

## 2. Unit tests, `test/page/modules/contentMorph.test.ts` (17f83ec)

- At head: `node --import ./scripts/register-myst-patches.mjs --test out/test/page/modules/contentMorph.test.js`: pass 23, fail 0, skipped 0
  (`evidence/green-unit-head.txt`).
- RED, base file: `evidence/red-unit-base.txt`: pass 16, fail 7. Fails: path 1 ("a kept radio group names the ids of its options after a line is
  added above it, then removed"), and for the mixed list, the radio-only list and the tab set, both "a patch that carries it at its first lines
  after a line was added gives the page a load gives" (path 2) and "... at its new lines ... keeps its node" (key updated, same node kept).
- RED, point 1 only: `evidence/red-unit-point1-only.txt`: path 1 test passes; the six path 2 and key tests fail (ids and `aria-owns` of the
  mixed list stay at `myst-radio-7 myst-radio-8` where a load gives `6 7`; `the node is kept` actual false, expected true).
- A control test "a block with no identifier made from a line keeps its key when it moves" passes in all three runs.

## 3. Edit equality (17f83ec)

- `grep -rn "RADIO_SHIFT\|withKnownDivergences\|knownDivergence" src test scripts docs requirements .agents`: no match. The diff removes the
  field, `RADIO_SHIFT`, `withKnownDivergences`, its use on the `blocks` document and both reads (page and host-web test files).
- `npm run bundle` then `STUDIO_REQUIRE_CHROMIUM=1 npm run test:equality` (`evidence/equality-head.txt`, 16 min): tests 356, pass 332, fail 0,
  cancelled 0, skipped 0, todo 24. "an edited page is the loaded page: blocks": 71 pass lines, no `⚠`. "an edited Studio is the loaded Studio:
  blocks": insert a line, delete a line, split a paragraph, join a paragraph, remove a heading, add and remove a table of contents marker
  (middle) now `✔` without a to-do mark. The 24 to-dos left are the other marks the spec keeps (frontmatter change, `eq` role, shipped
  documents), all named "(found by CR 614 lot 0)". Not a single-case run: the whole equality suite, the one the spec's Evidence section names.

## 4. CI wiring (17f83ec)

- `package.json` `test:breakout` contains `out/test/page/contentPatchDeltaInChromium.test.js`, placed after `standaloneThemeInChromium` and before the
  host-web files (diff). `test/build/test_workflows.py` adds `"contentPatchDeltaInChromium"` at the same place; `uv run pytest
  test/build/test_workflows.py -k table_breakout_width -q`: 5 passed.
- `work/ci-visual.log` (run 49976162953, `gh run view` headSha 17f83ec077ad82394994e508736889b119a80ada, conclusion success): line 1597
  shows the `test:breakout` command with the file; lines 1743 and 1744 show both radio tests `✔` ran (not skipped); the same lines are in
  `evidence/ci-visual-contentPatchDelta-17f83ec.txt`, which gives the job duration before (302f26ba, run 49966865891) 5m40s and after 5m24s.
- `gh pr checks 725` at head: embed, security, static, static-windows, viewer-graph, visual (5m24s), visual-2 (12m35s), visual-3 (11m24s),
  visual-4 (15m29s), visual-scope, report, checks pass; heavy jobs skipping by design. (visual-4 at 15m29s is not the `visual` job whose 15 minute
  limit the spec cites.) `just check` and `just preflight` are the Driver's and CI's; cited from the check list, not rerun.

## 5. Requirement, markers, log, changelog (17f83ec)

- `SwRS-MDOKFSTUDIO-MDEXT-005`: frontmatter scenario `S4` "A patched page keeps the group's identifiers right"; body `### Scenario S4 (boundary): ...`
  after S3 with the GIVEN/WHEN/THEN of the spec; SHALL sentence untouched; `implemented_in_files` gains `attributeShift.ts` and `contentMorph.ts`,
  `tested_in_files` gains the two test files; "Verification notes" names the two new tests (diff).
- Markers: `@implements_req SwRS-MDOKFSTUDIO-MDEXT-005` at `shiftRecordedKey` (contentMorph.ts:250), `shiftSubtreePositions` (:265) and
  `shiftIdentifierList` (attributeShift.ts:38); `@tests_req SwRS-MDOKFSTUDIO-MDEXT-005#S4` at four unit tests (contentMorph.test.ts:610, 629, 643,
  659) and both Chromium tests (contentPatchDeltaInChromium.test.ts:203, 209).
- `just requirements-lint` at head: exit 0, "709 requirements, 0 errors, 34 warnings", all 104 StRS and 727 SwRS citations valid, none of the
  warnings on MDEXT-005 (`evidence/requirements-lint.txt`).
- `requirements/tiers/log.md`: dated entry `## 2026-12-17` "CR-631: a patched page keeps the identifiers of a radio group right; 1 scenario added".
- `CHANGELOG.md`: exactly one added line, `- fix: ... (CR-631 radio-aria-owns-stale, PR #725)`, under "Unreleased" (`grep -c "PR #725"` = 1).
- Code reads against the spec's conditions: the key is made from the stored host text (`Recorded.source`, set by `recordedOf` only when the text holds
  `myst-tab` or `myst-radio-`), never from the live block; it is renumbered with `shiftAttributes` (same attribute list as `IDENTIFIER_ATTRIBUTES`,
  which `shiftSubtreePositions` now iterates, adding `aria-owns`); text such as "myst-radio-5" outside a tag is covered by the unit test "text says
  myst-radio-5 and myst-tab-5-0" in the mixed list; a block with no such identifier keeps its key (`shiftRecordedKey` returns early).

## 6. PR description (`gh pr view 725 --json title,body,headRefOid,isDraft`, head 17f83ec077ad82394994e508736889b119a80ada, draft)

Judged only the claims; the box `Local gates: provisional` is left to the Driver's closing.
- Renders: headings, bullet lists, a fenced mermaid block (valid sequenceDiagram), no empty or "None" section, no STALE mark, no image.
- Matches the diff: aria-owns in the renumbering from the shared list; the recorded source text only for tab/radio identifiers, renumbered and
  re-hashed; `shiftIdentifierList` exported from attributeShift.ts; tests, `test:breakout`, `test_workflows.py` (reason "the suite gains a file"
  given), equality to-dos removed, S4 with markers. Nothing delivered left unmentioned that a reader needs (changelog, log entry and `just
  requirements-update` fall under the Test plan lines).
- Facts have proof here: tests fail on the previous code (sections 1, 2); the visual job runs the file (section 4); Blast radius "no visual change" and
  "a block without such identifiers keeps its key" match the code read.
- Known gaps: "a comment change still does not tell the page's records ... a separate change request will cover the other" is backed by the filed
  inbox item `changes/1-inbox/stale-record-after-comment-change`; the spec's question to the Chief of Staff is thereby carried, not invented.
- Review box unchecked, no claim of an approved pass. No `issue:` ticket in the CR facts.

Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code)" -> "- [x] New or changed tests (they fail on the previous code)"
Wording: Test plan: "- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`" -> "- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`"
Wording: Test plan: "- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`" -> "- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green" (at 17f83ec, all non-skipped checks pass)

## Long gate

The facts list "long gate passed" as unchecked with none defined in chantier.yaml ("ask the steering session"); I did not run a gate and
claim nothing about it.

## Background tasks

The equality run (host background task bcr66zz7z) ended, exit 0, before this verdict. No probe app or server was started. The scratch copy
(junction removed with `rmdir`, then the folder) is gone from `work/scratch`.
