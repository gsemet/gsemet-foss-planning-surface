# CR-746 verification

Result: VERIFIED (move onto main; CI at this head not finished)
Head: c1fcadab8c7a23a1945f5e7d19b5d651029bfac8

C11: UNVERIFIED. CI still running at this head (15:54 UTC), no check red. See "Claims", C11.
open: no failed claim

Seen, for the Driver: the PR body still names 112aa57; see "State of the PR".

## Setup

- Delta pass: bbb2f9da4ad7b7a6b9436417586a734d4e39fba0 on base 2b3a95599df65920208e40b701ab95db87ef8f44, moved to c1fcadab8c7a23a1945f5e7d19b5d651029bfac8 on base fe8faaf1a58dd2899e2b72b80afc0b94a6252eab (origin/main, checked with `git ls-remote`).
- Nothing changed in the branch; `git status` clean. No test, probe or capture was run in this pass: the patch did not move.

## The move (judged at c1fcada)

- `git range-diff b5d1943..bbb2f9da4 fe8faaf1a..c1fcadab8`: the old base commit 2b3a955 (Vega tree labels) is no longer under the CR, as it is not on main. The CR's first commit differs in context only (`CHANGELOG.md`, `docs/user/charts.md`, `requirements/tiers/log.md`); its second commit is equal (`=`).
- `diff` of the `+`/`-` lines of `git diff -U0`, 2b3a95599..bbb2f9da4 against fe8faaf1a..c1fcadab8: exit 0, no difference. `git diff --numstat`: identical, 41 files.
- `git diff --name-only bbb2f9da4 c1fcadab8`: 11 files, all from the Vega commit leaving the base. The blobs of `editActionHelpers.ts`, `markdownSyntax.ts`, `blockQuoteRange.ts`, `blockMoves.ts`, `editModeStyles.ts`, `scenarioIds.ts` and `e2eGroups.test.ts` are the same at both heads, so the scenario count checked at bbb2f9d (589) still holds.
- `git diff --check fe8faaf1a c1fcadab8`: exit 0. `git rev-list --merges --count fe8faaf1a..c1fcadab8`: 0.

## Claims

C1: VERIFIED. carried from 112aa57: patch and the sources it exercises unchanged by the moves (`probe9-head-{70,100,200}.log`, `head2-blockEditorInChromium.log` 13 pass; base fails).

C2: VERIFIED. carried from 112aa57: same reason (`probe-head-112aa57.log`, button boxes end at or above the rule's box).

C3: VERIFIED. carried from 112aa57: same reason (`probe9` logs, Delete block and arrows still post their messages).

C4: VERIFIED. carried from 112aa57: same reason (rule click zone test in `head2-blockEditorInChromium.log`).

C5: VERIFIED. carried from 112aa57 (code proof from 5bf0c57): insertion code and `sampleInsertion.test.ts` unchanged (`head2-sampleInsertion.log`, 17 pass).

C6: VERIFIED. carried from 112aa57 (code proof from 5bf0c57): same reason.

C7: VERIFIED. carried from 112aa57 (code proof from 5bf0c57): `editActions` code and test unchanged (`head2-editActions.log`, 187 pass).

C8: VERIFIED. carried from 112aa57 (code proof from 5bf0c57): slash menu code and test unchanged.

C9: VERIFIED. carried from 112aa57 (code proof from 5bf0c57): `editorChrome.ts` and `runtimePaletteActions.test.ts` unchanged.

C10: VERIFIED. carried from 112aa57: the CR's styles are unchanged and neither base move changes an edit mode style; images not reopened.

C11: UNVERIFIED (c1fcada). `gh pr checks 901 --repo gsemet/markdown-okf-schema-studio` at head c1fcadab8, 15:54 UTC (pushed 15:51): pending: embed, security, static, static-unit, static-windows, static-windows-unit, viewer-graph, visual-scope; skipped on a pull request: acceptance, integration, perf, release-check, stress, toc-loop; none red. The visual and equality jobs are not listed yet. No `just check` note names c1fcada (the last is "before first push at 112aa57: just check: pass").

## State of the PR (not a claim of the specification)

- `gh pr view 901`: head c1fcadab8, base `main`, draft, `mergeable: MERGEABLE`, `mergeStateStatus: BLOCKED` (draft, checks pending). The conflict seen at bbb2f9d is gone.
- The PR body was not judged in this pass. The CLI's ship record at 15:51 says it still names 112aa57 in its before and after captions and its `just check`, review and CI boxes.

## Images

Unchanged from the pass at 112aa57: `work/verifier/evidence/c10-*.png`, captions in `before-after.md` there. Looked at then; not reopened.
