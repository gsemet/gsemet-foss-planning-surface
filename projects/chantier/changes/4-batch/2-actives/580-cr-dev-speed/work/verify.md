# CR-580 verification (study, D10: no code change, no PR, no description, no long gate)

Head: 132e222bc9e60b9259810d08ecd1a79f31e6c87d

Judged: the five claims of the specification's "Evidence" section, on the files of the CR folder.
Result: claims 1, 3, 4 and 5 hold (claim 1 with limits, claim 5 with the exception named there).
Claim 2 does not hold: **the split has no stated precision cost**.

Placeholders: `<CR>` this CR's folder, `<changes>` the project's changes folder, `<code>` the
CR's worktree. Scripts of this verification are in `<CR>/work/verifier/`.

`git -C <code> rev-parse HEAD` and `rev-parse origin/main` both print
`132e222bc9e60b9259810d08ecd1a79f31e6c87d`; `git -C <code> status --porcelain` prints nothing.

`sha256sum -c work/verifier/evidence/hashes-before.txt --quiet` (from `<CR>`, after all reruns):
exit 0, 42 files of `experiments/` and `work/gates/` unchanged. All reruns wrote into copies under
`work/scratch/`, removed afterwards.

## Claim 1: the timeline, its medians, guards, and the rerun. HOLDS, with limits (at 132e222)

**Rerun, as the README says**, `--out` and `--data` pointing at copies, the three header sentences
of `01-timeline.md` passed as `--note`:

`python 01-measure.py --changes <changes> --code <code> --out <copy> --data <copy> --batches 32,33 --earlier 24-31 --note ...`

- with the cached forge files: `CRs measured: 63; median go to ready: 95 min`, exit 0; `diff` of
  `01-timeline.md`: no difference (exit 0); `cmp` of `measure.json`: identical (exit 0).
- with an empty data folder, so the forge is read again: same output, `diff` of `01-timeline.md`:
  no difference (exit 0).

**Scope, source column, medians, guards.** `python work/verifier/check_scope.py <changes> <CR>`:

```text
batch-32 record: 5 merged with a PR, 7 dropped with none; batch-33: 59 merged with a PR, 1 release
sections 65
no rows: [(32, 'CR-523', '492', 'Not counted: no ready hand-back is recorded.')]
rows without source: []
sources: STATUS 1026; gate log (own time) 110 + 103; forge 149; gate log (file times) 4
median from headers [32] 157.5 86 353 4 / [33] 94 25 211 59 / [32, 33] 95 25 353 63
guards [32] CRs 5 rounds 10 NOT VERIFIED 3
guards [33] CRs 59 rounds 112 NOT VERIFIED 38
guards [32, 33] CRs 64 rounds 122 mean 1.91 NOT VERIFIED 41
```

**Both ends, read independently** (go and hand-back from each CR's STATUS steps, green CI from the
cached runs). `python work/verifier/check_ends.py <CR> <changes>`:

```text
CRs whose ends differ from measure.json: []
32 4 157.5 85.9 352.8
33 59 94.0 25.5 211.0
32+33 63 94.7 25.5 352.8
```

These equal the report's tables (158, 94, 95; guards 10/3, 112/38, 122/41). Red `main`: the report
gives 15 and 26 push runs of `main`, none failed or re-run, reproduced by the rerun.

**Limits the report states itself** (its header): no events (D8 not done, batch-33's journal is
gone, so there is no copy of it in the folder); the go is the first dated STATUS step; a wait has a
row only after a blocked hand-back, not at every gap; CR-523 (PR 492) has no step rows, having no
ready hand-back; CR-562 is counted with no green CI at its head. The first and last ones aside,
the claim's words "every CR" and "per wait" are met only within these stated limits.

**Limits found that no report states** (they change no median):

- CR-537: `gh pr view 519` gives `state CLOSED, mergedAt null`, while the batch record says merged.
  So it has no merge-wait row (`merge wait nan min` in its header) and is the one CR left out of the
  red-`main` check (`0 of 58` against 59 CRs). No push run of `main` of batch-33 failed.
- The specification's section 2 asks the guards "per CR and in total". Rounds are given per CR;
  NOT VERIFIED verdicts only as a total and a mean: the per-CR tables show 26 of the 41 (verdicts
  after the first ready hand-back are not rows). Per-CR counts are in `measure.json` only.
- The rows marked approximate use file times: they reproduce on this machine.

## Claim 2: each lead has minutes per CR and a traced precision cost. DOES NOT HOLD (at 132e222)

**Reruns of the analysis scripts on a copy of `work/gates/`**: `02-analyse.py`,
`02-gate-records.py`, `02-scenario-units.py`, `04-whatif.py`, each exit 0; `cmp` against the kept
files: `gates-figures.md`, `test-files.tsv`, `gate-records.md`, `gate-records.tsv`,
`scenario-units.md`, `whatif.md` all identical. Not rerun: `02-forge-ci.py`, `02-time-check.py`,
`02-time-dry-run.py` (machine timings) and `03-agents.py` (reads the host's records);
lead D's figures were read against `work/gates/agents-figures.md`.

- **Lead A: holds.** Minutes per CR in `02-gates.md` and `whatif.md` (alone: 11, 8, 5, 5, 15, 8,
  1 min off the batch-33 median); precision cost stated per candidate and traced to
  `gate-records.md` and `gates-figures.md` (for example `Of 27 red test files that still exist:
  imports would have run 18`; long gate `red: 39`, CI `green: 19, no CI run: 15, red: 5`).
- **Lead D: holds, weakly.** Minutes: model time 18.8 min per CR (`agents-figures.md`), a faster
  model "at most about 3 min", briefs "well under half a minute". Precision cost of a faster model:
  stated as not measured, with the guards that would show a loss. No precision cost is stated for a
  shorter brief. The report's own terms (half of 0.8 + 0.1 + 0.5 + 3.3) give 2.35 min.
- **Split: does not hold.** Minutes are there (8 to 10 min off the median at 26.5 %, 4 at 11 %).
  **No precision cost is stated**: nothing says what failures a CR would no longer meet when it
  stops running the other project's tests (the supposition `04-whatif.py` makes), nor that there is
  none. What is stated is the standing cost of D4 (versioned API, two versions, releases and CIs),
  which is not a precision cost (D3).

`python work/verifier/split_cost.py <CR>` (words: precision, guard, catch, miss, lost, lose, break,
nothing later, defect, safeguard, NOT VERIFIED, rounds, red main):

```text
02-gates.md lines 194-278: 0 hits []
04-program.md split rows: 1, with a hit: 0
```

I also read both passages whole: `02-gates.md`, "The web UI and the board: the split (D4)", and the
split's row of `04-program.md`, "Not proposed".

## Claim 3: the split's share comes from a durations log at a named main sha. HOLDS (at 132e222)

First line of `work/gates/test-132e222b.log`:

```text
# sha 132e222b | uv run --locked --group dev pytest -q -n auto --dist worksteal --durations=0 --durations-min=0 | 169.3 s | exit 0
```

Last line: `3829 passed, 39 skipped in 167.56s`. `132e222b` is `origin/main`.
`python work/verifier/check_durations.py <CR>`:

```text
log: 1236 s over 213 files with duration lines; outside tests/: 0.0 s; tsv files: 213
files differing by over 0.1 s: 0
any: 570 s, 46.1 %
forge hub: 447 s, 36.2 %
surface writer: 96 s, 7.8 %
surface server: 295 s, 23.9 %
web client: 32 s, 2.6 %
terminal client: 11 s, 0.9 %
```

These are the shares of `02-gates.md`; its 26.5 % and 11.0 % rows are reproduced by the
`02-analyse.py` rerun (claim 2). The shares are of test time summed over the workers.

## Claim 4: the program is ranked as in section 7 and states the 30 %. HOLDS (at 132e222)

`python work/verifier/check_titles.py <CR>` (rank, name, title length, lead, alone, added, total):

```text
1 worker-dry-run 61 A 11 min | 11 min | 11 min (12 %)
2 ci-shards 58 A 8 min | 8 min | 19 min (20 %)
3 targeted-tests 68 A 8 min | 7 min | 26 min (27 %)
4 ci-is-the-gate 55 A 15 min | 15 min | 41 min (43 %)
5 one-long-gate 55 A 5 min | under 1 min | 41 min (44 %)
6 dry-run-parallel 43 A 5 min | 0 after 1 and 4 | 41 min (44 %)
7 long-gate-in-ci 57 A 1 min | 2 min | 43 min (46 %)
```

Read in `04-program.md`: every title is at most 72 characters; each entry has its lead, gain, size,
rules or cards touched, standing cost and precision guard; the order by gain against cost is a
judgment and is defensible. "Does it reach 30 %": yes, 32 % for the set that keeps every gate before
the PR, said to be fragile (28.8 % at 90 % of the gains, 29.0 % without the untried parallel dry
run); 44 % with entry 4. The same figures are in the reproduced `whatif.md`. Sinks are put as
questions, none ranked; neither fewer closing steps nor smaller CRs is proposed.

## Claim 5: no session, transcript or agent id and no home folder path. HOLDS outside STATUS (at 132e222)

**What I did, so that you can see it:** `STATUS.md` and `STATUS.json` are written by chantier's CLI
for every CR and no role of this CR can edit them. On the orchestrator's instruction I report their
hits exactly, as a limit of the CLI outside this study, and judge the claim on every other file.
**Read literally ("a search of the CR's folder"), the claim is not met because of these two files**,
and the planning surface is public.

Hits in them (line numbers at the time of this verification; the CLI rewrites these files):

| file | line | what it holds |
| --- | ---: | --- |
| `STATUS.md` | 34 | the worktree's path, with the home folder and user name |
| `STATUS.md` | 35 | the Driver's agent id |
| `STATUS.json` | 130 | the worktree's path, with the home folder and user name |
| `STATUS.json` | 131 | the Driver's agent id (`agent`) |

Every other file:

- `python work/verifier/search_known.py <CR> <changes> <code>` (every agent, session, transcript and
  thread value of the batch records, `events.jsonl` of the running batch and its STATUS files):
  `known ids from 40 record files: 42; CR files holding one: {'STATUS.json': 2, 'STATUS.md': 2}`
  (the two values are parts of the one Driver id above). The user's git name was found in no study
  file (its one hit was a pattern in my own search script, since removed).
- `python work/verifier/search_ids.py <CR>` (patterns for UUIDs, agent, API and thread ids,
  transcript files, home paths, user name, addresses). Hits outside STATUS are all in
  `work/gates/test-132e222b.log`: 12 strings of 32 hex digits, 6 shaped like an agent id, 12
  addresses of the `git@...com` kind. `search_known.py` on them:
  `4 distinct; found in the tracked sources: 4; not found: 0`. They are test fixtures of the
  repository, not ids of a real session or agent.

There is no copy of batch-33's events to search (D8 not done).

NOT VERIFIED
