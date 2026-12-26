# CR-693 verify: description of PR 832

Result: VERIFIED (description pass), 4 wording notes
Head: f9f3f08b56655dcfc823715423e16ae850d16665
open: none

## Claims (judged at f9f3f08)

D1 posted text: `gh pr view 832 --json body,headRefOid,baseRefName` gives head f9f3f08b, base main; the body equals `work/pr-body.md` and `work/scratch/pr-body.checked-1.md` (trailing space ignored). `git ls-remote origin`: main 17f10de5, branch f9f3f08b.

D2 renders: `gh api repos/gsemet/markdown-okf-schema-studio/pulls/832` (html media type): every section, both Deliverables tables, the lists and six checked boxes render. No image, fold or STALE mark; no username or home folder in the text.

D3 diff: `git diff origin/main...HEAD` (8 files). The footnote, bracket and `:name:` expressions, the once-per-run label handling, the cost and seeded tests, one scenario in each of WORK-015 and MYST-010, and the CHANGELOG line are all named. No delivered change is left out.

D4 figures: each figure of the times table is the range of the two runs in `work/coder/measure-base-17f10de5*.log` and `measure-head-c0d32648*.log`; `git diff --stat c0d32648 f9f3f08b` is CHANGELOG.md only. "About 1.5 to 2 times" agrees with the same rows. "304 documents, 4 cut": C7 of verify.md; `git ls-files '*.md'` counts 304 under docs/, test/, sphinx/, examples/, skills/ and none under tests/.

D5 boxes: tests (C1 to C6 of verify.md); requirements (scenarios and markers in the diff, C10; `just requirements-update` run at c0d32648 with no file changed, `work/conflict-resolver/conflicts.md`, and its check forms pass in requirements-lint at f9f3f08, C10); changelog (diff); local gate (`work/check-f9f3f08.log` ends "check: passed", Driver's note); review (`chantier log CR-693`: move bfe1290..f9f3f08 inspector approved at f9f3f08b); CI (`gh pr checks 832`: every job that ran passes, 10 skipping).

D6 gaps and decisions: the four places left as they are (specification, "Out of scope") are all named; no UNVERIFIED claim, no accepted failed claim, no pair left uncaptured (`before-after.md`: nothing on screen), no decision taken without the owner to list, no `issue:` line.

D7 project rules (`pull-request.guidelines.md`, template): Deliverables after Summary, Impacts states "No visual change" with the reason, one Blast radius grade, internal ids only in "Internal references", the last section before the Claude Code line.

## Wording

Wording: Summary: "One very long line, or thousands of `(label)=` lines in a row, delayed the preview by seconds:" -> "One very long line delayed the preview by seconds, and thousands of `(label)=` lines in a row by up to about a second:"
Wording: Deliverables: "on a 514-line document (8,514 lines with the labels)" -> "on a 514-line document (518 lines with the link definition, 8,514 with the labels)"
Wording: Known gaps: "the citations rule of the `markdown-it-myst` package (`isUrlContext`) and the `[[target]]` expression of `expandWikiLinks` read it too." -> "the citations rule of the `markdown-it-myst` package (`isUrlContext`) reads it too, and for `[` so does the `[[target]]` expression of `expandWikiLinks`."
Wording: Known gaps: "- On the former code, the label step took 0.2 s and 1 s in these measures, much less than first estimated; the figures above are the measured ones." -> ""
