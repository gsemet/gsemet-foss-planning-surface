# CR-700 description pass (PR 762)

Result: VERIFIED

Head: 2abebe7c6ba9dcff038e16860d5b4925953ec8c0

open: none

PR wording faults: 3, at the end of this file.

## Checks, all at `2abebe7c6ba9dcff038e16860d5b4925953ec8c0`

- Posted text: `gh pr view 762 --json body,title,headRefOid` gives head 2abebe7 (not moved), and a body
  equal to `work/pr-body.md` but for a trailing newline.
- Renders: sections, two tables and the fold are well formed. Both image links answer 200 `image/png`
  to an anonymous `curl`; the files are byte for byte `verifier/evidence/{before,after}-panel-pc.png`
  (same sha256). Downloads in `scratch/pr762-images/`.
- Look (both opened): made-up demo data, no user name, no home folder. "12 files" before, "9 files"
  after, on the panel head and the card; the same three scratch files listed on both sides.
  Placed in Deliverables with both SHAs, as the screenshots guideline asks.
- Diff: `git diff 3988a0c 2abebe7` (docs, `CONSTITUTION.md`, `src`) matches Deliverables, Changes,
  Autonomous decisions (1 s gap, 5 tries, new exclusive socket) and Known gaps. No delivered change
  is left out.
- Figures: the eight CPU figures equal `coder/measures/before-*.json` and
  `verifier/measures/after-*.json`; 22.248 s / 0.020 s is `verify.md` C3.
- Test plan: long gate in `gates/20261228-132246.log` ("result: pass at 2abebe7c..."). The fast gate
  counts (5406, 39, 2) and the reruns on main's source are in `coder/r2.md`; `verify.md` C8 records
  the two failures. Failed-accept test on the base and the real-client reproduction: `verify.md` C6.
- Review box: `log CR-700` holds "r2 approved at 3988a0c, committed as 2abebe7". Verified box:
  verdict VERIFIED at 2abebe7. CI box: six checks SUCCESS in the PR's `statusCheckRollup`.
- Gaps: the `UNVERIFIED` claim (a real long-running Board) is in Known gaps. No failed claim, no
  uncaptured pair, no `STALE` mark.
- Decisions: Human decisions match `02-answers.md` (core-choices); the intent has no `issue:` line.

## PR wording

Wording: Deliverables: "One fingerprint of the large project (median, warm cache): 22.248 s before, 0.020 s after." -> "One walk of the large project's planning files, to see whether anything changed (median, warm cache): 22.248 s before, 0.020 s after."
Wording: Test plan: "one fingerprint 0.020 s" -> "one walk of the planning files 0.020 s"
Wording: Impacts: "A scratch file added while a panel is open shows at the next opening." -> "A scratch file added while a panel is open shows at the next opening, or when the \"N files\" figure next moves."
