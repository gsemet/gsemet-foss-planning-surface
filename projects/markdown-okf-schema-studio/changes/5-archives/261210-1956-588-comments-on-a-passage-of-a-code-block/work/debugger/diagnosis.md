# CI red at 85cc9e4 (PR 674) - diagnosis for round 3

Two independent causes, both from this change. Two edits fix every red job. Neither is a product bug.

| Red job | Run | Cause |
|---|---|---|
| `security` | PR and heavy | A: one blocking detect-secrets finding |
| `integration (1)` | heavy | B: wrong thread id in the new integration test |
| `report` | heavy | follows from B ("integration part 1 did not pass") |
| `checks` | PR and heavy | aggregate of the jobs above |

## A. security: detect-secrets (the only blocking finding)

`test/core/preview/commentStyles.test.ts:17` is the pinned SHA-256 of the comment stylesheet. The change
edits `reviewCommentStyles.ts`, so the digest changed, and `.secrets.baseline` still allows the hash of
the old one (hence also "stale allowance" on the same file). Same fix as commit 6a5e2928.

**Fix** in `.secrets.baseline`, entry `test/core/preview/commentStyles.test.ts` (line_number 17 unchanged):

    "hashed_secret": "f3a34463cd5c7ddae48186f496bf95e3dd3e5a7d"
    -> "hashed_secret": "6f1482ad945503caaf71e9a68bcd6cbde9989bd2"

The new value is the SHA-1 of the digest string now in the test. If round 3 (or a rebase) changes the
comment CSS again, the digest and this hash must both be recomputed.

### Semgrep: 14 findings, none new, none blocking

`0 ERROR, 14 WARNING`; only ERROR blocks (`scripts/security_scan_summary.py`). All 14 are
`js-page-html-write` in frontmatterEditor, frontmatterMenu, tableCellEditor, codeCopy, contentMorph,
editPalette, findBar, sideBySide, slashMenu. This change touches none of these files. Green main
(3701e616, run 48567266020) reports the same `0 ERROR, 14 WARNING, scan warnings: 9`.
Nothing to do. plugin-scanner (new 0) and gitleaks (all allowed) are clean.

## B. integration (1): step `comment-write`, "the start marker stands before the block"

`test/integration/commentWrite.test.ts`, new function `commentOnCode`, line 380:
`const id = outcome.threadId!;`. The result of a **create** never carries `threadId`:
`handleCreate` calls `this.answer(preview, "create", undefined, ...)` (`src/session/features/comments.ts`).
Only reply, resolve and delete echo the id they were sent. So `id` is `undefined` and line 381 looks for
`<!-- COMMENT:undefined:start -->`. The markers are written correctly.

**Fix** (test only): read the id from the document, as the rest of the file does.

    const id = threadsIn(saved)[0]!.id;

(`threadsIn` matches the thread block despite the `<target>` element.)

### Later assertions of the step, checked headlessly

`probe-comment-on-code.js` replays the step on the in-memory host: with the id from the document, the
marker, unchanged code, target element, `10..16`, `29..35` and `targetNotFound` all match what lines
381-390 expect. The delete at 392-394 is also covered by `test/session/codeTargetComments.test.ts`.

**Not verified:** the 16 steps of part 1 after `comment-write` (`comment-contrast` ... `workspace-disposal`,
`test/shared/trustedParts.ts`) never ran at this head. Only a real-window run proves them.

## Reproduce, and prove the fix on Windows

Run from the worktree root.

- **`just security-scan` runs on Windows** (done here at 85cc9e4: same 1 blocking finding, same counts;
  log `security-scan-85cc9e4.log`). It scans `git archive HEAD`, so an **uncommitted** fix is invisible
  to it: run it after the commit.
- Before the commit (copy the baseline, the hook may rewrite it):

      .venv/security/Scripts/detect-secrets-hook.exe --no-verify --baseline <copy of .secrets.baseline> test/core/preview/commentStyles.test.ts

  Checked here: old baseline exit 1, baseline with the new hash exit 0
  (`baseline-current.json`, `baseline-fixed.json`).
- There is no semgrep recipe on its own, and none is needed (warnings only).
- B: `node --import ./scripts/register-myst-patches.mjs <this folder>/probe-comment-on-code.js <worktree root>`
  (after `npm run compile`). The real proof is `just ci-integration 1` (real VS Code windows on the desktop;
  **not run here**) or, after push, `gh workflow run ci.yml --ref <branch> -f heavy=true`.

Proof extract: `evidence/debugger-ci-red-85cc9e4.txt`.
