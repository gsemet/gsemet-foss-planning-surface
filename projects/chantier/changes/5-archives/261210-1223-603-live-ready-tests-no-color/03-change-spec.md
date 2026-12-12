# Make the live-ready colour test pass when NO_COLOR is set

## Goal

`skills/chantier/scripts/cli/tests/test_live_ready.py` must pass whatever the shell that runs
the tests sets: today, with `NO_COLOR=1` in the environment (a session's shell may set it), two
of its tests fail, on the main checkout too. Reported by the Foreman of batch-31 with CR-480
(2026-11-24). The request also asks to check that no other test depends on `NO_COLOR`.

## What fails, and why (measured 2026-12-10 at `main` 511b6e37)

- `NO_COLOR=1 uv run --no-sync python -m pytest skills/chantier/scripts/cli/tests/test_live_ready.py`
  gives `2 failed, 38 passed`: the two cases of
  `test_the_interactive_screen_links_the_pr_and_colours_the_state_words`
  (`[https://github.com/o/r/pull/7-True]` and `[file:///etc/pull/7-False]`), at line 221,
  `assert "38;2;47;158;107" in text and "38;2;163;167;175" in text`.
- The cause is in the test's helper `_interactive` (line 197): it builds a
  `rich.console.Console(file=..., force_terminal=True, color_system="truecolor", width=WIDE,
  legacy_windows=False)` with no `no_color` argument, and rich 15.0.0 then takes `no_color` from
  the environment (`rich/console.py`, `self._environ.get("NO_COLOR", "") != ""`), so the state
  words are drawn with no colour code.
- The whole suite with `NO_COLOR=1` (`NO_COLOR=1 uv run --no-sync pytest -q -n auto --dist
  worksteal`) gives `2 failed, 4055 passed, 39 skipped`: these two cases are the only ones. No
  file under `skills/chantier/scripts/cli/src` or `skills/chantier/scripts/cli/tests` names
  `NO_COLOR` (grep).

## What changes

1. **The test, not the code.** In `skills/chantier/scripts/cli/tests/test_live_ready.py`,
   `_interactive` passes `no_color=False` to its `Console`, so the colour it asserts no longer
   depends on the environment. (Checked: with `NO_COLOR=1`, a `Console(force_terminal=True,
   color_system="truecolor", no_color=False)` prints `\x1b[38;2;47;158;107m`; with
   `no_color` left to its default it prints none.)
2. **The test proves it on every run.** `test_the_interactive_screen_links_the_pr_and_colours_the_state_words`
   sets `NO_COLOR=1` itself (`monkeypatch.setenv("NO_COLOR", "1")`) before drawing, so the
   suite run by `just check` and by CI, whose environment has no `NO_COLOR`, still shows the
   test does not read it. No new test function; the parametrization stays the same.
3. **The live view itself is unchanged.** `chantier live`'s interactive screen
   (`chantier.clients.tui.screen.run`, `Console()` at line 360) keeps honouring the user's
   `NO_COLOR`, as the no-color convention asks; `screen.plain` (`--once`) already draws with
   `no_color=True`. No card, doc, command or message changes.

## Out of scope

- Any change to how `chantier live` or any other command reads `NO_COLOR`, `FORCE_COLOR`,
  `TERM` or `COLORTERM`.
- The other `Console(...)` built in tests (`test_live_model.py:302`, `test_live_mouse.py:110`):
  they pass under `NO_COLOR=1` (the whole-suite run above) and assert no colour code.
- A suite-wide fixture removing `NO_COLOR` for every test.

## Evidence

- `NO_COLOR=1 uv run --no-sync python -m pytest skills/chantier/scripts/cli/tests/test_live_ready.py -q`
  passes (40 passed), at the head under test.
- The same file without `NO_COLOR` passes.
- `NO_COLOR=1` on the whole suite (`just test` with the variable set in the shell): no failure;
  this is the request's check that no other test reads `NO_COLOR`.
- Reverting change 1 alone while keeping change 2 makes the test fail in a plain run (no
  `NO_COLOR` in the shell): the `monkeypatch.setenv` really guards it.
- `just check-changed <base>` green; `just test` stays within its time budget (one `setenv`,
  no new test).

## Decisions (02-answers.md)

- live-ready-Q1: « Oui, batch-35 »: the request as filed, no choice left to the user; grilled
  enough; no spec critic (a small defect fix the tests prove); destination: the running batch
  batch-35. The request left open where to fix (the test, or the code under test); this
  specification fixes the test, because the code's reading of `NO_COLOR` is the expected
  behaviour of a terminal client and the request names that option first.

## Questions for the Chief of Staff

None.
