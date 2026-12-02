# CR-540 conflicts: rebase onto ba19385f

`git rebase --onto ba19385f fd6529ab` replayed only 55f9b451; the new head is 6324ed02.

## skills/chantier/scripts/cli/tests/test_brief_bytes.py

1. Module docstring. HEAD (CR-520 cut, CR-533, CR-536, CR-538) against CR-540's added clause
   ("raised ... by the `skills` and `models` rows ... (CR-540)"). Kept HEAD's text. CR-540's clause
   was dropped because, with CR-520 in place, the steering briefs name their host rows on one line
   and no figure is raised for CR-540 any more (see 2).
2. `BRIEF_BYTES`. HEAD has chief-of-staff 9_100, griller 5_700, foreman 6_800; CR-540 raised its
   old base's figures from 26_700 to 26_800 (CoS) and from 24_400 to 24_600 (Foreman). Kept HEAD's
   figures. `pytest skills/chantier/scripts/cli/tests/test_brief_bytes.py` at the resolved tree:
   20 passed, so CR-540's rows fit under the cut figures.

No other path conflicted.

## Fast gate

`just check` in the worktree at 6324ed02: exit 0, "3283 passed, 39 skipped in 242.15s", and
release-notes ok. Log: `work/conflict-resolver/check-6324ed02.log`.
