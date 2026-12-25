# Verify CR-687, description pass: VERIFIED

Head: be72b3fcbd4f2894b73f4837e78fdd8b04f0c62c

open: none
Wording: 4 lines, at the end.

## Judged

Every claim below: judged at be72b3f, on the body posted on PR 733.

- `gh pr view 733 --json title,body,headRefOid,baseRefName`: `headRefOid` be72b3fcbd4f2894b73f4837e78fdd8b04f0c62c, base `chantier/batch-37/cr-681-...`, title `feat(brief): start a worker in one command and record its step`; body reads the same as `work/pr-body.md`.
- Render (read as Markdown source): headings, lists, the `text` fence and the one `<details>` fold are closed and separated by blank lines; every `<...>` placeholder is inside code; no image, no empty section, no `STALE` mark. No `issue:` line in the CR folder (`grep -i issue` on `intake/request.md`, `STATUS.json`, `summary.json`: nothing).

## Against the diff (`git diff 96330d3..HEAD`, 31 files)

- Summary and Deliverables: `verify.md` C1, C4, C5, C11, C12 (same head); `CONSTITUTION.md`, `docs/agents-and-models.md`, cards and help text are in the diff.
- Autonomous decisions: `cli.py` adds `"brief"` to `FULL_OUTPUT`; `brief_parts.py` gains `check_lease`, `take_note` (`work/coder/r1.md`: "`brief.py` stays within 400 lines"); `cr-driver.md` and `pruning-driver.md` keep the never-before-`handback` rule without the command; `topics/lost-silent.md` changed; `cr-path.md` names `round`, `gate`, `push`, `ship` and `brief` as recording; `test_help_topics.py`: `REFERENCES_TOTAL = 744_700` -> `744_800`.
- "Four scenario checks expected the earlier `handback` output": `work/gates/20261225-054744.log` lines 31 to 34 (next lines, release twice, blocked hand-back). Lines 29 and 30 are the two `workers:` checks, covered by the Changes bullet.
- Known gaps: the unmatched pair is `verify.md` C2. No `UNVERIFIED` claim, no `before-after.md`, no accepted failed claim.
- Human decisions: `02-answers.md`, "handover (2026-12-24)", and the specification's line 9.
- No delivered change left out: `playbook/context.py` and `--note` in the cards are the `brief --note` line, under the help text and cards deliverable.

## Stated proofs

- Local gates: `handoff CR-687`: `[x] long gate passed carried from c446ecf (clean rebase ...), across CR-677, CR-678, CR-679, CR-686, CR-681`; log `work/gates/20261225-124830.log`, pass at c446ecf.
- Evidence: `evidence/c13-real-run.txt` line 2: `head be72b3fcbd4f2894b73f4837e78fdd8b04f0c62c`.
- Review: `log CR-687`: `r4 inspector approved at 49c1c5551b...`, `r4 approved at 49c1c55, committed as c446ecf`; `work/inspector-r4.json` `APPROVE`. `git range-diff c446ecf~3..c446ecf 96330d3..be72b3f`: the three commits `=`, so the move to be72b3f is clean.
- Verified: `verify.md` `Head:` be72b3f, `log`: `verdict result=VERIFIED head=be72b3f...`.
- CI: `gh pr checks 733`: the six checks `pass` (run 51782759775).
- "New or changed tests" is unchecked, and no record of them failing on the previous code was found: left as is.

## pr-body.md

Wording: Test plan: "Local gates: `just scenario` passed on Windows, carried to `be72b3f` over a clean rebase" -> "Local gates: `just scenario` passed on Windows, carried from `c446ecf` to `be72b3f` over a clean rebase"
Wording: Test plan: "Review: approved, carried to `be72b3f` over a clean rebase" -> "Review: approved, carried from `c446ecf` to `be72b3f` over a clean rebase"
Wording: Human decisions: "The details follow the recommendations of the study of calls, on the project owner's word; no restatement was asked." -> "The details follow the recommendations of an earlier analysis of agents' command errors, on the project owner's word; no restatement of them was put to the owner."
Wording: Changes: "`commands/facts.py`, `commands/brief.py`, `playbook/choice.py`: the options of the `workers:` line" -> "`commands/facts.py`, `commands/brief.py`, `commands/brief_start.py`, `playbook/choice.py`: the options of the `workers:` line"
