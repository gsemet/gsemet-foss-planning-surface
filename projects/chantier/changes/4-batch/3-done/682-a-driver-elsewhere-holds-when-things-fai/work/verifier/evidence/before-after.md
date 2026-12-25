# CR-682, before and after

Before: `abae30528555b4245a6c2e8c54379b23becdf86a` (CR-681's head, detached). After:
`0a335d73c33b9be0f5ddaeabf7b640a175d4bd11`. One Windows machine: a scratch repository, its Board,
and a second clone logged in with `login --environment Mac`.

## Pairs

| Claim | Before (`base-transcript.txt`) | After (`head-transcript.txt`) |
|---|---|---|
| C2 `--stop` | "end the `gate` command you started there" | "its Driver there runs gate CR-101 --stop" |
| C2 `--first` | exit 0, "nothing to move" | exit 2, names Mac: "nothing moved" |
| C5 status | `working on Mac`, nothing more | `heard 3 min ago`; `waiting: ..., since ... UTC` |
| C5 `next` | a `take --reclaim` item for the waiting CRs too | silent ones only, "message it" |
| Lease time left | `live until ... (renewed ...)` | `live until ..., 9 min left` |
| C6 clocks 7 min apart | no line | `clock: Mac is 7 min ahead` / `behind` on both sides |
| C7 hand-back | 0 journal lines | 1 `msg@1` line each; the watcher tells it (`head-watch.txt`) |

## In-process tests

`base-tests.log`: the head's `test_remote_driver.py` and `test_remote_seen.py` on the base give 11
failed, 21 passed (the cleanup line of C8, the hand-back's wake, the heard and clock lines).
`test_a_hand_back_from_the_main_machine_appends_nothing` passes on the base, as the opposite should.
`test_remote_steps.py` cannot be imported on the base (no `gate_step`, no `Folder`):
`base-tests-steps.log`.

## Reproduce

From this folder's parent, with the worktree's `.venv` Python; the base needs a detached worktree at
`work/scratch/b`.

- `python rig.py <head|base> build`, then `python rig.py <head|base> serve` as a background task.
- `python flow_seen.py <head|base> seen|blocked|ready`.
- `python rig.py head watch 5` for the watcher.
- `python rig.py <head|base> stopboard`.

## Not captured

- A gate run elsewhere, its kept result, `--resend` and the cleanup line by the real flow
  (C1, C3, C4, C8): the Mac worktree could not be read in the scratch folder, a Windows path
  length limit (`../../verify.md`, "Not proved by the real flow"). Proved in-process instead.
- No screenshot: the CR adds no visual element, only lines of text.

## The delta: one id per gate run (`36e8427`)

Before: `e2d61645` (the parent commit). After: `36e84274`. No worktree for the before:
`../old_gate_step.py` (`git show e2d61645:.../clients/gate_step.py`) is run into the imported module
by the plugin `../old_ids.py`. The tests are the head's in both.

| Case (in-process, second held fixed) | Before | After |
|---|---|---|
| Fail then pass, sent at once | events `['fail']`: the pass dropped | `['fail', 'pass']` |
| Fail then pass, both kept, then `--resend` | events `['pass']`: the fail overwritten | `['fail', 'pass']` |
| Gate and push test with `-p same_second` | `assert 0 == 4` | 1 passed |

`python -B ../run_with.py [-p old_ids] -q -n0 tests/test_remote_steps.py -k
two_runs_within_one_second` and `[-p old_ids] -p same_second ... -k
test_gate_and_push_run_on_the_machine`, from `skills/chantier/scripts/cli` in the worktree.
