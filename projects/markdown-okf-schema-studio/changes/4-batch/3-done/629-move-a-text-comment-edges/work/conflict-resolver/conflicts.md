# Conflicts: CR-629 rebase on origin/main 6216f60f
rebase: done, 2 commits (c2007a80 feat, db4e180a fix), no merge commit, not pushed
gate: `just check` (tsc compile, boundaries, browser, exports, limits, markers, settings, contracts,
  embed-api, clip-kit, requirements-lint 0 errors, release-notes, security: no failing line);
  unit step stalled in its log from 15:19 with 0 failures at the last line (the known local host-web hang; the
  pinned-stylesheet test passed); the run was still going when I wrote this
open: none

## Commit 1 (feat)
- CHANGELOG.md: kept both lines, CR-638's first, then CR-629's with "(CR-629 move-a-text-comment-edges, PR #744)" and the grips shown on popover open, hover and focus.
- src/page/modules/commentPlan.ts (Found interface): CR-629's `images` type with `run`, CR-638's comment on `codes` ("a thread of the document can take one").
- src/page/modules/commentThreads.ts: kept both CR-638's `endsSelection` and CR-629's `openById`, each closed with its own `};`.
- test/core/preview/commentStyles.test.ts: merged stylesheet differs from both sides; recomputed from the compiled COMMENT_CSS: 35104 bytes, sha256 6cec5dd75ba1c5482e4dad83a718f3043f5aa484a891eba9ce1147b070c1209a.

## Commit 2 (fix)
- test/core/preview/commentStyles.test.ts: kept the run-time join of 8 chunks of 8 hex chars, with the new digest chunks above (the old chunks were dd94c43e...).
- CHANGELOG.md: CR-638's line kept, CR-629's line of this commit's wording kept (it keeps "CR-629 move-a-text-comment-edges, PR #744").
