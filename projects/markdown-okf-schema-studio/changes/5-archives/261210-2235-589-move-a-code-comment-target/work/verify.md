# CR-589 verification

Head: 12537e6573144292c36f137ac8e5c90c5b1b66bc

Base 2a9a2de780ea74d7d439bf1f78394e45b49f9dd3 (origin/main, CR-586 merged). Draft PR #676.
Previous judgment: 67983e2d3ef6fe41950ef5c60ce66e3148d8febf on base b425e9d69e32d2a3780418e012dbc2298e729df2.

Result: every claim holds, and the posted description matches the diff and its proofs.

Paths: `wt` = `C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-14-CR-589`;
`verifier/` and `scratch/` are relative to this file.

## Claims

### 1. Head, scope and the move (12537e6)
- `git -C wt rev-parse HEAD` -> `12537e65...`; `git status --short` -> empty, before and after my runs.
- `gh pr view 676` -> head `12537e65...`, base `main`, draft, open, `MERGEABLE`, `CLEAN`.
- `git log --oneline origin/main..HEAD` -> `432a7853` feat, `d21a4d4e` docs, `12537e65` chore.
- `git diff --stat 2a9a2de7..HEAD` -> 51 files, +2522/-79.
- Rebase: `git diff b425e9d 67983e2 -- . ':!CHANGELOG.md' | git patch-id --stable` and the same for
  `2a9a2de7 d21a4d4e` both give `fa45b754530384cf6897116203c85b040a4233aa`: only CHANGELOG.md differs.
- `git diff d21a4d4e 12537e65` -> one `hashed_secret` line of `.secrets.baseline`
  (`test/core/preview/commentStyles.test.ts`).
- The base brought `inFilePlacement.ts`, `rawCopy*.ts`, `mystRawHtml.ts`, `blockQuoteRange.ts` (CR-586) and
  no `src/page/` file (`git diff --name-only b425e9d 2a9a2de7`). So the behaviour claims are judged again below.

### 2. Retarget in a real VS Code window (12537e6)
- `gh run view 48656629088 --json headSha,event,conclusion,jobs` -> headSha `12537e65...`, workflow_dispatch,
  success: integration (1) to (3), acceptance (trust-security), perf, stress (1), (2), static, static-windows,
  security, viewer-graph, visual 1 to 4, report, gallery, checks.
- `gh run view 48656629088 --job 149546102413 --log` (integration 2, checkout `12537e65...`):
  `passed: real-input/comment-retarget (3558 ms)` (`scratch/artifacts-48656629088/job-149546102413.log:1172`).
- That case (`test/integration/realInput/codeRetarget.ts`, read) drags the end grip, compares the whole
  buffer, undoes once, removes the passage, presses "Set target" on a mouse selection, and checks the
  highlight and that the badge goes.

### 3. Unit and page tests at the head (12537e6)
- `npm run visual:render` (compiles), then `node scripts/node-test.mjs unit` on retargetPlan, codeRetarget,
  retargetComments, pageToHost, commentStyles, and CR-586's inFilePlacement and commentMarkers:
  exit 0, tests 131, pass 131, fail 0 (`verifier/head12537e6-unit.log`).
- Covers the specification's page behaviour: grips only for a found target on the code block itself, drag
  across tokens and lines, the stops, send on release, Escape, refusal put back with an alert, "Set target"
  offers and non-offers, the known gap (`with an earlier passage over all of it ...`).
- Only the `<target>` changes, one undo step, refusals with their texts: retargetPlan and retargetComments.

### 4. Marker locations after CR-586 (12537e6)
`node --import wt/scripts/register-myst-patches.mjs verifier/probe-retarget.cjs wt`, LF and CRLF alike; same
results as at 67983e2:

| Markers | with a target | without a target |
| --- | --- | --- |
| around the code block, also in a `+++` section | codeBlock, only `<target>` differs | codeBlock, written |
| inside list, admonition, quote, card, tab, figure, around the code | innerCodeBlock, written | innerCodeBlock, written |
| around list, admonition, quote, card, tab, figure holding code | content, written | nothing posted, refused "The document changed meanwhile. Try again." |
| inside a line of text | nothing posted, refused | nothing posted, refused |

### 5. Highlight and grips agree on the new base (12537e6)
- `.venv/Scripts/python.exe test/visual/capture.py --scenario` v42, v43, v44: `passed` three times
  (`verifier/head12537e6-capture.log`). v42 and v43 assert one drawn grip at each end, standing at the left of
  the first highlight mark and the right of the last.
- PIL `ImageChops.difference` of each new frame against the posted after image: bbox `None` for
  `grips-after-light`, `grips-after-dark`, `set-target-after-light` (1800x2000).
- CI at the head: visual, visual-2, visual-3, visual-4 pass.

### 6. Posted screenshots are still true (12537e6)
- After images: claim 5, pixel-identical at the head.
- Before images: carried from 67983e2: the move changed no `src/page/` file and not the fixture, and the after
  frames, rendered through the same moved base code, did not change by a pixel.
- `git ls-tree 4c8a7a08` blobs equal `git hash-object` of the six files of `verifier/evidence/`; `curl` of the
  six raw URLs -> 200 image/png; `git ls-remote` -> `...-assets` branch holds `4c8a7a08`.
- Look: the six opened as images; made-up author name, no username, no home folder.

### 7. New tests fail on the previous code
Carried from 67983e2: patch unchanged (claim 1) and the new base still has none of it: `git grep -nE
"planRetarget|codeRetarget|previewCommentRetarget|data-okf-comment-grip" 2a9a2de7 -- src test` -> no line.
Then: compile exit 2, 12 of 51 tests fail (`verifier/base-unit.log`); v42 to v44 fail on the base
(`verifier/base-capture.log`).

### 8. Requirements, documentation, glossary (12537e6)
- Content carried from 67983e2: patch unchanged (claim 1): StRS-REVIEW-003 as specified, SwRS-241 to 244
  proposed, updated SwRS, user doc, glossary, log entry.
- Merged with CR-586's requirement edits: `work/preflight.log` `check: requirements-lint passed`,
  `check: check-markers passed`, `check-requirement-ids: passed (4 ids added, 38 refs compared)`.

### 9. CHANGELOG (12537e6)
`CHANGELOG.md` lines 5 to 7: the CR-589 line, ending `(CR-589 code-comments, PR #676)`, above CR-586's and
CR-588's lines, both kept.

### 10. Local gates and CI (12537e6)
- No long gate exists (`handoff CR-589`: "none in chantier.yaml").
- Driver's `work/preflight.log`: `check: passed`, `ci-static: passed`, line 320 `security-scan: passed for
  commit 12537e6573144292c36f137ac8e5c90c5b1b66bc (blocking findings 0, failures 0)`, `ci-security: passed`,
  line 322 the visual and real-window stages skipped on Windows.
- `gh pr checks 676`: security, static, static-windows, viewer-graph, visual 1 to 4, visual-scope, report,
  checks pass; the others skipped (run by the heavy run, claim 2). The 67983e2 security failure is gone.
- Before the push: `just check passed at d21a4d4` (chantier log); `12537e6` adds the baseline line only.
- Review: log, "r5 approved at d21a4d4..., committed as 12537e6573144292c36f137ac8e5c90c5b1b66bc", and
  "move 67983e2..d21a4d4 (conflict) inspector approved at d21a4d4...".

### 11. The posted description (12537e6)
- `body_html` (`scratch/body-676-12537e6.html`): the eight sections, 2 tables, 6 images, the mermaid block,
  6 boxes, all checked. The mermaid source is the one that parsed at 67983e2.
- No `STALE`, `UNVERIFIED`, CR number or planning path in the body (`grep -nE`, no line). No `issue:` line in
  `intake/request.md`.
- Deliverables table: claim 4. Changes: claims 1, 3, 4 (patch unchanged). Autonomous decisions and known
  gap: claims 3 and 4. Impacts: claims 5 and 6.
- The `.secrets.baseline` line and the test's pinned digest are not listed under Changes: scan bookkeeping,
  nothing a reader gets; judged not a missing delivered change.
- "Older versions ... unaffected by a moved target": `git show v1.16.0:src/core/comments/inFileThreads.ts`,
  `readThreadBlock` marks any line that is not a `<comment>` as `valid = false`, so a thread with a
  `<target>` is orphaned there before and after a move alike; `planRetarget` writes through
  `serializeTarget` (claim 3). See the wording line.
- Test plan: tests claim 7; requirements claim 8; changelog claim 9; local gates, review and CI claim 10.

## Wording (does not change the verdict)

Wording: Impacts: "Older versions of the extension are unaffected by a moved target: the file format does not change." -> "Moving a target does not change the file format. Version 1.16.0 shows a thread with a target as orphaned, including a thread that gains its first target through \"Set target\"."

VERIFIED

## 12. Description pass on the posted body (12537e6)

Scope: the description of PR #676 only, as posted after the wording line above was applied. Claims 1 to 11
stand at the same head.

- `gh pr view 676 --json headRefOid,mergeable,mergeStateStatus,isDraft` -> `12537e65...`, `MERGEABLE`,
  `CLEAN`, draft.
- Wording line: the second Impacts bullet is now the replacement text, word for word. `git tag
  --sort=-v:refname` -> `v1.16.0` first; the claim about it is proved in claim 11.
- Render: `body_html` (`scratch/body-676-12537e6-posted.html`): Summary, Deliverables, Changes, Impacts,
  Autonomous decisions, Known gaps, Blast radius, Test plan; 2 tables, 6 images, 6 checked boxes. The mermaid
  block is identical to the one validated earlier (`verifier/body-diagram/tiers/strs/pr-676.md`, compared by
  shell string equality -> `mermaid identical`).
- Against the diff: `git diff --stat origin/main...HEAD` (51 files), user doc, glossary, requirement log and
  core diffs read; every Deliverables and Changes statement matches (one under-qualified table label, below).
- Marks: grep of the body for `STALE|UNVERIFIED|CR[- ]?[0-9]{3}|batch|round|2-actives|\.agents/changes|Fixes #`
  matched only the word "Around" of the table. `grep -niE issue intake/request.md STATUS.json` -> no line.
- Decisions: the three listed are in `02-answers.md` (29, 30) and the round 1 coder note. Answers 31 and 32
  are not listed: 31 is the refusal bullet under Changes; 32 keeps the existing draft behaviour under the
  user's answer 15. None invented, none judged dropped. Known gap: claim 3.
- Boxes: tests claim 7; requirements claim 8; changelog claim 9; local gates `work/preflight.log` line 41
  `check: passed`, line 320 `security-scan: passed for commit 12537e65...`, line 322 the skipped stages;
  Review: log note "r5 approved at d21a4d4..., committed as 12537e65..."; CI: `gh pr checks 676` -> checks,
  report, security, static, static-windows, viewer-graph, visual 1 to 4, visual-scope pass, none failing;
  `gh run view 48656629088` -> headSha `12537e65...`, success (integration 1 to 3, acceptance, perf,
  stress 1 and 2 included).
- Images: for the six, `git hash-object` of `verifier/evidence/*.png` equals the hash of the bytes `curl`
  gets from each posted URL; each URL -> `200 image/png`. All six opened: made-up author name, no username,
  no home folder.

Wording: Deliverables: "Around the code block itself, with a target" -> "Around the code block itself, with a passage that is still found"
Wording: Deliverables: "Around the code block itself, without a target" -> "Around the code block itself, without a target, or with a passage no longer found"

(A passage no longer found has no highlight, so no grips: claim 3.)

VERIFIED
