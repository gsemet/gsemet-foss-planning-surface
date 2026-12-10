# CR-603 before and after

No visible change (one test file), so no screenshot: the pairs are test runs.

Before: base `511b6e37c2515fd930d42cfe97c93a12e2f272fa`, in a detached worktree (removed after).
After: pushed head `67b66761ca6d18fd6005c9fb94106aec7286ab46`.

Command, from a PowerShell with `NO_COLOR` set or removed:
`uv run --locked --project <tree> python -m pytest <tree>/skills/chantier/scripts/cli/tests/test_live_ready.py -q`

| shell | before (511b6e3) | after (67b6676) |
| --- | --- | --- |
| `NO_COLOR=1` | 2 failed, 38 passed | 40 passed |
| `NO_COLOR` unset | 40 passed | 40 passed |

Guard probe (head `67b6676` with the `no_color=False,` line removed, `NO_COLOR` unset):
2 failed, 38 passed.
