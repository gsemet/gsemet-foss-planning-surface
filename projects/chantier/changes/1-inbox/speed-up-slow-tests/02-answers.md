Short name: `ci`

Relayed go (Chief of Staff, 2027-01-02, the user's words): "Ok pour tout ca tu pilotes automatiquement."

The user's answers, given to the Site Manager on 2027-01-02:

- ci-Q1 target: a pull request waits 10 minutes or less for CI (more machines for tests and scenario, then faster slow tests).
- ci-Q2 tests may be rewritten (shared setup, fewer subprocesses) keeping the same checks: no test or assertion removed, coverage compared before and after.
- ci-Q3 budget: no cap.
- ci-Q4 autonomy: extra rounds (Opus escalation) and fixes of flaky tests met on the way without asking; each decision noted in the report. Merges stay apart (the Chief of Staff asks the user). No release.
- ci-Q6: yes, the CLI's own code may change so roles.yaml is parsed once.
- ci-Q8: the just test ceiling in AGENTS.md and CONTRIBUTING.md is not touched by this CR; a new ceiling is proposed to the user with the measured after time. No time target for just test fails the CR.
Destination: next batch (3-ready).
Spec critic: yes (the CLI code and many tests; coverage that must not drop).
