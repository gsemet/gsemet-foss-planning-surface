# Fix the time-dependent test that turns main red

`main` is red on a time-dependent test: repair `test_close_refuses_a_claude_batch_it_cannot_price_and_unpriced_closes_it_unknown`.

CI run of dfb40f9f, `just check (ubuntu-latest)`: https://github.com/gsemet/chantier/actions/runs/52952270733 . Both cases fail at `skills/chantier/scripts/cli/tests/test_open_empty_batch.py:274`; Windows and the scenario passed, and the same job was green on PR #768.

Cause, read from the log and the test by the Chief of Staff, to be confirmed: the test finds the two archived CR folders with the glob `*{n}-*`. An archive folder is named `<yymmdd>-<hhmm>-<number>-<slug>`, so `*102-*` also matches CR-101's folder when the time of day ends in `102` (the CI job ran about 11:02 UTC), and the second page read is CR-101's. The product code is not at fault.

Done when: the test picks each CR's folder by its number at any time of day (shown with the clock set to such a time), no assertion weakened, and any other test using the same kind of glob is fixed with it. A small change: one round.

Priority: now. It can turn CR-706, CR-707 and CR-708 red and stands before release 0.21.0. Filed under the user's standing word of 2026-12-31 to deliver everything without asking.
