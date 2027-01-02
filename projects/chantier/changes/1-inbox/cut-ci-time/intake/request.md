# Cut chantier's CI time on a pull request

Cut the time a chantier PR waits for CI.

Relayed by the Chief of Staff on 2027-01-02, the user's words answering its proposal: "Ok pour tout ca tu pilotes automatiquement." Weekend item (2 and 3 January). Measure first, give before and after times, lose no check or test coverage to gain time. No release, no other backlog item.

Before (CI runs of main at 81857c81, 826a0a20 and 341c0353; job minutes):

- just check (windows-latest, 2/2): 29, 25, 25
- just check (windows-latest, 1/2): 23, 16, 22
- just check (ubuntu-latest): 21, 21, 21 (5587 tests in 1277 s)
- just scenario (ubuntu-latest): 13, 10, 14
- just eval-dry-run (windows-latest): 9, 11, 6
- just eval-dry-run (ubuntu-latest): 3, 4, 4
