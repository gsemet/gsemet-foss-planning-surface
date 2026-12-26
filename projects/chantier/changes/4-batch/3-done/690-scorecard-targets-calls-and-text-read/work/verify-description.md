# CR-690 description pass

Result: VERIFIED (the posted description of PR 746 passes; 3 wording items below)
Head: 6d443cd2bac4084634fe27b3d5702f63b0dfe77f
open: none

## Checks, all judged at 6d443cd2

- Posted text: `gh pr view 746 --json body,headRefOid`, compared by `python -I`: body equal to `work/pr-body.md` and to `work/scratch/pr-body.checked-1.md` (line ends aside); head 6d443cd2; no image, no `STALE`, no `UNVERIFIED` in the body.
- Rendering: `gh api repos/gsemet/chantier/pulls/746 -H "Accept: application/vnd.github.full+json" --jq .body_html`: every heading, list, the `<details>` fold and six checked boxes render.
- Against the diff: `git diff origin/main...HEAD`: `evals/README.md`, `evals/kit/cost-targets.json`, `evals/kit/cost_scorecard.py`. Each claimed change is there; none delivered is left out.
- Facts: C1 to C8 of `verify.md` and `work/verifier/evidence/`. No card read in runs 12 and 13: `compare-head.txt`, card 0 for every Driver, stack driver and Foreman of both.
- CI green: `gh pr checks 746`: six of six `pass`. Review: CR log, `r2 approved at 72474399, committed as 6d443cd2` and the move's approval at 6d443cd2. Verified: CR log, `verdict result=VERIFIED head=6d443cd2...`.
- Local gates "none": `AGENTS.md`, the PR's CI is the pre-push gate.
- Decisions: `02-answers.md` (targets-open, handover, defaults of the Chief of Staff), `work/coder/r1.md` and `r2.md`: none invented or dropped. No `issue:` line in the specification.
- Byte tests (Summary): read `test_brief_bytes.py` (`BRIEF_BYTES`, one cap per role's brief), `test_help_topics.py` (`TOPICS_TOTAL`, `REFERENCES_TOTAL`, totals of shipped files), `test_cr_path.py` (`PATH_CEILING`, one help page). Per agent only the brief is capped; "a brief alone" is loose, hence the first item below.

## Wording

Wording: Summary: "the byte tests cap a brief alone, so text moved from a brief to a help topic escaped them." -> "for a role, the byte tests cap only its brief (the others cap shipped files, not what an agent reads), so text moved from a brief to a help topic left that cap."
Wording: Deliverables: "is the one that stays in its place, unchanged." -> "replaces it, unchanged."
Wording: Human decisions: "without restating this change one by one" -> "for the batch as a whole; this change was not restated to the owner for approval"
