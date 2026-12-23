# CR-666 description pass on PR #783: NOT VERIFIED
Head: b39fc268f29a68b487fef89b87fc1ae8a1a5caa1
Failed (Known gaps): "Linux and macOS are covered by CI alone" is false: CI has no macOS job.
Failed (whole body): it is hard-wrapped, so GitHub renders forced line breaks in the middle of sentences.
Failed (Changes): the changed requirement IDs are not listed (specification, Evidence 5).
Wording: 5, at the end of this file.
open: the three failed items above

## Judged text

Judged at b39fc268. `gh pr view 783 --json body,headRefOid,isDraft`: head b39fc268, draft. The posted body equals
`work/pr-body.md` (compared after CRLF normalisation: `same True`), and `cmp` of that file with
`work/scratch/pr-body.checked-1.md` prints nothing.

## 1. macOS is not covered by CI (failed)

Judged at b39fc268. As posted: "The local checks ran on Windows only; Linux and macOS are covered by CI alone."
Grep for `(?i)mac\s?os|macos-|darwin` in `.github/`: no match. The 26 `runs-on:` lines of the four workflows are
`ubuntu-latest`, or one `windows-latest` (`ci.yml:104`). `gh run view 51242944581` at this head lists no macOS job.
Replacement: "The local checks ran on Windows only; CI covers Linux and Windows. Nothing ran on macOS."

## 2. Forced line breaks (failed)

Judged at b39fc268. `gh api repos/gsemet/markdown-okf-schema-studio/pulls/783 -H "Accept: application/vnd.github.html+json"
--jq .body_html` shows `<br>` inside sentences of Summary, Deliverables, Changes, Impacts, Blast radius,
Autonomous decisions, Known gaps and Test plan, for example `took quadratic or<br>` and `are<br>`. Headings,
table, code block, task boxes and links render. Fix: one line per paragraph and per list item. No image in the body.

## 3. Requirement IDs (failed)

Judged at b39fc268. `03-change-spec.md`, Evidence 5: the PR body lists ... "and the requirement IDs changed". The
body says only "Eight software requirements gain a boundary scenario" and "in the requirement".
`git diff b25bc32e b39fc268 -- requirements/tiers/swrs` changes these, each `SwRS-MDOKFSTUDIO-...`:
MYST-005, MYST-014, MYST-017, PREVIEW-012, PREVIEW-014, DIAG-021, EDIT-005, REVIEW-064. MYST-014 also gains a
refusal scenario; MYST-017, PREVIEW-012 and REVIEW-064 gain "Known issue" lines.

## 4. The rest holds

Judged at b39fc268.

- Summary, Changes, Impacts exception: match `git diff b25bc32e b39fc268 -- src` and `verify.md` claims 1 to 4.
- Deliverables: the 18 rows equal `work/evidence-times.md`; `verify.md` claim 1 re-measured them at the head, same order.
- "No visual change": `verify.md` claim 4, 1,071 documents identical at the head (the body's 1,065 are among them).
- Human decisions: the three match `02-answers.md`. Autonomous: 25,000 blocks and 3000 ms in `linearScans.test.ts`.
- Known gaps, other items: `verify.md` claim 7. `gh pr view 779`: open, bumps `es-toolkit` in `package-lock.json`.
- Test plan: 18 tests red then green (`verify.md` claim 5); `requirements-update` in `work/coder/r2.md` and `r3.md`;
  local gates in `gates/ci-static-3a1fa957.log` and the Driver's "before first push" note; the CI box matches
  `gh pr view 783` checks (`static` and `checks` fail, the others pass or are skipped).
- Review box: the Driver's note "move 3a1fa95..b39fc26 ... inspector approved at b39fc268" (`log CR-666`). The log
  has no approval note for round 3 itself.
- Internal references: only in their own section. No `STALE` mark, no `issue:` line, head not moved.

## Wording

Wording: Deliverables: "The one new interface, used by" -> "The new glob interface, used by" (the diff also adds `TagEnds`, `detailsCloses` and `toctreeText.ts` exports)
Wording: Impacts: "1,065 Markdown documents of the repository are identical" -> "1,071 Markdown documents of the repository are identical at `b39fc26`"
Wording: Blast radius: "both preview and edition" -> "both preview and editing"
Wording: Autonomous decisions: "and does not fail on a loaded machine" -> "and leaves room for a loaded machine"
Wording: Test plan: "and the example page tests then fail and hang." -> "and the example page tests then fail and hang; one timing test also timed out in that run and passes alone."
