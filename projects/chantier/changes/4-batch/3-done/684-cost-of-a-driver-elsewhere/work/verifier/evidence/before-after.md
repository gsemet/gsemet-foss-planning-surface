# CR-684: before and after

- Before: base `origin/main`, `72474399ac441a3310a5037b345778944fc04070`.
- After: PR head `268c91a915080b6b57c90ebc2c2bd5215a4b8e60`.
- No screenshot: the change is in command text. Each side is command output.

## Pairs

| Before | After | What it shows |
| --- | --- | --- |
| `before-base-probe.log` | `after-head-probe.log` | The same real flow (a real Board, two real second clones "Mac" and "PC", made-up T3 Code stores and Claude transcripts). A CR held elsewhere goes from `unknown` and `context: not measured` to `at least $X (Mac, figures of HH:MM)` and a measured context. |
| `before-new-tests-on-base.log` | CI `just check` at the head (run 51862729739) | The new test file fails 11 of 11 on the base source. |
| none (nothing is kept for a Driver elsewhere on the base) | `after-closed-record.log` | Each CR's amount and cause in the closed record. |

The two probe logs differ in one more way: the base prices one CR less, so its budget is not
spent, it takes CR-110, and its final `close` is refused because CR-110 is still live.

## Reproduce

The script is `../flow.py`. It writes its throwaway world under `work/scratch/<side>`.

1. After: `<head worktree>/.venv/Scripts/python.exe -B flow.py h`
2. Before: create a detached worktree of `72474399` at `work/scratch/base` with
   `git worktree add --detach`, then run the same command with `b`.
3. New tests on the base: copy `test_driver_elsewhere_cost.py` from the head into the base
   worktree's `tests/`, set `PYTHONPATH` to the base `src`, run `pytest` on that one file.
