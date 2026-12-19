# CR-632 description pass: VERIFIED
Head: c1ae90326e9be8d7dabf4401a4133211de2c88f4
open: none

Judged SHA c1ae903. Posted body (`gh pr view 735 --json body,headRefOid`, headRefOid c1ae903) equals work/pr-body.md except a trailing blank line.
- Renders: sections, table, checkboxes, fold-free; no images.
- Diff (`git diff origin/main...HEAD --stat`): every listed file exists (pageParseCounter, pageParts, contentPatchDelta, rendering, webview, threadChanges, contentMorph, threadChange, baselineDiff, frontmatter); recordAfterThreadChange.ts and threadHtmlLocate.ts fall under `src/core/preview` and `src/core/comments/`; changelog one line under Unreleased.
- Counters, red evidence, comment follow, SwRS: verify.md sections 1-5 (rerun at c1ae903: tests 99 pass, Chromium 128 pass, 0 fail, 24 todo of PR #710).
- Review box: `chantier log CR-632`: "r4 approved at 953437e3, committed as a197464e", "move 031f9f8..c1ae903 inspector approved at c1ae903".
- CI box: `gh pr checks 735` all pass (run 50079792056); `gh run view 50079802967`: attempt 2, success, headSha c1ae903.
- just check at c1ae903: note "before first push at c1ae903: just check: pass (conflict-resolver, 17/17)".
- Known gaps: UNVERIFIED margins stated; no failed claim hidden.

Wording: Test plan: "red outputs on the previous code in the evidence folder; verified at c1ae903" -> "red outputs on the previous code in the evidence folder; the new tests pass at c1ae903"
