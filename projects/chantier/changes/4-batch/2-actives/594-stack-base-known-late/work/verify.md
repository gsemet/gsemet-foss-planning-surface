# CR-594 verification

Head: cc8d0e467a132f2bdc476ddca095fab5e953e246

Every claim below was judged at a4b3388 (`git rev-parse HEAD` in the worktree, clean tree). The real-flow
runs used the CLI at that head (`uv run --no-sync --project <worktree> chantier`, checked:
`chantier.__file__` is the worktree's `src`), run inside scratch projects under `work/scratch/`
(their own git repositories, each with a bare local remote) through `verifier/ch.sh`, never with
`--project` at the live planning folder. A PR link `https://forge.invalid/...` stands for the forge:
`ship` reads it, fails (`base ? (not read ...)`) and goes on, so no real forge was reached. Where a
state cannot be reached by commands alone, the scratch record was edited by `verifier/edit_record.py`
(as the tests' `World.edit`), each edit printed in the evidence. Scratch projects removed at the end.
Transcripts: `verifier/evidence/flow.txt` (stack batch), `verifier/evidence/modes.txt` (series and
parallel). Setup in the stack scratch: CR-101 (A) committed, pushed and shipped at bd0bfc7;
CR-102 (B) committed on main (head 6e8b51e, later 56c9b94), `merge-base --is-ancestor bd0bfc7 HEAD`
exit 1; CR-103 (C) a third CR.

## Part 1: one read, three cases, ship's rule (a4b3388)

- Lacks: section 2 to 4 of flow.txt, e.g.
  `off chain: head 56c9b94 lacks CR-101's head bd0bfc7: rebase onto chantier/batch-01/cr-101-cr-a at your rebase step, before the long gate and the push (ship refuses it) (help retake-stack)`.
- Moved (section 7): A amended to 9570cdd and pushed, not shipped; C rebased onto it.
  `chantier note CR-103 x` -> `off chain: CR-101's branch moved since its last ship (bd0bfc7 -> 9570cdd): it ships first; ship refuses until then (help retake-stack)`.
- Unreadable (section 10): A's recorded head set to fff...f in the scratch record.
  `chantier note CR-102 x` -> `off chain: git cannot read CR-101's head fffffff: fetch (help retake-stack)`.
- Same rule as ship: `refuse_off_chain` now calls `off_chain_case` (diff of `commands/chain_check.py`);
  at each state the line and `ship`'s refusal agree (lacks, moved, unreadable: sections 4, 7, 10).
- Any other failing read gives no line and the command succeeds (section 11): B's worktree recorded
  at `C:/gone/nowhere`: `note CR-102` -> `ok`, no line, exit 0; `phase CR-102 rebase` -> `ok`,
  `chain base: ...`, exit 0. Journal unreadable (a Windows byte-range lock held on
  `forge-journal.jsonl` by `verifier/locked_journal.py`, probe: `PermissionError: Permission denied`):
  `note CR-102` -> `ok`, no line, exit 0; lock released -> the line again. (A folder in the
  journal's place is read as "no journal", by design of `journal.read`: the line still printed.)
- Read-only: the code fetches nothing (`off_chain` runs `rev-parse`, `merge-base --is-ancestor`,
  `cat-file -e`), records nothing; the ship refusal at the same state left `batch.json` and
  `events.jsonl` byte-identical (sha256 before/after equal, section 4).

## Part 2: where the line prints (a4b3388)

- `round CR-102`, `note CR-102`, `phase CR-102 coder`, `phase CR-102 rebase`: the line, exit 0 (section 2).
- `gate CR-102 ok` (section 4): the line printed first, `pass python -c pass at 56c9b94`, the line
  again among the end lines, exit 0; the log holds it after its first line; the event is
  `"kind": "gate", "result": "pass", "head": "56c9b94..."`.
- `gate CR-102 bad` (failing command, section 9): the line at the start and at the end, `FAIL`, exit 4
  (the failed-gate code, as the first `mv` attempt of section 8 with no line also exited 4).
- Stack moving during a gate (section 8): order A C B (B under C, which has no recorded head: B on
  the chain); the gate `mv` runs `stack CR-101 CR-102 CR-103`; output: `pass ...`, then the line
  once at the end; its log holds no `off chain:` line.
- `push CR-102` (section 4): `pushed chantier/batch-01/cr-102-cr-b at 56c9b94 (new branch on origin)`
  then the line, exit 0.
- Head on the chain (section 6, C rebased onto bd0bfc7, `merge-base` exit 0): `round`, `note`,
  `phase rebase`, `next`, `gate`, `push`, `stack`: no `off chain:` line.
- A CR placed after its first ship (the CR-516 order): not replayed by commands here (B was
  never shipped before `stack` placed it); proved by the passing test
  `test_a_cr_placed_after_its_first_ship_hears_it_at_its_next_note` (run below). Section 8 shows the
  close real case: `stack` placing B above A while B works, then B's next command prints the line.

## Part 3: chain base at the rebase (a4b3388)

- Placed: `phase CR-102 rebase` -> `ok` / `chain base: chantier/batch-01/cr-101-cr-a` (section 2).
- Not named by `stack`: `phase CR-103 rebase` -> `not placed yet: the base may change` (section 5).
- Reordered A C B: `phase CR-102 rebase` -> `chain base: chantier/batch-01/cr-103-cr-c` (section 5).
- Live start branch (section 13, stacked flags cleared, B's `start_on` = A's branch in the scratch
  record): `chain base: chantier/batch-01/cr-101-cr-a`; `start_on` cleared too ->
  `not placed yet: the base may change`.
- No `; PR` tail in any `chain base:` line; the code path reads `_place_base` + `branch_ref`, no
  `_base_of`, no forge (test `test_the_rebase_phase_tells_the_chain_base` asserts no forge call).

## Part 4: next (a4b3388)

- In round (head = round's head): in-round words unchanged (section 2, `next CR-102`).
- Dirty: `next: commit the worktree's changes: ...` (section 3).
- Committed, lacks: `next: rebase onto chantier/batch-01/cr-101-cr-a (the head lacks CR-101's head bd0bfc7)` (section 3);
  the same in the `next:` lines of `gate` and `push` (section 4).
- Moved: `next: wait for CR-101's ship` (section 7).
- Unreadable: `next: fetch (git cannot read CR-101's head fffffff)` (section 10).
- On the chain: gate step words (section 6, C: `next: push CR-103 ...` after its gate).

## Part 5: stack's ready-made message (a4b3388)

- Lacks, working: `stack CR-101 CR-102` -> `stack order: CR-101 → CR-102` /
  `send to the steering session: [foreman→driver CR-102] note rebase: stacked on CR-101` (section 1);
  `stack CR-101 CR-103 CR-102` -> the line for CR-103 (section 5).
- Holds the head (section 6), moved case (section 7), B `ready` (section 12): `stack order: ...` only.

## Ship's refusals unchanged (a4b3388 vs origin/main af9f3ec)

- Strings of `refuse_off_chain` on origin/main and at head compared (`git show origin/main:...`):
  identical texts for the three refusals.
- Real flow: `ship CR-102` -> `error: CR-102: branch not based on CR-101's head bd0bfc7: rebase onto chantier/batch-01/cr-101-cr-a, push, ship again; nothing recorded`, exit 2;
  moved: `error: CR-103: CR-101's branch moved since its last ship (bd0bfc7 -> 9570cdd): it ships first, then ship again; nothing recorded`;
  unreadable: `error: CR-102: git cannot read CR-101's head fffffff: fetch, then ship again; nothing recorded`.

## Series and parallel: no line (a4b3388)

`verifier/evidence/modes.txt`: in a series batch (A shipped and set ready, B taken, B lacking A) and
a parallel batch (A shipped, B lacking A): `round`, `note`, `phase rebase`, `next`, `gate`, `push`
print no `off chain:` and no `chain base:` line, exit 0; in series `ship CR-102` still refuses
`branch not based on CR-101's head cab8d90`.

## Part 6: cards (a4b3388)

`git diff origin/main...HEAD -- skills/chantier/references`:
- `topics/cr-ship.md`, "Then `rebase`" bullet: one clause added: `$CHANTIER phase <cr> rebase --lease <n>` first: a `chain base:` it prints replaces the base `take` printed, for the rebase and for the PR; no other change.
- `topics/retake-stack.md`: first bullet gains "an `off chain:` line"; new bullet on what the line means and the rebase step.
- `topics/stack-restack.md`, "Who moves a branch": the `[foreman→driver <cr>]` line passed to the steering session (`host driver-messages-steering-direct`).
- `topics.json`: `retake-stack` trigger gains "an `off chain:` line"; `help retake-stack` at head prints it.
- No change to `cr-driver.md`, the floor or agent files (diff stat: 14 files, none of them).
- Observation, not a fault (spec part 6 asked for that clause only): cr-ship's later bullet still
  says "The PR's base is the `base` `take` printed, never another".

## Tests (a4b3388)

`uv run --no-sync python -m pytest -q skills/chantier/scripts/cli/tests/test_chain_lines.py skills/chantier/scripts/cli/tests/test_help_topics.py`
-> `55 passed in 274.31s`.

## Gates

- CI at a4b3388 (`gh api .../commits/a4b3388.../check-runs`): 8 runs, all `success`, `just scenario (ubuntu-latest)` included.
  (The Driver's note says "all 9 checks pass"; the forge lists 8.)
- Before first push at d8fba39: `just check`: pass; `just eval-dry-run`: pass (Driver's notes, `handoff CR-594`).
- Long gate `scenario`: carried from c839cba: clean rebase onto main; log `20261209-113832.log` first line
  `gate CR-594 branch chantier/batch-34/cr-594-a-stacked-cr-is-told-its-chain-base-befo head c839cba2a23db4113b140ec4b7ffab64ffb0e7ba`,
  `result: pass at c839cba...`; `git range-diff` shows `c839cba2 = a4b33884` (same patch).

## PR description (as posted, read at a4b3388)

Renders (mermaid, sections, fold); matches the diff; decisions match `02-answers.md` as the spec lists them; Known gaps lists the unverified claims.
- Wording: Test plan: "CI green at `c839cba`" -> "CI green at `a4b3388`"
- Wording: Test plan: "[ ] Verified at `<sha7>`" -> "[x] Verified at `a4b3388`"
- Wording: Known gaps: "Unproven at the pushed head until the Verifier's pass: **UNVERIFIED:** all claims above." -> ""

## Planning folder

All commands ran in scratch projects; `git -C <surface> status --porcelain projects/chantier` printed nothing after the runs. No background task started.


## Restack delta a4b3388 -> cc8d0e4 (judged at cc8d0e4)

The branch was restacked on origin/main 0fcc7bc (CR-590 merged). Command:
`git range-diff a4b3388~1..a4b3388 0fcc7bc..cc8d0e4`: the commit differs only in the context of
`commands/driver.py` (an import line that CR-590 added around the CR's import) and in
`tests/test_help_topics.py` (the size figures: cr-ship 3705, retake 7309, retake-stack 2183,
stack-restack 3778 kept; the others rebased on main's values). No other hunk of the CR changed.
Because of that, every claim of Parts 1 to 5 and the cards claims below are carried from a4b3388:
`carried from a4b3388: the CR's own diff is the same patch, rebased`.
Re-run at cc8d0e4: `python -m pytest tests/test_help_topics.py tests/test_chain_lines.py
tests/test_stack_chain.py tests/test_next_advice.py -q` -> `127 passed in 218.83s`.
Gates at cc8d0e4: `gh pr checks 603` shows eval-dry-run (ubuntu) pass, the other jobs and
`just scenario (ubuntu-latest)` still pending when read; the handoff's last gate log
(20261209-130839.log, first line names head 4393106, ends mid-run waiting on CR-596's gate) holds no
pass at cc8d0e4. The long gate has no pass at this head: a gate run of the Driver may be in
progress, so I did not start a second one. The Driver owes it before `handback ready`.

VERIFIED
