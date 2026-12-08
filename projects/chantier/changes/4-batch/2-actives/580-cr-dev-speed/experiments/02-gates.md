# 02 Gates: lead A, and the share of the web UI and the board

Measured on 2026-12-08, at main `132e222b`, on the owner's Windows machine. Tables behind every
figure: `work/gates/gates-figures.md` (`02-analyse.py`), `work/gates/test-files.tsv`,
`work/gates/test-132e222b.log` (`pytest --durations=0`), `work/gates/check-parts-132e222b.tsv`,
`work/gates/scenario-units.md`, `work/gates/agents-figures.md` and `work/gates/whatif.md`.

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

During a batch the runs are slower than on an idle machine (logs kept in the CR folders, batches 32
and 33): `just check` median 4.0 min over 122 runs (max 64.0), dry run 6.8 over 80 (max 62.4),
long gate 11.5 over 56 (max 29.3).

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

**Minutes per CR.** Only a stack's top owes it, so most CRs of batch-33 pay little: 19 CRs hold a
long-gate log between go and ready (median 20.6 min in those; the median over all CRs is 0). On
the path, mean 8.2 min per CR: 4.3 the Driver's, 3.8 the workers'.

| narrowing | min saved per CR: mean | median | off the batch-33 median | precision cost |
| --- | ---: | ---: | ---: | --- |
| workers no longer run it; the Driver's run at the pushed head stays | 3.8 | 0.1 | 5 min | none: the same gate still runs at the head that ships |
| no local run at all; a Windows CI job instead | 4.3 more | 0.2 | 1 min alone | none if CI runs it on Windows; how long it takes on a CI runner is not measured |
| no Windows run at all | 8.2 | not estimated | not estimated | unknown: 2 undetermined reds, and Windows coverage is lost. Not proposed |

## Candidate (b): a `just check` aimed at what the CR touches

Two selection rules, replayed on the 233 archived CRs of batches 24 to 33 with their PR's files,
against today's test files:

| rule | test time still run: median | mean | CRs still running 90 % or more | red test files it would have run |
| --- | ---: | ---: | ---: | ---: |
| `imports`: the changed test files, and those importing a changed module | 13 % | 35 % | 57 | 17 of 27 |
| `package`: also those importing anything of the changed package | 65 % | 57 % | 98 | 21 of 27 |

Missed by `imports`: `test_board` (CR-345), `test_triage_moves` (CR-437, 438, 459),
`test_launch_modes` and `test_live_link` (CR-438), `test_serve_webui` (CR-491, 492),
`test_host_pointers` (CR-538), `test_reload_rules` (CR-546).

**Minutes saved.** Applied to the workers' whole-suite runs only (the Driver's pre-push run and CI
keep the whole suite): mean 9.2 min per CR, median 8.4; 8 min off the batch-33 median.
Applied to the Driver's pre-push run too: about 3.3 min more, mean (5.0 min x 0.65).

**Precision cost.** A selected run misses a share of what a whole run catches (10 of 27 red files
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

| local gate before the push | the CI job that repeats it | what CI does not cover | runs recorded (b32-33) | red | first to catch, and would CI have caught it | mean min on the path |
| --- | --- | --- | ---: | ---: | --- | ---: |
| `just check` | `check`, three OSes | nothing | 68 | 1 | CR-515: two screen-colour tests, from `NO_COLOR` set on the machine; CI would not see it, and it is no defect of the product | 5.0 |
| `just eval-dry-run` | `eval-dry-run`, ubuntu only | Windows | 51 | 1 | CR-561: `dry_run.py` itself; the ubuntu job would have caught it | 7.0 |
| long gate | `scenario`, ubuntu only | Windows | 30 | 7 | see (a) | 4.3 |
| `just mod` | none | all of it | 4 | 0 | keep: nothing else runs it | under 0.1 |

Batches 24 to 31, for the length of the view: `just check` 136 records, 1 red (CR-481, an import
cycle that a test finds; CI runs the same test); dry run 29, none red.

The dry run is four times slower here (443 s on the idle Windows machine) than on CI's ubuntu job
(1.8 min).

**Dropping the Driver's pre-push `check` and dry run** (CI becomes the gate): mean 12.0 min per CR,
median 11.1; 15 min off the batch-33 median. **Precision cost:** no failure that nothing later
would catch, in 119 recorded runs, if a Windows dry-run job is added to CI. Without that job, the
Windows run of the dry run is lost. A red found by CI instead of locally costs one more CI run
(at most 2 of 119 runs).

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

233 archived CRs, merged diffs: web client 25 (11 %), terminal client 9 (4 %), surface server 70
(30 %), forge hub 40 (17 %), writer 8 (3 %), any of them 100 (43 %). Source changes in those
areas only: 32 (14 %). So 57 % of CRs touch none.

### The comparison, and the answer

- **The split, at most:** a CR touching none of them (57 %) would skip at best the "mostly" share,
  about 0.74 min of a 2.8 min test run. Over 4.9 runs per CR that is about 2 min per CR on average,
  plus under 2 min of CI wait. This is an estimate, and an upper one: about 4 min per CR.
- **Lead A's targeted run** on the workers' runs alone gives 9.2 min per CR on average (median 8.4),
  whatever the CR touches, with no new repository.
- **Standing cost of the split (D4):** the API between two repositories becomes a versioned
  contract to keep, with two versions, two releases and two CIs.

**Not recommended.** The share that could move is not large, and the targeted run already gives
more.
