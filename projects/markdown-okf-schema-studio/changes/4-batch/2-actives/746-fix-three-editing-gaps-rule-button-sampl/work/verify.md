# CR-746 verification

Result: VERIFIED (stack move; CI at this head not finished)
Head: bbb2f9da4ad7b7a6b9436417586a734d4e39fba0

C11: UNVERIFIED. CI still running at this head (15:45 UTC), no check red. See "Claims", C11.
open: no failed claim

Seen, for the Driver: PR 901 now conflicts with main; see "State of the PR". A new head will follow.

## Setup

- Delta pass: 112aa57ab34f50ba6ab80053124a9bb243a9e91c on base fa2bc1ad7b5e923bad5e2a89faa6e22fef3cc4f5, moved to bbb2f9da4ad7b7a6b9436417586a734d4e39fba0 on base 2b3a95599df65920208e40b701ab95db87ef8f44.
- Nothing changed in the branch; `git status --porcelain` empty. No test, probe or capture was run in this pass: the patch did not move.

## The move (judged at bbb2f9d)

- `git range-diff fa2bc1ad7..112aa57ab 2b3a95599..bbb2f9da4`: two commits against two. Differences: context in `CHANGELOG.md`, `docs/user/charts.md` and `requirements/tiers/log.md`; the blank line in `log.md` that the second commit added is now in the first; the scenario count line of `test/site/e2eGroups.test.ts`.
- `diff` of the `+`/`-` lines of `git diff -U0` old against new: one line pair differs, the count assertion (585 to 587 became 587 to 589). `git diff --numstat` is identical for all 41 files.
- Count: keys of `LOCKS_BY_ID` in `test/visual/scenarioIds.ts` are 587 at 2b3a955 and 589 at bbb2f9d, equal to the asserted numbers. The two added are the CR's `block-editing/v60` and `v61`. The test itself runs in CI.
- Base changes fa2bc1ad7..2b3a95599 in files the CR also changes: `CHANGELOG.md`, `docs/user/charts.md`, `requirements/tiers/log.md`, `requirements/tiers/swrs/diagrams/index.md`, `test/site/e2eGroups.test.ts`, `test/visual/scenarioIds.ts`. None is a source file of the CR (edit mode styles, edit action helpers, markdown syntax, block quote range, block moves, figure editor).
- `git diff --check 2b3a95599 bbb2f9da4`: exit 0. `git rev-list --merges --count`: 0.

## Claims

C1: VERIFIED. carried from 112aa57: patch and the sources it exercises unchanged by the move (`probe9-head-{70,100,200}.log`, `head2-blockEditorInChromium.log` 13 pass; base fails).

C2: VERIFIED. carried from 112aa57: same reason (`probe-head-112aa57.log`, button boxes end at or above the rule's box).

C3: VERIFIED. carried from 112aa57: same reason (`probe9` logs, Delete block and arrows still post their messages).

C4: VERIFIED. carried from 112aa57: same reason (rule click zone test in `head2-blockEditorInChromium.log`).

C5: VERIFIED. carried from 112aa57 (code proof from 5bf0c57): insertion code and `sampleInsertion.test.ts` unchanged (`head2-sampleInsertion.log`, 17 pass).

C6: VERIFIED. carried from 112aa57 (code proof from 5bf0c57): same reason.

C7: VERIFIED. carried from 112aa57 (code proof from 5bf0c57): `editActions` code and test unchanged (`head2-editActions.log`, 187 pass).

C8: VERIFIED. carried from 112aa57 (code proof from 5bf0c57): slash menu code and test unchanged.

C9: VERIFIED. carried from 112aa57 (code proof from 5bf0c57): `editorChrome.ts` and `runtimePaletteActions.test.ts` unchanged.

C10: VERIFIED. carried from 112aa57: the CR's styles are unchanged and the base changes no edit mode style; images not reopened.

C11: UNVERIFIED (bbb2f9d). `gh pr checks 901 --repo gsemet/markdown-okf-schema-studio` at head bbb2f9da4, 15:45 UTC: pass: embed, security, static-windows, static-windows-unit, visual-scope; pending: static, static-unit, viewer-graph, visual 1-4, equality 1-4; skipped on a pull request: acceptance, integration, perf, release-check, stress, toc-loop; none red. `report` is not listed yet. No `just check` note names bbb2f9d (the last is "before first push at 112aa57: just check: pass").

## State of the PR (not a claim of the specification)

- `gh pr view 901`: head bbb2f9da4, `mergeable: CONFLICTING`, `mergeStateStatus: DIRTY` against `main` (origin/main fe8faaf1a). The lower CRs of the stack were merged into main under new SHAs. `git merge-tree --write-tree --name-only origin/main bbb2f9da4` conflicts in `CHANGELOG.md` and `test/site/e2eGroups.test.ts`.
- The CR below (PR 905) is now at 850046a8459591d74af417fecae6d35a1fdd88d9, same patch id as 2b3a955. `git merge-tree --write-tree --merge-base 2b3a95599 850046a84 bbb2f9da4`: exit 0, so the CR's two commits move onto it without conflict.
- The PR body was not judged in this pass. It still names 112aa57 as the head of its `just check`, review and CI boxes.

## Images

Unchanged from the pass at 112aa57: `work/verifier/evidence/c10-*.png`, captions in `before-after.md` there. Looked at then; not reopened.
