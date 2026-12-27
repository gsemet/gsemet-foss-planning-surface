# Make the held default port test reliable on Windows

## Goal

The test `test_a_default_port_held_walks_to_the_first_free_port_above_it` failed once in the
Windows CI and passed on the re-run, with no fault in the change under test. After this CR, it no
longer fails because something else on the machine opens a port while it runs, and it still proves
exactly what it proves today: when the default port is held, the board takes the first free port
above it and says so.

## Cause

What the log shows (CI run 51816828308, attempt 1, job `just check (windows-latest, 1/2)`, case2:
one port held by "another program"): the only assertion that failed is the one on the first output
line. The test expected `this one takes port 50004`; the board took 50005. The walk therefore found
50004 held, though the test had just seen it free. The log does not say what held it.

Where the race is, in `skills/chantier/scripts/cli/tests/test_board_web_commands.py`:

- `_hold(count)` binds port 0, so the system picks a port of its dynamic range (49152 and above on
  Windows), then binds the port right above the held ones to check that it is free (the "spare"),
  and closes it.
- From that close to the board's own bind, nothing reserves the spare. The test still expects that
  exact port.
- Windows was seen to give out dynamic ports one after the other. The spare is then the very next
  port it gives to any program that asks for one: another test worker (`just test` runs with
  `-n auto`), or a service of the machine.

What was measured while writing this specification, on a Windows 11 machine, with the real
`binding.bind` and a copy of `_hold`'s logic, 60 walks per line:

| Ports chosen | Other port users | Rows held | Walks that missed the expected port |
|---|---|---|---|
| dynamic range (today) | none | 1 and 2 | 0 and 0 |
| dynamic range (today) | 4 threads | 1 and 2 | 20 and 23 |
| 20000 to 29999 | 4 threads | 1 and 2 | 0 and 0 |

The misses have the form of the CI failure (one or two ports too high). So this race is the likely
cause of the CI failure: it is reproduced, but which program took port 50004 that day is not known.
The board's behaviour is correct in that case: it skipped a port that was really held.

## What changes

One file: `skills/chantier/scripts/cli/tests/test_board_web_commands.py`, the helper `_hold`.

- `_hold` chooses its ports outside the range the system gives out by itself, instead of binding
  port 0. The whole run (the held ports and the spare) sits above 1023 and below 32768, the usual
  start of Linux's dynamic range; Windows and macOS start at 49152. The range measured above,
  20000 to 29999, fits.
- The start of the run varies from one call to the next (a random start, for example), so that two
  test workers do not normally choose the same ports.
- Every bind of the run, the first one included, is inside the `try`: a port already used, or
  refused by Windows (a reserved range), closes the sockets and tries another start, as the helper
  already does for the ports after the first.
- The helper's docstring says why the ports are not the system's pick.
- `_hold` keeps its signature and its result: the held sockets, listening, and the first port.

The test's body, its five cases and all its assertions stay as they are. In particular, the exact
port `port + rows` is still asserted in the output line, in the port bound, in the printed link and
in the record. There is no rerun marker, no skip on Windows, no retry of the board command and no
looser assertion ("a port above" in place of "the first free port").

If the Coder finds a better way to remove the race, it is allowed under the same conditions: same
cases, same assertions, real sockets, and the evidence below.

## Decisions

From `02-answers.md`:

- The fix is done tonight, in the running batch, batch-37.
- No further grill: the request stands, and the implementation is the agents'.
- Scope: make the named test reliable without weakening what it proves.
- No spec critic: a test-only fix, cheap to correct.

## Out of scope

- The board's code: `board/binding.py`, `board/address.py`, `board/command.py`. No fault was found
  there, and the default port 8765 is outside the dynamic range.
- The other tests that bind port 0, `_hold_on` in the same file included: its test accepts any port
  above the held one.
- The CI workflow, the pytest options and the number of workers.
- The other flaky check the same night's order covers: it has its own CR.

## Known limit

A program that asks for one fixed port of the chosen range, exactly while the test runs, or a
second worker that draws an overlapping run at the same moment, can still take the spare. This is
rare by the width of the range, and it is not the race above, where the system itself hands out
the spare.

## Evidence

The runs of C1 to C3 are done by hand on Windows. The interference and the edits they need are
temporary and are not committed; the PR gives the commands and the counts.

- **C1**: the race is reproduced before the fix. With a separate process that keeps opening ports
  picked by the system (at least 4 at a time, each bound to `127.0.0.1` port 0, held about 0.3 s,
  then replaced), `just test -k default_port_held` run 20 times on the base commit fails at least
  once, with a port higher than the expected one.
- **C2**: with the same interference and the fix, the same 20 runs all pass.
- **C3**: the test still catches a wrong walk. With the fix in place, a temporary edit of `bind` in
  `board/binding.py` that steps by two ports (`last += 2`) makes the cases of the walk with one port
  held fail; the edit is then reverted.
- **C4**: the diff touches only `test_board_web_commands.py`, and in it only `_hold` and what it
  needs (an import, a constant). The five cases and the assertions of
  `test_a_default_port_held_walks_to_the_first_free_port_above_it` are unchanged. (If another way
  was chosen, the PR says which and why, and the cases and assertions are still unchanged.)
- **C5**: the `just check` jobs of Linux and Windows are green at the PR's head, with the five cases
  run and none skipped.

## Questions for the Chief of Staff

None.
