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
- **UNVERIFIED:** the scripted scenario has not passed in a single run on Windows at `2e01340`. A first run, with nine of its ten units over their time budget, failed three watcher checks of one unit; a second run, on a machine at full CPU load, passed that unit, but two units that had passed in the first run timed out and the run was stopped. The scenario runs none of the CLI's tests, and it passes in CI on Linux.

<details>
<summary>Details</summary>

## Changes

`skills/chantier/scripts/cli/tests/test_board_web_commands.py`: `_hold` (and `import random`). Its signature and result are unchanged. The board's code is not touched.

## Human decisions

- The scope is to make the named test reliable without weakening what it proves.

## Impacts

The named test no longer depends on which ports the system hands out to other programs while it runs.

## Test plan

- [x] No behaviour change
- [ ] Local gates at `2e01340`: `just scenario` on Windows has not passed in a single run (see Known gaps)
- [x] Evidence: before at `2bcd978`, after at `2e01340`. On Windows, with a process that keeps opening system-picked ports, `just test -k default_port_held` run 20 times failed 20 times before the change (ports 1 to 5 above the expected one) and passed 20 times after it. With a temporary walk step of two ports, the cases with one port held fail.
- [x] Review: approved at `2e01340`
- [x] Verified at `2e01340`
- [x] CI green at `2e01340`

</details>

## Internal references

CR-696, batch-37.
