# CR-580 verification after coder round 4 (study, D10: no code change, no PR, no description, no long gate)

Head: 132e222bc9e60b9259810d08ecd1a79f31e6c87d

Judged: the move since `work/verify-r3.md` (NOT VERIFIED on claim 2). Claim 2 anew; claims 1, 3,
4 and 5 as far as round 4 touched their files. Result: the five claims hold (claim 1 with the
limits of the earlier judgment, claim 5 with the STATUS exception named there).

Placeholders: `<CR>` this CR's folder, `<changes>` the project's changes folder, `<code>` the
CR's worktree. Verification scripts are in `<CR>/work/verifier/`.

`git -C <code> rev-parse HEAD` prints `132e222bc9e60b9259810d08ecd1a79f31e6c87d`;
`git -C <code> status --porcelain` prints nothing.

## What round 4 changed (at 132e222)

`sha256sum -c work/verifier/evidence/hashes-before.txt --quiet` (the 42 files hashed at the
earlier judgment): exit 1, four files differ: `experiments/02-gates.md`, `03-agents.md`,
`04-program.md`, `README.md`. The other 38 are unchanged.

`git diff --stat 8029e2f19~1 -- experiments work/gates` (planning surface): those four files and
the new `04-split-misses.py`, `193 insertions(+), 7 deletions(-)`. `work/gates/` is git-ignored
there, so the new `work/gates/split-misses.md` is not in that diff and is not published. I read the
whole diff: in `02-gates.md` only the split's section changed; in `03-agents.md` the faster-model
figure and the brief's precision cost; in `04-program.md` three rows of "Not proposed"; in the
README one row.

## Claim 2: each lead has minutes per CR and a traced precision cost. HOLDS (at 132e222)

**Split, the point that failed.** `02-gates.md` now has "Precision cost: the failures a CR would no
longer meet", and the split's row of `04-program.md` states it too: of 97 reds, 12 lost before the
merge with 26.5 % of the tests moved, 8 with 11 %, with the guard that would show a loss.

Rerun on a copy of `work/gates/` (removed afterwards), with the README's command:
`python 04-split-misses.py --code <code> --data <copy> --test-log <copy>/test-132e222b.log`: exit 0;
`cmp` with the kept `split-misses.md`: identical.

Checked from the raw files, without the script's own reading:
`python work/verifier/check_split_misses.py <CR>`:

```text
rows 97 raw reds 100 in table not raw: []
raw not in table: CR-399 test_startup_manifest (CI); CR-438 test_stack_chain_cards, test_startup_manifest (local)
wrong kind: []
26.5 lost 12 CRs 12 {'touches none': 6, 'only': 6}
    rows against the supposition: []
11.0 lost 8 CRs 8 {'only': 8}
    rows against the supposition: []
CRs with a red 69
```

The three raw reds left out are of two test files that `find <code>/skills/chantier/scripts/cli/tests`
no longer finds (0 and 0), as the report says. The twelve and eight lost CRs and test names are
those the report names. `python work/verifier/check_moved_sets.py <CR> <code>`:

```text
26.5 % (mostly): 65 files, 327 s, 26.5 %
11.0 % (only): 24 files, 137 s, 11.0 %
```

Named causes: `forge-red.json` holds `test_serve_webui` (one same test) red on `just check
(macos-latest)` for CR-491 and CR-492, and `ci.yml` line 23 is
`continue-on-error: ${{ matrix.os == 'macos-latest' }}`; it holds
`test_live_link::test_the_refusals_of_several_boards` red on three `main` pushes and on CR-438.
The `NO_COLOR` cause of CR-515 and CR-567 is the one `02-gates.md` (c) already gave.

Minutes: unchanged (8 to 10 min off the median, 4 at the smaller share).

**Lead D.** Shorter brief: `03-agents.md` and `04-program.md` now state "precision cost: not
measured", why, and the guard. Minutes: "well under half a minute", from `agents-figures.md`
(unchanged). Faster model: "at most about 2.4 min" now agrees with its terms
(0.8 + 0.1 + 0.5 + 3.3 = 4.7, half 2.35); cost stated as not measured, with guards. "Not measured"
is what is stated for both: no figure of a precision loss exists for lead D.

**Lead A.** Holds, carried from 132e222: round 4 changed neither its text (diff above) nor its data
(hashes above).

Limits of the new text, none changing a total:

- "If the new project keeps its own `surface-board` unit ... the loss is 2 at 26.5 % and 4 at 11 %"
  counts only the reds of CRs changing those areas only. The total loss at 26.5 % would then be
  12 - 4 = 8, not 2.
- CR-460's lost red at 11 % is the same `test_live_link` test the report calls flaky by sign for
  CR-438; this is not said.
- "One of the six has neither a machine cause nor a sign of flakiness" holds only if the two
  macOS-only reds are counted as having one; the report shows the same test on two CRs and a
  non-blocking job, not a proven cause.

## Claim 1: the timeline and its rerun. HOLDS, with limits

Carried from 132e222: `01-measure.py`, `01-timeline.md` and `measure.json` are unchanged (hashes
above). The limits listed in `work/verify-r3.md` stand.

## Claim 3: the split's share from a durations log at a named main sha. HOLDS (at 132e222)

The log and the share tables are unchanged. `python work/verifier/check_durations.py <CR>` again:

```text
log: 1236 s over 213 files with duration lines; outside tests/: 0.0 s; tsv files: 213
files differing by over 0.1 s: 0
any: 570 s, 46.1 %
```

## Claim 4: the program is ranked and states the 30 %. HOLDS (at 132e222)

Round 4 changed only "Not proposed" rows of `04-program.md`; the ranking, the 30 % passage and the
sinks are not in the diff. `python work/verifier/check_titles.py <CR>`: seven entries, titles of
43 to 68 characters, totals 11 to 43 min (12 % to 46 %), as before.

## Claim 5: no session, transcript or agent id, no home folder path. HOLDS outside STATUS (at 132e222)

`STATUS.md` and `STATUS.json` are written by chantier's CLI and git-ignored in the planning surface
(`git check-ignore -v`: `changes/.gitignore` lines 2 and 3), so they are not published. As
instructed, their hits are reported and the claim is judged on the other files. Read literally ("a
search of the CR's folder"), these two files do hit:

| file | line | what it holds |
| --- | ---: | --- |
| `STATUS.md` | 42 | the worktree's path, with the home folder and user name |
| `STATUS.md` | 43 | the Driver's agent id |
| `STATUS.json` | 183 | the worktree's path, with the home folder and user name |
| `STATUS.json` | 184 | the Driver's agent id |

(`python work/verifier/status_hits.py <CR>` and `status_known.py <CR> <changes>`; line numbers move
when the CLI rewrites them.)

Other files, the new script and `split-misses.md` included:

- `python work/verifier/search_known.py <CR> <changes> <code>`: `known ids from 41 record files: 48;
  CR files holding one: {'STATUS.json': 2, 'STATUS.md': 2}`; user's git name:
  `CR files holding one: []`; the test log's id-shaped strings: `4 distinct; found in the tracked
  sources: 4; not found: 0`.
- `python work/verifier/search_ids.py <CR>`: `files searched: 70; hits: 34`: 4 in the two STATUS
  files, 30 in `work/gates/test-132e222b.log` (the repository's test fixtures, as before).
- No `__pycache__` in `experiments/`.

VERIFIED
