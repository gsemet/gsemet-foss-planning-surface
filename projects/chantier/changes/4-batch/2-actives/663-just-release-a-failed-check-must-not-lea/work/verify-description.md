# CR-663 description pass (PR 703 as posted)

Result: NOT VERIFIED
Head: 0a63aabfeda52df831fc85e6539c2b6c85307ae9
failed: 1. "Known gaps": "which other work is stacked on" (nothing is stacked on this PR)
Wording: 4, below. Everything else in the body holds. CI left unchecked and unjudged, as asked.

## 1. FAILED: "no local Windows run was made for this PR, which other work is stacked on"

SHA 0a63aabfeda52df831fc85e6539c2b6c85307ae9.

- `gh pr list --state all --base <this PR's branch>` -> `[]`.
- `gh pr list --state open`: #703 and #700 (CR-659) are both based on CR-661's branch; #698 is on
  CR-659's. None is on #703's.
- `git branch -a --contains 0a63aab` -> this CR's branch only, local and remote.
- `git ls-remote --heads origin "chantier/batch-37/*"`: no other head is built on it.

No proof in `verify.md`, the gates or the evidence says work is stacked on this PR, and the forge
says none is. It matters: it reads as the reason the Windows run is not owed, and the project's
stack rule asks it of the CR on top. The first half of the sentence holds (`ci.yml`: `scenario`
runs on `ubuntu-latest` only; no gate entry in the CR's log).

Fix: "- The scenario runs in CI on Linux only; no local Windows run was made for this PR."
If a CR is meant to join on top of this one later, say that as a plan, not as a fact.

## 2. Renders; posted text is the local file

SHA 0a63aab. `gh api repos/gsemet/chantier/pulls/703` (full+json): head 0a63aab; body equal to
`work/pr-body.md` and `work/scratch/pr-body.checked-1.md`; HTML has 9 headings, 1 fold, 6
checkboxes, 20 list items, no image, no literal `##` or `**`. Title equals the commit subject.

## 3. Body against the diff

SHA 0a63aab. `git diff <CR-661 branch>...0a63aab` and the PR's file list (7 files): every claimed
change is there, none delivered is unmentioned. `range-diff` `3def993` -> `0a63aab`: `=` (clean
rebase), so the proofs of `verify.md` carry. `ci.yml` runs `check` (lint, test) on every
`pull_request`, so "the release PR's CI runs them on the bumped commit" holds.

"A failed write ... puts HEAD's version back": `verify.md` had commit, staging and Ctrl-C only.
Probed now with `verifier/write_fail.py` (throwaway clone, removed): `.claude-plugin/plugin.json`
read-only, `commit-release` -> exit 1, `[Errno 13] Permission denied: <clone>/.claude-plugin/plugin.json;
version 0.19.0 was put back`, no tracked file changed, HEAD unchanged.

## 4. Test plan boxes and decisions

- Tests: `verify.md` claim 1. Evidence: `verifier/evidence/before-after.md`. Verified: log `carry`,
  `verdict_from=3def993`.
- Review: log note "r1 inspector approved at 4430b71b...". The reviewed diff
  (`scratch/inspector-diff-1.patch`, which also holds CR-661's files) has, for this CR's files, the
  same added and removed lines as `0a63aab`.
- Local gates "None": the project rule (the PR's CI is the pre-push gate).
- Decisions match the spec and D1; brief bytes 7,734 and 7,960: `verify.md` claim 9. No
  `UNVERIFIED` claim, no uncaptured pair, no `issue:` line, no `STALE` mark.

## Wording

Wording: Blast radius: "The maintainers' release path only; a plain `git revert` restores the previous recipe." -> "The maintainers' release path, and one new rule in the Release Driver's card, which every project's release reads; a plain `git revert` restores both."
Wording: Test plan: "- [x] Evidence: before at `40216bd`, after at `0a63aab` (carried from `3def993`)" -> "- [x] Evidence: before at `40216bd`, after at `0a63aab` (carried from `3def993`: clean rebase)"
Wording: Test plan: "- [x] Verified at `0a63aab` (carried from `3def993`)" -> "- [x] Verified at `0a63aab` (carried from `3def993`: clean rebase)"
Wording: Impacts: "" -> "Tried on Windows in throwaway clones: the dry run lists the new order under PowerShell and `sh`; invalid notes stop the run before `lint`; a run killed during `test` leaves the tree and version unchanged, where the previous recipe left 48 version files bumped."
