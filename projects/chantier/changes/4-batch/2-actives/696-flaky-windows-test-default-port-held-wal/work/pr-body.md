## Summary

`test_a_default_port_held_walks_to_the_first_free_port_above_it` failed once in the Windows CI and passed on the re-run, with no fault in the change under test. The test helper `_hold` let the system pick its ports, then expected the port right above them to still be free when the board bound it. Windows gives out dynamic ports one after the other, so another program could take that port first.

## Deliverables

`_hold` now draws its run of ports from 20000-29999, outside the range the system hands out by itself, at a random start. Every bind, the first included, is retried on another start when a port is taken or refused. The test's cases and assertions are unchanged.

## Blast radius

- **1**: one test helper; a plain `git revert` restores the previous behaviour.

Grade: 1

## Known gaps

- **UNVERIFIED:** a program that asks for one fixed port of 20000-29999 exactly while the test runs, or a second worker drawing an overlapping run at the same moment, can still take the free port. This is rare and is not the race fixed here.
- **UNVERIFIED:** a service already listening on all interfaces on the drawn free port is not detected by the helper and would still fail the test, rarely.

<details>
<summary>Details</summary>

## Changes

`skills/chantier/scripts/cli/tests/test_board_web_commands.py`: `_hold` (and `import random`). Its signature and result are unchanged. The board's code is not touched.

## Human decisions

- The scope is to make the named test reliable without weakening what it proves.

## Impacts

The named test no longer depends on what else opens ports on the machine while it runs.

## Test plan

- [x] No behaviour change
- [ ] Local gates at `2e01340`: the scripted scenario on Windows, running
- [ ] Evidence
- [x] Review: approved at `2e01340`
- [ ] Verified at `2e01340`
- [ ] CI green at `2e01340`

</details>

## Internal references

CR-696, batch-37.
