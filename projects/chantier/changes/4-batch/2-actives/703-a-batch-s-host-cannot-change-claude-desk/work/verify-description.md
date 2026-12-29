# CR-703: description pass on PR 766, as posted

Result: NOT VERIFIED
Head: 8a783c2c4e3ba159ba10bf9b8d74b1089d465e90
Failed: D1 (claim "a decision is invented or dropped"): "## Human decisions" lists three decisions the user did not take.
Wording: 1, below.
open: D1

## D1: FAILED at 8a783c2

Posted under "Human decisions": the move at the Foreman's claim with no new command; Claude Code and
T3 Code both ways, Copilot neither; old Drivers, direct mode and model lists out of scope.

- `cat 02-answers.md`: those three are under "Scope (Fable advisor, accepted by the Chief of Staff)"
  and "After the spec critic (settled by the Chief of Staff, 2026-12-28)". The only word of the user
  there: "marked for the running batch from the Board, after their standing word that only impactful
  questions come to them, the rest settled with a Fable advisor."
- `cat intake/request.md intake/trial-result.md`: the user's words there report the bug and ask why
  such a batch cannot be resumed on T3 Code. None of the three choices.
- `chantier log CR-703`: no approval or answer by the user on this CR.
- `references/topics/pr-template-body.md`: "Human decisions" is "The user's decisions that shape the
  change"; "Autonomous decisions" is "Decisions taken without the user, with the reason".

Fix: move the three bullets under "Autonomous decisions", with the reason "not put to the user, who
asks for impactful questions only; settled with an advisor". "Human decisions" then holds only:
"The user added this change to the running work and left the questions of scope to an advisor."

## Wording

Wording: Deliverables: "Both only read." -> "Neither changes the batch's record; a direct batch keeps its own host."

(CONSTITUTION.md `brief` and docs/hosts.md at head: `brief` still writes the brief file, records no
host, and a direct batch keeps the batch's host.)

## Checked and holding, at 8a783c2

- Posted body: `gh pr view 766 --json body,headRefOid` equals `work/pr-body.md`
  (`diff`: `same`); head is 8a783c2c4e3b..., not moved. Sections and the fold are well formed, no
  image, no `STALE`, no user name or home path in the text. "Issues References" left out: origin is
  verbal (`summary.json`), no `issue:` line.
- Against the diff (`git diff --stat origin/main...HEAD`, 31 files, and the code and docs diffs): the
  four deliverables, the four Changes bullets, both Autonomous decisions (`rails_idle.py` drops
  earlier stints' T3 Code threads; `docs/tutorial-claude-code.md`, `docs/use-cases.md`).
- Table: `work/verifier/evidence/before-after.md`, all four rows, at 27bee4c and 8a783c2.
- Blast radius: `core/record_base.py:13` `extra="allow"`, so a reverted version keeps a record with
  claim `host`; same-host figures are C8 of `work/verify.md`.
- Known gaps: the UNVERIFIED line is the one `work/verify.md` declares; Chief of Staff cost is read
  by `d.host` (`commands/cost/chief.py:204-239`, read, not run); invalid configuration is C7;
  Drivers left on the old host are the specification's "Out of scope" and docs/hosts.md.
- Test plan: new tests fail on the base (`work/verify.md`: `20 failed, 53 passed`); gate log
  `work/gates/20261229-024717.log` first line `head 8a783c2c4e3b...`, last `result: pass at
  8a783c2c...`; evidence file as above; `chantier log CR-703` `r3 inspector approved at 51d3b375,
  committed as 8a783c2c...` and `verdict result=VERIFIED head=8a783c2c...` (the full pass). "CI
  green" unchecked, as intended.
