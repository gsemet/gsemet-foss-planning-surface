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

Site Manager decisions (not the user's), on the spec critic, 2027-01-02:

- One CR (tests and scenario together): the 10 minutes are only provable with both.
- The 10 minutes are counted from the run's creation when its jobs start within about a minute; a run whose jobs wait longer is reported with that wait apart and replaced by another run.
- 20 jobs at most. If 10 minutes cannot be held within that, the CR is delivered with its measures and the cause, and the rest is left to the test speed-up CRs. Say it the same way in Goal and C1.
- The long gate becomes several jobs: AGENTS.md names the group and its number of jobs, all green; the cards stay unchanged.

Critic fixes to apply:

- Part 1: whole files per shard is necessary but not enough for test_store_runtime.py (its last test reads a module-level `seen`; with -n 4 worksteal the file alone had 1 failed). Add an evidence point that this file's tests ran in one process in its shard on both systems; otherwise its fix is a ci-Q4 decision.
- Part 5 and C5: a guard that every part of `check` other than the tests runs in one shard of each system (ci.yml against the justfile), and that column in the systems table.
- C7: wall time and checks count of the local `just scenario` on Windows at the base and at the head.
- C6: for `check`, the shard run with the CONTRIBUTING empty-cache rule is the first shard (it has the extra lint step).
