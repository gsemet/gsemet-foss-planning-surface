# CR-589 verification

Head: 67983e2d3ef6fe41950ef5c60ce66e3148d8febf

Base b425e9d69e32d2a3780418e012dbc2298e729df2 (origin/main and merge base). Draft PR #676.

Result: the code meets the specification on every claim judged. The posted description fails on one
item: its Impacts section has no screenshots.

Not judged, as the brief says: the red CI `security` job and `checks` roll-up (stale detect-secrets
allowance, `test/core/preview/commentStyles.test.ts:17`; a fix round is requested). A new head needs
a new pass.

Paths below: `wt` = `C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-14-CR-589`;
`verifier/` is relative to this file.

## Claims

### 1. Head and scope (67983e2)
- `git -C wt rev-parse HEAD` -> `67983e2d...`; `git -C wt status --short` -> empty.
- `gh pr view 676 --json headRefOid,baseRefName,isDraft,state` -> head `67983e2d...`, base `main`, draft, open.
- `git diff origin/main...HEAD --stat` -> 50 files, +2521/-78.

### 2. A grip at each end of a found code target, popover open (b425e9d / 67983e2)
- `npm run visual:render`, then `test/visual/capture.py --scenario` v42 and v43.
- Base: `failed`, "the highlight has one grip at each end, each drawn: expression is false" (`verifier/base-capture.log`).
- Head: `passed` for both, light and dark (`verifier/head-capture.log`). Images in `verifier/evidence/`, opened and checked.

### 3. "Set target" beside "Comment" for the thread whose target is not found (b425e9d / 67983e2)
- Same commands, v44. Base: `failed`, "expected 1 match(es), found 0 ([data-okf-comment-retarget] button)". Head: `passed`.
- The popover is closed in that frame: the press that selects closed it, and the button stays offered.

### 4. The new tests fail on the previous code and pass at the head
- Base with the head's `retargetPlan`, `codeRetarget` (page), `retargetComments` and `pageToHost` tests:
  `npm run compile` exit 2 (8 type errors); `node scripts/node-test.mjs unit <the four out/ files>` ->
  tests 51, pass 39, fail 12 (`verifier/base-unit.log`; the page test file fails as a whole).
- Head, same four files: tests 68, pass 68, fail 0 (`verifier/head-unit.log`).

### 5. Only the `<target>` element of the stored file changes, in one undo step (67983e2)
- Head unit run: `retargetPlan.test.ts` compares the whole text (replace with LF, CRLF, CR; insert with LF, CRLF);
  `retargetComments.test.ts` compares the whole document, one applied edit with `{ownUndoStep: true}`, and each refusal.
- `node --import wt/scripts/register-myst-patches.mjs verifier/probe-retarget.cjs wt`: every accepted case,
  LF and CRLF, `written, only <target> differs`.

### 6. Who gets grips and "Set target", by marker location (67983e2)
Same probe (posted `retarget`, and what the host writes or refuses), LF and CRLF alike:

| Markers | with a target | without a target |
| --- | --- | --- |
| around the code block, also in a `+++` section | codeBlock, written | codeBlock, written |
| inside list, admonition, quote, card, tab, figure, around the code | innerCodeBlock, written | innerCodeBlock, written |
| around list, admonition, quote, card, tab, figure holding code | content, written | nothing posted, refused "The document changed meanwhile. Try again." |
| inside a line of text | nothing posted, refused | nothing posted, refused |

The page side (grips only for `codeBlock` with a found target) is covered by the head unit run
(`codeRetarget.test.ts`, 241#S6, 242#S1 to S3). This matches the description's table and its second
and third autonomous decisions.

### 7. Page behaviour of the specification (67983e2)
Head unit run, `codeRetarget.test.ts`: drag across tokens and a line break; stops (block ends, one
character short of the other end, 10 000 UTF-16 units, by code point); send on release; Escape and a
release at the start send nothing; refusal restores the highlight with an alert; "Set target" survives
a press outside and a reply draft; not offered over 10 000, for text threads, mermaid, container text
or hidden comments; waiting and no-answer states.

### 8. Autonomous decisions and known gap (67983e2)
- Popover hidden during a drag: `reviewCommentStyles.ts:217-219` (`visibility: hidden`); coder note r1, open point 1.
- Quote, card, tab, figure and the no-target container: claim 6.
- Known gap (earlier thread covering all of the passage: badge only, grips at the stored ends): head unit
  run, `with an earlier passage over all of it ...` (own marks empty, grips at 6 and 15).

### 9. Description's "Changes" (67983e2)
- Planner byte for byte: claim 5.
- One new message validated like a new comment's target: `pageToHost.ts:378` and `:390` both call
  `isCodeTarget`; the malformed fields are refused (head unit run, `pageToHost.test.ts`).
- Refusal text: claims 5 and 6.
- Offer computed once in core: `inFileSource.ts` `findRetargetable`; `documentComments.ts` posts it
  (`postedDocumentThreads`) and applies it (`planCodeRetarget`); the page only reads `thread.retarget`.
- New module `codeRetarget.ts`; the rendered HTML does not change: the only renderer change,
  `mystBlockTransforms.ts`, moves the `<details>` pairing loop into `detailsClose` with the same
  matching; the four visual jobs pass at the head (claim 12).
- "Pointer only": `codeRetarget.ts` adds pointer, mouse, selection and click listeners, no key listener.
- "File format does not change": `planRetarget` writes through `serializeTarget`, the writer of a new comment.

### 10. Requirements, documentation, glossary, changelog (67983e2)
- Diff read: StRS-REVIEW-003 sentence, description, rationale line, diagram and path steps as specified,
  `approved_at` set again; SwRS-REVIEW-241 to 244 and the updated ones (054, 086, 152, 218, 228, 230,
  240) are `req_lifecycle: proposed`, so StRS-003 is the only approved requirement changed.
- `docs/user/review-comments.md`, glossary "Grip" and "Set target", log entry present.
- CHANGELOG line ends `(CR-589 code-comments, PR #676)`, the format of the pull request guideline.
- `work/preflight.log` (Driver's run, line 322 names 67983e2): `check: requirements-lint passed`
  (validate, log check, `lint --check`, `update-coverage --check`), `check: unit passed`,
  `ci-static: passed`; only `ci-security` fails.

### 11. Pre-push check (carried)
`before first push at 04b0f1b: just check: pass` (chantier log). Carried from 04b0f1b: its tree
9fdab4de equals d9ee601's (`git rev-parse <sha>^{tree}`), and `git diff --stat d9ee601 67983e2` is the
CHANGELOG line only. No long gate exists (`handoff CR-589`: "none in chantier.yaml").

### 12. CI at the head, real window included (67983e2)
- `gh pr view 676 --json statusCheckRollup`: static, static-windows, visual-scope, viewer-graph, visual,
  visual-2, visual-3, visual-4, report success; security, checks FAILURE (not judged); others skipped.
- `gh run view 48637645818 --json headSha,jobs` (headSha 67983e2, workflow_dispatch): integration (1),
  (2), (3), acceptance (trust-security), perf, stress (1), (2), static, static-windows, viewer-graph,
  visual 1 to 4, report, gallery success; security, checks failure.
- Log of integration (2), job 149478298263: `passed: real-input/comment-retarget (3451 ms)`. That case
  (`test/integration/realInput/codeRetarget.ts`) drags a grip, compares the whole buffer, undoes once,
  and sets a lost target with "Set target".

### 13. The posted description renders and carries no stale mark (67983e2)
- `gh api repos/gsemet/markdown-okf-schema-studio/pulls/676` with `Accept: application/vnd.github.full+json`:
  `body_html` has every section heading, the table, the mermaid block and six checkboxes, no image.
- The mermaid source parses: `node scripts/check-use-case-diagrams.mjs verifier/body-diagram` ->
  "1 StRS checked, all parse (Mermaid 12.4.1)".
- No `STALE`, no `UNVERIFIED`, no CR number or planning path in the body.
- Checked boxes: tests (claim 4), requirements (claim 10), changelog (claim 10).

## FAILED: Impacts has no screenshots

Posted: "Screenshots: provisional, added once taken at the pushed head." The change is visible, and the
pull request guideline fails an Impacts with neither before/after nor a "No visual change" line.

To attach (all in `work/verifier/evidence/`), as the guideline's "Screenshots in the PR" says, replacing
that line:

| Files (before, after) | Caption |
| --- | --- |
| `grips-before-light.png`, `grips-after-light.png` | Popover of a comment on a passage of code, light theme. Before (b425e9d): no grip. After (67983e2): a grip at each end of the highlight. |
| `grips-before-dark.png`, `grips-after-dark.png` | The same, dark theme. Before (b425e9d): no grip. After (67983e2): a grip at each end of the highlight. |
| `set-target-before-light.png`, `set-target-after-light.png` | A passage selected in a code block after opening a comment whose passage is no longer found (the selecting press closed its popover). Before (b425e9d): only "Comment". After (67983e2): "Set target" beside "Comment". |

If a fix round moves the head without touching the page, the images stay valid at their SHAs.

## Wording (does not change the verdict)

Wording: Test plan: "- [ ] Local gates:" -> "- [ ] Local gates: `just check` passes at 67983e2; `just preflight` fails at 67983e2 on its security stage only"
Wording: Test plan: "- [ ] Review" -> "- [x] Review: approved at d9ee601; 67983e2 adds only the pull request number to the changelog line"

Both depend on the head: redo them after a fix round.

NOT VERIFIED
