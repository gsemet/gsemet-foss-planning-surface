# CONTRIBUTING.md names the perf job and the CI timeouts of ci.yml

## Goal

A contributor or a release driver who reads CONTRIBUTING.md learns the CI jobs as
`.github/workflows/ci.yml` runs them today: `perf` is a heavy job beside `integration`,
`acceptance` and `stress`, it gates the tag of a version change, and its step stops at 11
minutes. Reported by CR-519 in batch-12 (`intake/request.md`): around lines 408, 782 and 869
CONTRIBUTING.md omits the `perf` job; around line 718 it says 12 minutes where ci.yml says 11.

This CR has no grill answers (`02-answers.md` is absent): the specification takes only the
request, and ci.yml at the head under change as the source of truth. Documentation only: no
code, test, workflow, requirement or CHANGELOG line changes.

## Facts of ci.yml the text must match (read at `a6209bf6`)

- `perf` (line 744): `needs: release-check`, same `if` as `integration`, `acceptance` and
  `stress` (every push to `main`, a dispatch with `heavy=true`, never a pull request); job
  timeout 13, step `just ci-perf` timeout 11 (line 779); no matrix; not in `checks`.
- `tag-release` (line 981) needs `[checks, release-check, integration, acceptance, stress, perf]`;
  its step "Refuse to tag a version change without a green heavy run" requires
  `needs.perf.result == 'success'` and writes `- perf: $PERF` to the "Release not tagged"
  summary, after checks, integration, acceptance and stress.
- `report` needs `perf` and downloads its artifact, but `just ci-report` never fails on a missing
  or red perf stage (justfile, "perf stage: no perf artifact"): a perf failure fails neither
  `report` nor `checks`.
- `integration` has three legs (`matrix.part: [1, 2, 3]`), `stress` two.
- `pages` needs `perf` too.

## What changes

One file: `CONTRIBUTING.md`. Each edit keeps the surrounding wording and only corrects the fact.

1. "CI jobs" paragraph, the heavy jobs (lines 399-401): "The real VS Code window jobs (the two
   `ci-integration` parts, the `ci-acceptance` shards and the two `ci-stress` shards)" becomes
   the three `ci-integration` parts, the `ci-acceptance` shards, the two `ci-stress` shards and
   the `ci-perf` job (`perf`). The rest of the sentence (push to `main`, never a pull request,
   the dispatch command) is unchanged.
2. Same paragraph, release gate (lines 407-409): "the three heavy jobs (`integration`, every
   `acceptance` shard and `stress`, ...)" becomes the four heavy jobs (`integration`, every
   `acceptance` shard, `stress` and `perf`, the three legs of `integration` and the two of
   `stress` included).
3. Hang watchdog paragraph (lines 717-718): "the `perf` step at 12" becomes "the `perf` step at
   11", matching ci.yml line 779 and the "Performance KPIs" section (line 577, "13 and 11
   minutes"), which stays as it is.
4. "How to Release", step 1 (lines 782-790):
   - "The push runs the heavy jobs (`integration`, `acceptance` and `stress`)" lists `perf` too;
   - "both legs of `integration` and `stress`" becomes the three legs of `integration`, the two
     of `stress`, every `acceptance` shard and `perf`;
   - the `gh run view ... --jq` command also selects the `perf` job, by adding
     `or (.name == "perf")` to its `select(...)` (the job has no matrix, so its name is exactly
     `perf`).
5. "How to Release", step 5 (lines 869-877):
   - "runs the heavy jobs (`integration`, `acceptance` and `stress`)" lists `perf` too;
   - "only when `checks` and the three heavy jobs of that run succeeded" becomes the four heavy
     jobs;
   - the "Release not tagged" summary lists the result of `checks`, `integration`,
     `acceptance`, `stress` and `perf`;
   - the parenthesis "(an integration or acceptance failure also fails `report` and `checks`;
     the summary is written all the same)" stays true and is kept; it may add that a `perf`
     failure fails neither, as ci.yml and `just ci-report` do.

Items 1 and 4 also correct "two" legs of `integration` to three: the same staleness on the same
lines, found while reading them.

The "Recovering from a red heavy job" section (line 901 on) already names `perf` and is not
changed.

## Out of scope

- Any change to `ci.yml`, the justfile, tests or requirements.
- The same omission of `perf` in `.agents/guidelines/release-process.guidelines.md` (lines 67,
  74 and 168: the jobs to wait for and the same `--jq` command) and any other document; see the
  questions.
- A CHANGELOG line: a documentation commit gets none (pull-request guideline, "CHANGELOG line").

## Evidence

Run on the branch head, against the shipped files (no copy):

- `git -C <worktree> grep -n "perf" -- CONTRIBUTING.md` shows `perf` in each of the five places
  above; `git -C <worktree> grep -n "three heavy jobs\|two \`ci-integration\`\|both legs of \`integration\`\|\`perf\` step at 12" -- CONTRIBUTING.md`
  prints nothing.
- `git -C <worktree> grep -n "timeout-minutes: 11" -- .github/workflows/ci.yml` shows the perf
  step, and CONTRIBUTING.md says 11 in both places (watchdog paragraph and "Performance KPIs").
- The edited `--jq` filter is run once on a real heavy run, for example the latest push run of
  `main`: `gh run view <run-id> --repo gsemet/markdown-okf-schema-studio --json jobs --jq '<the new filter>'`
  prints the `integration (n)`, `stress (n)`, `acceptance (...)` lines and a `perf <conclusion>`
  line; the output goes in the PR body.
- `git -C <worktree> diff --stat origin/main` lists `CONTRIBUTING.md` only.
- `just preflight` passes (the site build renders CONTRIBUTING.md as `contributing.html`; the
  link and guideline isolation checks read it).

## Questions for the Chief of Staff

1. `.agents/guidelines/release-process.guidelines.md` omits `perf` the same way (lines 67, 74 and
   168, including the same `--jq` command). Fix it in this CR, or file a CR of its own?
2. Should a permanent test guard this (for example in `test/build/test_perf_workflows.py`: every
   heavy job of `tag-release`'s `needs` is named in CONTRIBUTING.md's release steps, and the perf
   step timeout of ci.yml is the one CONTRIBUTING.md states), or does the one-off evidence above
   suffice for a documentation fix?
3. The correction of "two" to three `integration` legs (items 1 and 4) goes beyond the
   request's named lines; keep it in this CR?
