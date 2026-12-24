# CR-660 description check

Result: VERIFIED
Head: 48bf917b84f70310042eb90ef1f1048a49dc2e44
Checked: the body of PR 698 as posted (draft), same text as `pr-body.md` but one trailing empty line.
open: none
The failed item of the last check (head past the body's SHAs) now holds. No new wording line.

## Head matches the proofs (48bf917)

`git rev-parse HEAD` in the worktree, `git ls-remote origin` for the branch and `gh pr view 698` all give
`48bf917b84f70310042eb90ef1f1048a49dc2e44`. The body names `48bf917` in the two captions, the two alt
texts, Known gaps and the five Test plan lines; the other SHAs are `9279f80` (carried from) and `1c95153`
(before).

"Carried from `9279f80`: clean rebases, same patch": `git range-diff 1c95153..9279f80 48bf917~1..48bf917`
gives `1: 9279f802 = 1: 48bf917b`. The log has the approval at `1c95153`, committed as `9279f802`, the
`VERIFIED` verdict at `9279f80`, then the moves to `e63a0c0`, `d1c7909` and `48bf917` (`ship`, 22:44:52Z).

## CI box and the macOS gap (48bf917)

`gh api repos/gsemet/chantier/commits/48bf917b.../check-runs` at 2026-12-23T23:19Z: seven runs
`completed success` (`just check` ubuntu, windows 1/2 and 2/2, macos 2/2; `just eval-dry-run` ubuntu and
windows; `just scenario (ubuntu-latest)`), and `just check (macos-latest, 1/2)` `queued`. The box is
unchecked, and both its line and Known gaps say so.

## Interdiff since the last check

`git diff --no-index scratch/pr-body.checked-3.md pr-body.md`: the SHAs, the carried reason, the macOS gap
and two wording lines (Autonomous decisions, Impacts). The Known gaps scenario line is unchanged and holds
at `48bf917` (the scenario job above).

- `kimi-k3` now runs `kimi-k3.1-pro` (Impacts): carried from 48bf917, last check: same head.

## Carried

- Removed Copilot names, short names, title, Changes, Blast radius: carried from 48bf917, the same head as
  the last check.
- Images: same four attachment URLs, not reopened (carried from 9279f80). `git diff --stat 9279f80 48bf917
  -- docs` lists only `docs/planning-modes.md`, from the base, so both diagrams are unchanged.
- Renders: same sections and fold, no `STALE` mark.
