Short name: `ci`

Relayed go (Chief of Staff, 2027-01-02, the user's words): "Ok pour tout ca tu pilotes automatiquement."

The user's answers, given to the Site Manager on 2027-01-02:

- ci-Q1 target: a pull request waits 10 minutes or less for CI (more machines for tests and scenario, then faster slow tests).
- ci-Q2 tests may be rewritten (shared setup, fewer subprocesses) keeping the same checks: no test or assertion removed, coverage compared before and after.
- ci-Q3 budget: no cap.
- ci-Q4 autonomy: extra rounds (Opus escalation) and fixes of flaky tests met on the way without asking; each decision noted in the report. Merges stay apart (the Chief of Staff asks the user). No release.
- ci-Q5: yes, surface-board and stack of the scenario may be split into several units, same checks.
- ci-Q7: yes, a new push to a pull request cancels the older CI run (pull requests only).
- A 10-minute target is for one CI run on its own; queueing when several runs overlap is accepted and reported (Site Manager, under ci-Q4).
Destination: next batch (3-ready).
Spec critic: yes (a shared step, the CI; coverage that must not drop).
