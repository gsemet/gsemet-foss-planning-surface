# 02 Gates: lead A, and the share of the web UI and the board

Measured on 2026-12-08, at main `132e222b`, on the owner's Windows machine. Tables behind every
figure: `work/gates/gates-figures.md` (`02-analyse.py`), `work/gates/test-files.tsv`,
`work/gates/test-132e222b.log` (`pytest --durations=0`), `work/gates/check-parts-132e222b.tsv`,
`work/gates/scenario-units.md`, `work/gates/agents-figures.md`, `work/gates/gate-records.md`
(`02-gate-records.py`) and `work/gates/whatif.md`.

## What a CR spends in local gates today

Batch-33, 59 CRs, mean minutes of a CR's go-to-ready time (source: the host's own records, see
03-agents.md). Median go-to-ready of those CRs: 94 min.

| who | whole `just check` or test suite | named tests | `just eval-dry-run` | local long gate | together |
| --- | ---: | ---: | ---: | ---: | ---: |
| Coder | 11.7 | 2.6 | 8.0 | 3.2 | 25.5 |
| Inspector | 2.1 | 0.7 | 1.7 | 0.5 | 5.1 |
| Verifier | 0.2 | 1.1 | 0.7 | 0.1 | 2.0 |
| Conflict resolver | 0.2 | 0.0 | 0.2 | 0.0 | 0.5 |
| CR Driver (before the push) | 5.0 | 0.0 | 7.0 | 4.3 | 16.4 |
| **all** | **19.2** | **4.6** | **17.7** | **8.2** | **49.7** |

Half of a CR's time on its path is a local gate running. The same suite runs about 4.9 times per
CR (runs of a minute or more: Coder 2.6, Inspector 0.5, Verifier 0.2, resolver 0.4, Driver 1.2)
and the dry run about 2.8 times (1.1, 0.3, 0.2, 0.1, 1.1).

**The workers' dry runs.** The Driver owes the dry run before the push; the workers run it too.
Without theirs: mean 10.7 min per CR, 11 min off the batch-33 median. The median over all CRs is
only 0.1 min, because 30 of 59 CRs have next to none; the other 29 spend a median of 17.2 min on
it, and most of the longest CRs are among them (17 of the 20 longest). **Precision cost:** no
failure that nothing later would catch: the Driver's run at the head that ships and CI's job stay.

## The time of each part of `just check`

At `132e222b`, idle machine, every step green.

| part | seconds |
| --- | ---: |
| `ruff format --check` | 0.1 |
| `ruff check` | 0.1 |
| `mypy`, cold cache (a new worktree) | 26.2 |
| `mypy`, warm | 0.9 |
| `uv lock --check` | 0.0 |
| `biome` (its own check takes 0.05 s; the rest starts it through `npx`) | 8.3 |
| `test` (3829 passed, 39 skipped; 213 files, 1236 s summed over the workers) | 169.3 |
| `release-notes` | 0.1 |
| `just check` whole (pytest 165 s of it) | 169.3 |
| `just eval-dry-run` | 443.1 |

The tests are the whole cost of `just check`. Slowest files: `test_release_rail` 69 s,
`test_stack_chain` 56, `test_carry_ship` 44, `test_writer_arrivals` 42, `test_release_carries` 40
(summed time). The 10 slowest files hold 31 % of the test time, the 30 slowest 57 %.

**In a batch.** Times below are those each kept log states, not file times: pytest's for `just
check` (lint not in it), the `took` line of a whole dry run, the long gate's wall time. Batches 32
and 33: the tests of `just check` median 3.3 min over 123 runs (max 10.1), against 2.8 idle; the
dry run 6.7 over 74 runs (max 22.8), not comparable with the idle 7.4 since those runs held 26 to
35 cases; the long gate 11.5 over 52 runs (max 29.3). The start and end of a gate log in
`01-timeline.md` are file times and only approximate, and so is which logs are listed under a CR,
since they are picked by those times.

## Candidate (a): the local Windows long gate

Wall time of a whole run: median 11.7 min (171 whole runs, batches 24 to 33).

| unit | median s | max s | budget s | runs over budget (of 171) |
| --- | ---: | ---: | ---: | ---: |
| `stack` | 585 | 1406 | 750 | 30 |
| `surface-board` | 566 | 1164 | 780 | 21 |
| `release` | 358 | 811 | 585 | 12 |
| `gates` | 350 | 710 | 610 | 11 |
| `parallel` | 243 | 684 | 380 | 21 |
| `series-deps` | 239 | 865 | 380 | 19 |
| `qa-driver` | 127 | 344 | 255 | 18 |
| `direct` | 120 | 362 | 220 | 6 |
| `gitlab` | 67 | 221 | 130 | 10 |

**How often red, and did CI see it.** Of 170 kept logs with a result, 39 are red. At the same
head, CI's ubuntu `scenario` job was green for 19, red for 5, and had not run for 15.

The 11 red runs of batches 32 and 33:

| what it was | runs | CRs |
| --- | ---: | --- |
| flaky: green again at the same head | 6 | CR-554 (1), CR-561 (2), CR-579 (3) |
| also red on CI | 2 | CR-561, CR-562 |
| a real failure CI would have caught | 1 | CR-578 |
| not determined | 2 | CR-527, CR-534 |

No Windows-only code defect is confirmed in batches 32 and 33. Two runs stay undetermined. In
batches 30 and 31 one check (`webui` on a running server prints `board already running`) was red
on six CRs with CI green or absent; that it is a fault of the check or of the machine is an
inference, not proved.

**Minutes per CR.** Only a stack's top owes it, so most CRs of batch-33 pay little: about 19 CRs
hold a long-gate log between go and ready (which logs fall there is told by file times, so the
count is approximate). In those, the wall times the logs state add up to a median of about 12.0 min
per CR (two logs state none and count as nothing); the median over all CRs is 0. On the path, from
the host's records, mean 8.2 min per CR: 4.3 the Driver's, 3.8 the workers'.

| narrowing | min saved per CR: mean | median | off the batch-33 median | precision cost |
| --- | ---: | ---: | ---: | --- |
| workers no longer run it; the Driver's run at the pushed head stays | 3.8 | 0.1 | 5 min | none: the same gate still runs at the head that ships |
| no local run at all; a Windows CI job instead | 4.3 more | 0.2 | 1 min alone | none if CI runs it on Windows; how long it takes on a CI runner is not measured |
| no Windows run at all | 8.2 | not estimated | not estimated | unknown: 2 undetermined reds, and Windows coverage is lost. Not proposed |

## Candidate (b): a `just check` aimed at what the CR touches

Two selection rules, replayed on the 235 archived CRs of batches 24 to 33 with their PR's files,
against today's test files:

| rule | test time still run: median | mean | CRs still running 90 % or more | red test files it would have run |
| --- | ---: | ---: | ---: | ---: |
| `imports`: the changed test files, and those importing a changed module | 15 % | 36 % | 61 | 18 of 27 |
| `package`: also those importing anything of the changed package | 66 % | 58 % | 102 | 22 of 27 |

Missed by `imports`: `test_board` (CR-345), `test_triage_moves` (CR-437, 438, 459),
`test_launch_modes` and `test_live_link` (CR-438), `test_serve_webui` (CR-491, 492),
`test_host_pointers` (CR-538).

**Minutes saved.** Applied to the workers' whole-suite runs only (the Driver's pre-push run and CI
keep the whole suite): mean 9.1 min per CR, median 8.3; 8 min off the batch-33 median.
Applied to the Driver's pre-push run too: about 3.2 min more, mean (5.0 min x 0.64).

**Precision cost.** A selected run misses a share of what a whole run catches (9 of 27 red files
with `imports`). Where a whole run stays later (the Driver's pre-push run, CI on three OSes),
nothing is lost for good: failures that nothing later would catch are 0. The price of a miss is
one more round, which the inspection-rounds guard shows.

## Candidate (c): the pre-push gates against CI

CI jobs on PR heads, batches 32 and 33, successful jobs:

| job | runs | median min | max min |
| --- | ---: | ---: | ---: |
| `just check` (windows) | 156 | 13.0 | 18.4 |
| `just check` (macos, never fails the run) | 155 | 11.6 | 28.6 |
| `just check` (ubuntu) | 156 | 3.3 | 5.3 |
| `just scenario` (ubuntu) | 152 | 7.7 | 8.9 |
| `just eval-dry-run` (ubuntu) | 156 | 1.8 | 3.4 |
| the whole run, queued to done | 149 | 15.7 | 67.0 |

PR runs of batches 32 and 33: 156, of which 4 red.

| local gate before the push | the CI job that repeats it | what CI does not cover | records before the CR's first ship (red), b32-33 | records in all (red), b32-33 | the red records, and would CI have caught them | mean min on the path |
| --- | --- | --- | ---: | ---: | --- | ---: |
| `just check` | `check`, three OSes | nothing | 69 (1) | 76 (2) | CR-515: two screen-colour tests, from `NO_COLOR` set on the machine; CI would not see it, and it is no defect of the product. CR-569, after the first ship: a brief's byte cap; CI runs the same test | 5.0 |
| `just eval-dry-run` | `eval-dry-run`, ubuntu only | Windows | 53 (1) | 59 (1) | CR-561: `dry_run.py` itself; the ubuntu job would have caught it | 7.0 |
| long gate | `scenario`, ubuntu only | Windows | 11 (2) | 51 (11) | see (a) | 4.3 |
| `just mod` | none | all of it | 4 (0) | 4 (0) | keep: nothing else runs it | under 0.1 |

A record is a note of a CR's STATUS steps that states a gate's result, or the CLI's own `Long gate`
step (`work/gates/gate-records.md`, rule in `02-gate-records.py`; one row each in
`gate-records.tsv`). Not every run is noted, so these are no count of runs. Batches 24 to 31, for
the length of the view: `just check` 171 records, 1 red (CR-481, an import cycle that a test finds;
CI runs the same test); dry run 136, none red.

Red runs of batches 32 and 33 that no record counts (told in other words, or only a kept log):

- CR-517, CR-526, CR-538, CR-548, CR-576: `just check` red on a size, line or pointer test, three of
  them after a rebase or restack. CI runs the same tests.
- CR-567: `NO_COLOR` again.
- CR-552: a Verifier's finding, a test that read files the local long gate had left behind. CI would
  not see it; it is not the Driver's pre-push run.
- CR-557: one-case dry runs on old code, red on purpose.

The kept red logs of batches 24 to 31 were not read one by one.

The dry run is four times slower here (443 s on the idle Windows machine) than on CI's ubuntu job
(1.8 min).

**Dropping the Driver's pre-push `check` and dry run** (CI becomes the gate): mean 12.0 min per CR,
median 11.1; 15 min off the batch-33 median. **Precision cost:** in the records and logs read for
batches 32 and 33, the only red local runs that CI could not have met are the two `NO_COLOR` ones
(CR-515, CR-567), if a Windows dry-run job is added to CI; CR-552's finding stays with the Verifier.
Without that job, the Windows run of the dry run is lost. **Price:** a red found by CI instead of
locally costs one more CI run. 7 CRs of 64 left such a red (CR-517, 526, 538, 548, 569, 576
on `check`; CR-561 on the dry run), not all surely from the Driver's own run: at 15.7 min a run,
about 1.7 min per CR on average, which the 12.0 does not take off. A red that left neither a note
nor a log is not seen here.

## Two gate costs that cost no precision to cut

**The dry run runs its 35 cases one after another** (`dry-run-cases-132e222b.tsv`,
`02-time-dry-run.py`): 440 s, of which `clean` 108, `t3code-clean` 67, `audit-cost-no-uv` 38,
`cost-scorecard` 34, `force-tag-push` 33. Four at a time: 312 s (29 % less) if the 17 cases that
share a staged world stay in one process; about 191 s (57 % less) if the staged world is built
once and copied. Neither was tried: both are computed from the case times.

**CI's red-or-green waits for the Windows check** (13.0 min, against 7.7 for the next job). With
the Windows and macOS checks in two shards each, the longest job of a green batch-33 PR run would
go from 14.0 to about 8.2 min (137 runs; assumed: 1.5 min of setup in each shard, even shards).

## The web UI and the board: the split (D4)

### Share of the test time, by what each file imports

213 test files, 1236 s summed. A file is "of" an area when it imports one of its modules itself
(the web client: when it names its folder).

| area | test files | seconds | share |
| --- | ---: | ---: | ---: |
| web client | 18 | 32 | 2.6 % |
| terminal client (`live`) | 6 | 11 | 0.9 % |
| surface server (`board/`) | 61 | 295 | 23.9 % |
| forge hub | 49 | 447 | 36.2 % |
| surface writer | 7 | 96 | 7.8 % |
| any of them | 96 | 570 | 46.1 % |
| mostly of them (over half of its imports, shared library modules aside) | 65 | 327 | 26.5 % |
| of nothing else | 24 | 137 | 11.0 % |

Most of the "any" share is the CLI's own tests, which use the hub's journal and server code as a
library: they could not move. What could leave with a split lies between 11 % and 26.5 %.

- `biome`: 8.3 s of about 9.4 s of a warm lint, under 5 % of a 169 s `just check`.
- Scenario: 6 of 9 units start the surface server somewhere (1704 of 2655 s of unit time). Only
  `surface-board` (566 s, 21 %) is mainly about it, and the units run four at a time.

### How many CRs touch those areas

235 archived CRs, merged diffs: web client 26 (11 %), terminal client 9 (4 %), surface server 72
(31 %), forge hub 41 (17 %), writer 8 (3 %), any of them 103 (44 %). Source changes in those
areas only: 31 (13 %). So 56 % of CRs touch none. Of batch-33's 59 timed CRs, 43 touch none, 4
change source there only and 12 do both.

### The comparison, and the answer

`04-whatif.py` takes the split off the same batch-33 CRs as lead A (`work/gates/whatif.md`). It
supposes that a CR of one project no longer runs the tests of the other. A CR touching none of the
areas stops running the moved tests; a CR with source changes there only runs the moved tests alone,
and of this repository's CI only the check jobs are left; a CR doing both gains nothing. It applies
the shares to the whole test runs as measured in batches (19.2 min per CR) and shrinks the CI wait
(18.0 min per CR) as the check jobs shrink.

| share of test time that moves | what is counted | mean min off per CR | median | off the batch-33 median |
| --- | --- | ---: | ---: | ---: |
| 26.5 % (mostly of them) | tests and CI wait | 8.3 | 7.5 | 8 min (9 %) |
| 26.5 % | and no dry run or long gate for a CR changing only those areas | 9.0 | 7.5 | 10 min (10 %) |
| 11.0 % (of nothing else) | tests and CI wait | 4.9 | 3.1 | 4 min (4 %) |
| 11.0 % | and no dry run or long gate for a CR changing only those areas | 5.6 | 3.1 | 4 min (4 %) |

| kind of CR (26.5 %, all counted) | CRs of batch-33 | the split, mean min | lead A's targeted run, mean min |
| --- | ---: | ---: | ---: |
| touches none | 43 | 8.9 | 8.4 |
| source changes in those areas only | 4 | 36.9 | 11.7 |
| both | 12 | 0.0 | 10.6 |

Batch-33 had fewer CRs touching those areas than batches 24 to 33 together. With the wider mix (56 %
none, 13 % only, 31 % both) the same means give 9.9 min per CR on average for the split, and about
9.5 for the targeted run. These are estimates, not bounds; the "only" means rest on 4 CRs.

**Share of a CR's gate and CI time (D4's measure).** A batch-33 CR spends 67.7 min on average in
local gates and in the Driver's CI wait. The web UI's and board's part of it, whatever the CR
touches, and what the split takes off it:

| share of test time that moves | their part of a CR's gate and CI time | what the split takes off it |
| --- | ---: | ---: |
| 26.5 % | 9.4 min, 14 % | 8.3 to 9.0 min, 12 to 13 % |
| 11.0 % | 3.9 min, 6 % | 4.9 to 5.6 min, 7 to 8 % |

"Their part" counts their share of the whole test runs and of the CI wait; their share of the dry
run and of the long gate is not measured. At 11 % the split takes off more than their part, because
a CR changing only those areas also stops running all the other tests.

- **Lead A's targeted run** on the workers' runs alone gives 9.1 min per CR on average (median 8.3),
  8 min off the median, whatever the CR touches, with no new repository.
- **Standing cost of the split (D4):** the API between two repositories becomes a versioned
  contract to keep, with two versions, two releases and two CIs. This is upkeep, not a precision
  cost; the precision cost follows.

### Precision cost: the failures a CR would no longer meet

`04-split-misses.py` (`work/gates/split-misses.md`) replays `04-whatif.py`'s supposition on every
red the record holds for a CR of batches 24 to 33: the red test files 02-analyse.py reads (CI jobs'
failed tests in `forge-red.json`, kept local `just check` logs), the red scenario units (CI
`scenario` jobs in `forge-red.json`, units marked FAIL in kept local long-gate logs) and the red
local dry runs. 97 reds of 69 CRs; a red is lost when the CR, under the supposition, would no longer
run what went red before its merge.

| tests that move | reds lost | test files of a CR touching none | reds of a CR changing only those areas |
| --- | ---: | ---: | ---: |
| 26.5 % | 12 of 97 (12 CRs) | 6 | 6 |
| 11.0 % | 8 of 97 (8 CRs) | 0 | 8 |

- **A CR touching none, a moved test red (26.5 % only): 6.** Two are the machine's `NO_COLOR`
  (`test_live_ready`, CR-515, CR-567; no defect, see (c)). Two are `test_serve_webui` on CI's macOS
  check only (CR-491, CR-492, the same test each time), a job that never fails the run. One is
  `test_live_link` (CR-438), the same test that went red on three pushes of `main` with no CR
  (`forge-red.json`): flaky by that sign, not proved. One is `test_forge_hub` in a local log
  (CR-394), its cause not read. So one of the six has neither a machine cause nor a sign of
  flakiness, and none is shown to be a defect of a CR that broke the other project.
- **A CR changing only those areas, a red outside the moved tests: 6 at 26.5 %, 8 at 11 %.** Five
  are scenario units, which the supposition takes away from such a CR: `surface-board` (CR-434,
  CR-435 locally; CR-448, CR-449 on CI) and `gates` (CR-433, locally). One is `test_triage_moves`
  (CR-459, locally). At 11 % also `test_board` (CR-345, CI's macOS check) and `test_live_link`
  (CR-460). If the new project keeps its own `surface-board` unit, the four `surface-board` reds
  are met there and the loss is 2 at 26.5 % and 4 at 11 %.

**What a loss means.** These reds are not found later by a gate of the same project, as with lead
A: they are found in the other project, at its next run against the changed code (after a release
of the CLI, for a board that pins it), or by no one. No count of such reds exists, since the split
never ran. **Guard that would show it:** red CI of each project on its first run after the other's
release, and red `main` of each; rounds per CR and NOT VERIFIED do not see it, the CR having merged.
Limits: the record holds only reds that were noted or kept (02-gates.md (c)); red test files gone
since are left out (three rows of (b)'s table); causes were not read one by one but for the ones named above.

**Not recommended, but the gain is not small.** At its best the split gives about what the targeted
run alone gives: a little less on batch-33's mean (9.0 against 9.1), a little more off its median
(10 min against 8) and on the wider mix (9.9 against about 9.5). At the share that surely can leave
(11 %) it gives about half as much. D4 asks for a large share and for a gain that lead A does not
already give: the share is 6 to 14 % of a CR's gate and CI time (11 to 26.5 % of the test time),
and lead A's first set takes three times the split's best off the median (30 min, `04-program.md`).
For a CR that changes only those areas the split is worth much more than the targeted run, so the
question is worth asking again if such CRs become most of the work. What the split would add on top
of lead A is not computed: both cut the same minutes.
