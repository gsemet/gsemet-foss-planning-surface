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

Site Manager decisions (not the user's), on the spec critic, 2027-01-02:

- Part 1 (roles.yaml parsed once) and its evidence move to the CR parse-roles-yaml-once, delivered first. This CR keeps parts 2 and 3 and part 4's rules, measured on a base that has it.
- The ci-Q8 proposal stays: C4 gives the times with the machine's load noted, says they are not an idle measure, and names the backlog item test-ceiling-decision as the same decision.
- Coverage on Windows as written, plus Ubuntu passed and skipped counts before and after from the CI logs, plus a PR list of each changed test that Windows skips, its assertions checked by hand.

Critic fixes to apply:

- Name the role that runs the whole-suite measures of C3 to C5; they are the measure asked for, not that role's gate.
- The re-measure of the seconds file after cut-ci-time: move it from "Out of scope" to a conditional part with its own evidence point.
- C6: drop the "under 3 s" bar; give before and after times, the cases still failing when broken on purpose.
- pytest-cov: state the version tried and what the trial ran; C3 uses that one version for base and head.
- `_world` is defined in test_brief.py (used by test_brief_bytes.py, built 24 times there); say so.
