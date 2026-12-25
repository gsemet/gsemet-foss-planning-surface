# CR-686 verification (description pass, PR 730 as posted)

Result: VERIFIED
Head: 411c0a2404ee9b2405f7c1301b8d6771339e39d2
open: none
Wording: 5, below

## What was checked

All judged at 411c0a2, on the body `gh pr view 730` returns (kept: `verifier/posted-body.md`). `diff -Bw --strip-trailing-cr` of it against `scratch/pr-body.checked-1.md` and `pr-body.md`: no difference. `headRefOid` and the worktree's HEAD are both 411c0a2404ee9b2405f7c1301b8d6771339e39d2, the worktree clean: the head has not moved past a proof.

### Renders

`gh api repos/gsemet/chantier/pulls/730 -H "Accept: application/vnd.github.html+json" --jq .body_html`: headings, lists, two text code blocks, one `details` fold holding Changes to Test plan, six checked task boxes, Internal references last and outside the fold. No image, so no image look. No empty or "None" section.

### Against the diff (`git diff <CR-679 branch>...HEAD`, 6 files, 3 commits)

- Deliverables, Changes, Impacts match: the card's parenthesis (`spec-writer.md`, the only card line changed), `commands/help.py` (topic, else command from `chantier.cli._parser`, else unknown; `_commands()` only when a name is not a topic), `declare/help.py`, `CONSTITUTION.md`. Behaviour as claims C1 to C8 of `verify.md`. No delivered change is left out.
- "The card grows by 58 bytes": `git cat-file -s` gives 2209 on the base, 2267 at the head.
- Before and after text of `help lease nope leese`: the same lines as `verifier/evidence/before-after.md`.

### Stated facts

- Summary, "most often the name of a CLI command": study `1-inbox/help-topics-by-real-use/work/study-report.md` line 94, "166 of the 234 unknown names are names of CLI commands"; the rest of the Summary is the specification's Goal.
- "0.77 instead of 0.6 ... the looser one guessed unrelated names": `verifier/desc.py` on the head's topics and commands: `nope: 0.6 ['open', 'note'] | 0.77 []`, `other: 0.6 ['watcher', 'note', 'order'] | 0.77 []`, `leese: 0.6 ['lease', 'release', 'rules'] | 0.77 ['lease']`. 0.6 is difflib's default, which the removed code used.
- "the existing test file is at the size limit": `test_help_topics.py` is 400 lines on the base, `MAX_FILE_LINES = 400` in `test_code_targets.py`, whose `SCOPE` holds the tests; 384 at the head (wording below).
- "The size figures are not raised": claim C10 of `verify.md`.
- Known gaps: `chantier help summary set` at the head prints `summary --help`, then `no topic or command: set (did you mean seat?); ...`. `verify.md` has no `UNVERIFIED` or failed claim; `before-after.md` names no pair left uncaptured.

### Test plan boxes

- New tests: `verifier/tests-base.log` ends `7 failed, 1 passed`; the one passing is the `--for` refusal (`verify.md`, Tests).
- Local gates: `gates/20261225-035428.log`, first line names head 411c0a2404ee..., last `result: pass at 411c0a2404ee...`. Its three WARN lines are time budgets, not failures.
- Evidence: `before-after.md` names base 68cc7eb and head 411c0a2.
- Review: CR log, `r3 approved at 83e622b, committed as 411c0a2` (after `r3 inspector approved at 83e622b`).
- Verified: `verify.md`, `Result: VERIFIED`, `Head: 411c0a2404ee...`.
- CI green: `gh pr view 730 --json statusCheckRollup` at that head, 6 of 6 `SUCCESS`.

### Decisions and references

Human decisions is the owner's answer in `02-answers.md`. Autonomous decisions matches the defaults there (exit 0 and 2), D3 of the specification and the coder's notes; none invented or dropped. No `issue:` line in the specification. No internal reference in the title or body outside Internal references.

## Wording

Wording: Deliverables: "before (exit 2, nothing printed)" -> "before, at `68cc7eb` (exit 2, nothing printed)"
Wording: Deliverables: "After (exit 0)" -> "After, at `411c0a2` (exit 0)"
Wording: Deliverables: "No screenshot: the output is plain text." -> ""
Wording: Autonomous decisions: "the existing test file is at the size limit of test files" -> "the existing test file was at the 400-line limit of test files"
Wording: Test plan: "the new `test_help_names.py` over the previous `help.py`: 7 failed, 1 passed" -> "at `411c0a2`, the new `test_help_names.py` over the `help.py` of `68cc7eb`: 7 failed, 1 passed"
