# CR-666 second description pass on PR #783: VERIFIED
Head: b39fc268f29a68b487fef89b87fc1ae8a1a5caa1
Wording: 1, at the end of this file.
open: none

## Judged text

Judged at b39fc268. `gh pr view 783 --json body,headRefOid,isDraft`: head b39fc268, draft, head not moved.
`gh pr view 783 --json body --jq .body` against `work/pr-body.md` (`diff -B`, CR removed): no difference.
`cmp work/pr-body.md work/scratch/pr-body.checked-2.md`: no difference. `git diff --no-index` from
`pr-body.checked-1.md` shows only unwrapped lines, the requirement IDs, the macOS sentence and the five
wording changes.

## 1. macOS claim (fixed)

Judged at b39fc268. As posted: "The local checks ran on Windows only; CI covers Linux and Windows. Nothing ran
on macOS." Grep `(?i)mac ?os|macos-|darwin` in `.github/`: no match. `runs-on:`: 25 `ubuntu-latest`,
1 `windows-latest`. `gh pr checks 783`: `static-windows` passes; no macOS job.

## 2. Forced line breaks (fixed)

Judged at b39fc268. `gh api .../pulls/783` with `Accept: application/vnd.github.html+json`, `--jq .body_html`:
no `<br>`. Headings, paragraphs, lists, table, code block, task boxes, advisory and #779 links render. No image.

## 3. Requirement IDs (fixed)

Judged at b39fc268. `git merge-base origin/main HEAD` = b25bc32e. `git diff b25bc32e HEAD -- requirements/tiers/swrs`
changes MYST-005, MYST-014, MYST-017, PREVIEW-012, PREVIEW-014, DIAG-021, EDIT-005 and REVIEW-064, the eight the
body lists. Each gains a boundary scenario, MYST-014 also a refusal one (S8, glob class); MYST-017, PREVIEW-012
and REVIEW-064 gain "Known issue" lines. `git diff --stat` on `requirements/`: these and `tiers/log.md` only.

## 4. Five wording changes (all applied)

Judged at b39fc268.

- "The new glob interface": `globMatcher`, as in the code block under it.
- "1,071 ... at `b39fc26`": `verify.md` claim 4, `documents 1071 ... different 0, threw 0`.
- "preview and editing"; "leaves room for a loaded machine".
- "one timing test also timed out in that run and passes alone": `gates/preflight-3a1fa957.log` has one failure
  outside `cfmSpec` in `test/page/commentRestyle.test.ts` (`page.waitForFunction: Timeout 30000ms exceeded`);
  "both files pass alone" is the Driver's note "preflight at 3a1fa957" (`log CR-666`). The label is loose: below.

## 5. What else the text owes

Judged at b39fc268. No new round, same head. `gh pr checks 783`: `static` and `checks` fail, the rest passes or
is skipped, as the unchecked CI box says. `gh pr view 779`: open. Review box: `log CR-666` now holds "r3 inspector
approved at b25bc32e..., committed as 3a1fa957" and "move 3a1fa95..b39fc26 ... approved at b39fc268". The
other sections are unchanged since the last check, which found them matching.

## Wording

Wording: Test plan: "one timing test also timed out" -> "one page test also timed out" (it counts restyled elements, not time; the word came from the last pass's proposed text)
