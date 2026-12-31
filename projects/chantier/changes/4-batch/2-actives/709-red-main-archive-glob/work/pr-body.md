## Summary

`main` can go red depending on the time of day. A test of `close` looks up the archives of items 101 and 102 with `*101-*` and `*102-*`. An archive's name holds the UTC time of the close, so at 11:02 the folder `261231-1102-101-held` also matches `*102-*`, and the test reads the wrong page.

## Deliverables

The test finds each archive by its number as a whole part of the name (`*-102-*`), requires exactly one match, and pins the clock at the failing time. The product code is unchanged.

## Blast radius

One test file; a plain `git revert` restores the previous test.

Grade: 1

<details>
<summary>Details</summary>

## Changes

In `skills/chantier/scripts/cli/tests/test_open_empty_batch.py`:

- each archive lookup is `*-<number>-*`, unpacked so an ambiguous pattern fails at the lookup;
- chantier's clock is pinned at `2026-12-31T11:02:00Z` before the batch opens;
- every existing assertion is unchanged.

## Impacts

None for users. The test no longer depends on the time it runs at.

## Test plan

- [x] New or changed tests (they fail on the previous code): with the clock at 11:02 and the old lookup, both cases fail; with the new one, both pass, also at 11:01 and 15:30
- [ ] Local gates at `a890604`: `just check-changed origin/main` passed; the local `just scenario` is not passed yet
- [x] Evidence: before at `dfb40f9`, after at `a890604`
- [x] Review: approved at `dfb40f9` (committed as `a890604`)
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-709.
