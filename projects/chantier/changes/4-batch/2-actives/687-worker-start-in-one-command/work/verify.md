# Verify CR-687: VERIFIED

Head: be72b3fcbd4f2894b73f4837e78fdd8b04f0c62c

open: none (C1 to C13 hold)
note: C10's clean-move `ship` stopped in the throwaway project on a path too long for Windows; it is proved by the CR's added test, run here (C10).
Wording: 4 lines, at the end.

## Base of the proof

- Judged SHA of every claim: be72b3f (PR 733 `headRefOid`, worktree HEAD, `git status --short` empty). Base: 96330d3 (CR-681), for before and after, run from `git archive 96330d3` (no worktree made).
- Long gate: `work/gates/20261225-124830.log`, first line `gate CR-687 branch chantier/batch-37/cr-687-a-worker-s-start-in-one-command-with-no- head c446ecfa729a5cb4bd5b2d7757b84069852368d7`, last `result: pass at c446ecfa...`; `handoff CR-687`: `[x] long gate passed carried from c446ecf (clean rebase onto chantier/batch-37/cr-681-...), across CR-677, CR-678, CR-679, CR-686, CR-681`.
- Forge check list at be72b3f (`gh pr checks 733`, run 51782759775): `just check` ubuntu, windows 1/2 and 2/2, `just eval-dry-run` ubuntu and windows, `just scenario` ubuntu: all `pass`.
- Probes: the worktree's real CLI on throwaway repositories under `work/scratch/v3` (own repository, HOME, CHANTIER_CONFIG_HOME, a `gh` that always fails), removed at the end. Logs in `work/verifier/`. No image was made.
- One check run here under the card's way out (the CR adds it): the single test named in C10. No suite, no gate.

## Claims

C1 PASS at be72b3f. `verifier/v-lines.log`: every cell (hosts t3code, claude, copilot x take, Driver's brief, round, handoff, queued handoff).
- T3 take, round, handoff, Driver's brief with no option or `--provider` alone: `workers: $CHANTIER brief <role> CR-101 --batch batch-01 --lease 1 --hold --provider <provider> --offered <provider>/<model> (roles: coder, conflict-resolver, debugger, inspector, investigator, verifier; provider and offered: your brief's `workers:` line, else `$CHANTIER host models`)`
- T3 Driver's brief with options (sonnet, opus, haiku passed): `... --lease 1 --hold --provider claudeAgent --offered claudeAgent/claude-sonnet-5-6 --offered claudeAgent/claude-opus-5-6 (roles: ...)`
- claude and copilot, all four places: `... --lease 1 --hold (roles: ...)`; `brief cr-driver --offered` exit 2 `--offered and --provider are for T3 Code only`. Queued CR: no `--lease`, no `--hold`.

C2 PASS at be72b3f. `v-lines.log`, 6 variants (shipped defaults with parent claudeAgent and codex, configured coder list naming a provider, Driver model naming a provider, inherit with a named parent, inherit with no `--provider`). The printed line, only `<role>` filled, run in Git Bash: exit 0 for each of the six roles, start block equal to the brief given the parent's whole `--offered` list.
- Edge, not a failure: when no offered pair matches any listed role (haiku alone) the line keeps the pair (`--offered claudeAgent/claude-haiku-4-5`), where the specification says unmatched pairs are left out; the coder brief then exits 2 `none of its models is available`, records nothing.

C3 PASS at be72b3f. `v-lines.log` `--provider` printed: claudeAgent (defaults), claudeAgent (parent codex, Driver on claudeAgent), claudeAgent (configured), codex (Driver on codex, parent claudeAgent), codex (inherit, parent codex), omitted (inherit, none passed).

C4 PASS at be72b3f. `v-steps.log`: `brief <role> CR-101 --lease 1` for each of the six ends `step: <role> recorded`; record `phase` = role; `STATUS.json` `phase` `coder r1`, `conflict resolver`, `debugger`, `inspector r1`, `investigator`, `verifier`; `status CR-101` shows `step: ...`. One `phase` event each; conflict-resolver's holds no head or base SHA.

C5 PASS at be72b3f. `v-steps.log`: each worker brief, and `--pass matrix`, without `--lease`: exit 0, 23 planning files same hash, no event, no `step:` or `context:` line. The test `test_brief.py` (`_state(...) == planning`) is kept; green in the CI jobs above.

C6 PASS at be72b3f. `v-steps.log`: `round` then `brief coder`: `step: coder, already recorded`, start time unchanged (aged to 2020 first), no `phase` event. `brief inspector` twice: one `phase` event, first start time. inspector, `round`, inspector: `['inspector', 'inspector']`. `--pass matrix`: event note `matrix probe`.

C7 PASS at be72b3f. `v-steps.log`: `phase coder` against `brief coder` with `--hold 80 --note`, `--hold`, `--note`, step new and already recorded: same note, same lease minutes (80, 45), same `context:` line. When the step was already recorded, `brief` journals the renewal as a `lease` event where `phase` writes a `phase` event, and records no second step.

C8 PASS at be72b3f. `v-steps.log`; each: empty stdout, planning folder and record unchanged, no worker brief file.
- `--lease 9` exit 3 `claim lost: CR-101 was taken again (lease 1)...: nothing recorded`
- queued CR-102 exit 2 `CR-102 is queued: no Driver to record a step`; after `handback blocked`: `CR-101 is blocked: no Driver to record a step`
- `--hold 91`, `--hold 0` exit 1 `hold --minutes is a whole number from 1 to 90`
- `--offered codex/unlisted` only: exit 2 `role "coder": none of its models is available`
- `--hold`/`--note` without `--lease`: `--hold needs --lease <n>`; `--lease` with no unit: refused; blank `--note`: exit 1
- cr-driver, foreman, chief-of-staff, spec-writer, spec-critic, retro-critic, demo-driver: `--hold is for a worker a Driver starts only, not <role>` (same for `--note`, and `--lease` outside cr-driver)

C9 PASS at be72b3f. `v-lines.log`, 36 runs: the lines above `=== start` are identical with and without `--lease`; `step:` comes below. `v-flow.log`: `step: coder recorded`, then `off chain: head 9038ad6 lacks CR-101's head d9b09ae: ...`, then `context:`, the `off chain:` line being the one `phase` prints.

C10 PASS at be72b3f.
- By hand: `v-flow.log`, `phase` coder, inspector, review, rebase, pr, ci, verifier, coder with `--hold --note`, release: same exit, output, events and recorded step on head and base.
- After `phase rebase`, `brief conflict-resolver --lease 1` writes one `phase` event, no head, no base SHA (`v-flow.log`).
- The clean move: in the throwaway project `git rebase -q origin/main` exit 128 `fatal: failed to stat 'e10ecd281f286883ec00400c36bab4f2fb5eb1d2...f918a2c68f21855358c7565f7b1a520be1a9112b': Filename too long`; a second run without the rebase, `ship CR-101` exit 4 `error: git rev-list --count 3ef1d72bf97179c6b0dbfec9b0ac5128ea9d9a23..e72fe89180f3e1edb75b6c09169a62253679ef3a: fatal: failed to stat '3ef1d72bf97179c6b0dbfec9b0ac5128ea9d9a23..e72fe89180f3e1edb75b6c09169a62253679ef3a': Filename too long`. No shorter folder was used; `v-flow-long-path.log`. That `rev-list` call (`commands/carry.py`) is not changed by this CR.
- Proof instead: `.venv/Scripts/python.exe -m pytest "tests/test_brief_step.py::test_a_workers_step_after_phase_rebase_keeps_the_recorded_state_of_the_move" -p no:cacheprovider` at be72b3f: `1 passed in 133.13s` (it runs `phase rebase`, `brief conflict-resolver --lease`, a context move, then asserts `ship` says `no new inspector is owed (clean move)`).

C11 PASS at be72b3f. `v-hand.log`, 21 cases (claude, copilot, t3code x Foreman, direct x ready, blocked, `--no-pr`; three releases), each also on the base. Accepted: `next: ...` then the shipped `driver-hand-back` row exactly as `host` prints it, plus `driver-messages-steering-direct` in direct mode only; everything above is what the base prints. Refused (`--lease 9`): non-zero, empty stdout. Sample: `[driver CR-101→foreman] hand-back blocked stuck` / `next: send the hand-back line above to the Foreman; nothing else is due from you` / `driver-hand-back: A Driver's final report to a Foreman's Desktop session (proved)`.

C12 PASS at be72b3f. `verifier/v-cards.log`: `grep -rnE "phase <cr>" skills/chantier/references` gives only the review step (`cr-path.md:41`), the rebase (`:48`), the release steps (`release-driver.md:5`) and the general rule (`cr-path.md:11`); the matrix probe is `brief verifier <cr> --pass matrix --lease <n> --hold`. `host driver-hand-back` remains only in `concepts.md:109` (means of messaging), `handback-refused.md`, `steering-messages.md`: none at a Driver's end; cr-driver and pruning-driver now say "then do what it prints". No `study-driver.md` exists (`ls`).
- Known difference judged: the specification lists `pr` and `ci` among steps only `phase` records; `push` records `pr` (`v-flow.log`: `push records step pr`) and `ship` records `ci` (scratch `events.jsonl` of a shipped case: `"kind": "phase", ... "phase": "ci"`). The cards follow the commands; not a failure.

C13 PASS at be72b3f. `evidence/c13-real-run.txt` (redone; paths masked): `take`, `brief cr-driver` with T3 options, the Driver's brief `workers:` line, `round`, that line for coder then inspector, `handback blocked`, `log CR-101`, each exit 0. `brief coder`: `step: coder, already recorded` (`round` recorded it); `brief inspector`: `step: inspector recorded`; log: `driver round round=1`, `driver phase phase=inspector`; no `phase` command run.

## pr-body.md

Wording: Autonomous decisions: "went from 740300 to 740400" -> "went from 744700 to 744800"
Wording: Changes: "the checks follow the new output and the step `brief` records." -> "the checks follow the new `workers:` line and `handback` output."
Wording: Autonomous decisions: "The lease check and the note handling moved to `brief_parts.py`" -> "The lease check and the read of `take`'s note moved to `brief_parts.py`"
Wording: Known gaps: "- **UNVERIFIED:** no behaviour check of the specification has run on the final head." -> ""
