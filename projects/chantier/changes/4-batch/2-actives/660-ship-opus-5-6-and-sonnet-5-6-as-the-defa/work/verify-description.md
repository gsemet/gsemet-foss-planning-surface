# CR-660 description check

Result: NOT VERIFIED
Head: 48bf917b84f70310042eb90ef1f1048a49dc2e44
Checked: the body of PR 698 as posted (draft), same text as `pr-body.md` but one trailing empty line.
Failed: the head moved past the body's proofs: it names `d1c7909`, the PR's head is `48bf917`.
The two failed items of the last check (removed Copilot names, short names) now hold.
The verdict command ran in the worktree, still at `d1c7909` (same tree as `48bf917`).

## Failed: head moved past the proofs (48bf917)

`gh api repos/gsemet/chantier/pulls/698`: head `48bf917b84f70310042eb90ef1f1048a49dc2e44`, updated
2026-12-23T21:49:52Z. `git ls-remote origin` gives the same head for the branch. The CR's log records no push
of it: its last `push` is `d1c79090` at 21:42:59Z. The worktree is still at `d1c79090`.
`git merge-base --is-ancestor d1c79090 48bf917b`: exit 1.

Nothing in the content changed: `git rev-parse d1c79090^{tree} 48bf917b^{tree}` gives
`19586d48f94ab4fb235a80981c6c890117bd8636` twice, and `git range-diff` shows the one commit as `=`.

Fix, text only: in the two image captions, their two alt texts and the five Test plan lines, `d1c7909` ->
`48bf917`, keeping "carried from `9279f80`".

## Removed Copilot names: holds (carried from 9279f80)

Reason: `git diff --stat 9279f80 48bf917b` over `playbook/`, `config`, `hosts` and `roles.yaml` is empty.
`verifier/names-head-base.log`, head runs:

- `claude-opus-5`, `claude-fable-5`: exit 2, ambiguous; `claude-opus-4.8-(fast-mode)`: exit 2, not valid;
- `kimi-k3`: exit 0, resolves to `kimi-k3.1-pro`;
- `gemini-4-argon`, `gpt-5.6-terra`, `grok-4.6`, `mai-code-1.1-flash`: exit 0, kept as written.

Blast radius, Changes, Impacts and Autonomous decisions say the same. The specification's sentence (line 80,
"still accepted as written on Copilot") does not hold; the body discloses it as open for the owner.

## Short names: holds (carried from 9279f80, same reason)

Same log: `opus` and `sonnet` start 5.6 on Claude Code. Impacts now limits the claim to Claude Code.

## The rest of the body

- Changed since the last completed check (`scratch/pr-body.checked-1.md`): the SHAs, the items above and the
  CI box. No other claim changed.
- Title and Changes: the CR's patch at `48bf917` is the one at `d1c7909` (range-diff above).
- Images: same four attachment URLs as the last check, not reopened (carried from 9279f80).
  `git diff --stat 9279f80 48bf917b -- docs` lists only `docs/planning-modes.md`, so both diagrams are unchanged,
  before (`1c95153`) and after.
- Renders: same sections and fold, no `STALE` mark.
- Review box: the log has the approval at `1c95153`, committed as `9279f802`, then the two moves to
  `e63a0c0` and `d1c7909`.
- CI box unchecked: `gh pr checks 698` at 2026-12-23T22:12Z shows 8 checks pending at the new head.

## Wording

Wording: Autonomous decisions: "the code is left as specified rather than changing how names resolve" -> "the code makes only the specified changes and does not change how names resolve"
Wording: Impacts: "On Copilot, a file naming `claude-opus-5`, `claude-fable-5` or `claude-opus-4.8-(fast-mode)` must be changed." -> "On Copilot, a file naming `claude-opus-5`, `claude-fable-5` or `claude-opus-4.8-(fast-mode)` must be changed, and one naming `kimi-k3` now runs `kimi-k3.1-pro`."
Wording: Known gaps: "The end-to-end scenario ran on Linux only, in the pipeline job." -> "The end-to-end scenario ran on Linux only, in the pipeline job (at `9279f80`)."
Wording: Test plan: "(carried from `9279f80`)" -> "(carried from `9279f80`: clean rebases, same patch)"
