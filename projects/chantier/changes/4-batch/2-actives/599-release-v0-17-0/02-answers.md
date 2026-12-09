# Answers

- Q1 (user, 2026-12-09): version 0.17.0 ("une eval real 0.17"; the release commit of v0.17.0).
- Q2 (user, 2026-12-09, going to bed): "run a real 0.17 eval on t3code; you are autonomous to deliver tomorrow morning the release commit with the long CI passed, ready to release". The eval is `real-foreman` run 11 (stack, T3 Code), under way; no other campaign was asked, so claims it does not exercise are marked as `evals/README.md` says.
- Q3 (procedure): CONTRIBUTING.md "Release" and docs/release-process.md. The claims file `evals/results/claims-v0.17.0.md` is written by the eval's report PR (its only writer): the release branch stacks on that PR's branch, so wait for it before `just release`; prepare the release folder meanwhile. No docs diagram in the notes. No release before the user's word: no merge, no tag, no publication.
- Q4: the long gate (`scenario`, local on Windows) passes on the release head before the PR is called ready.
- C5 (Chief of Staff's choice under Q2's autonomy, not the user's answer; the user may change it): the version PR targets `main` and carries the eval report's commits under the `release:` commit (as v0.16.0's history), so the user merges once and the long gate's head stays valid.
- C6 (same): a run 11 that does not count still gets its release commit, with every claim it did not validly exercise under "Not exercised by an eval." and the hand-back saying so in its first line; with no report PR at all, the Driver stops at the release folder and hands back blocked.
