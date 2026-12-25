# CR-684 measures (round 2, final code, Windows 11, 16 logical processors, Shiki 4.6.1)

Other sessions loaded the machine (100% CPU) during much of the measuring.

## C2: the four lines of the trial table

One process per measure, grammar loaded first; an old run is stopped after two minutes.
Script: `scratch/lines.cjs`; old values from round 1: `scratch/lines-old.log`.

| Line | old 100 | old 140 | new 100 | new 140 | new 3,000 |
| --- | --- | --- | --- | --- | --- |
| `f(` + `var .` | 1.7 s | over 120 s | 3 ms | 4 ms | 63 ms |
| `(` + `.end ` | 1.7 s | over 120 s | 3 ms | 3 ms | 76 ms |
| `class A : B { public ` + `[] ` | over 120 s | over 120 s | 19 ms | 21 ms | 35 ms |
| `f(int[` + `, ` | over 120 s | over 120 s | 3 ms | 5 ms | 11 ms |

## C2: slowest line at 3,000 characters

"At once" is the number of sweep processes; the times of a sweep grow with it. No sweep left a line
over 10 s.

| Sweep | Lines | At once | Slowest | Over 3 s |
| --- | --- | --- | --- | --- |
| one piece repeated (`sweep.cjs`, `sweep-final.log`) | 36,540 | 6 | 753 ms | 0 |
| two pieces repeated (`sweep-pairs.cjs`, `sweep-pairs-final.log`) | 30,000 | 8 | 1,432 ms | 0 |
| one long run (`sweep-spaces.cjs`, `sweep-spaces.log`) | 11,280 | 14 | 1,759 ms | 0 |
| word, run, word, run, tail (`sweep-runs.cjs same`) | 49,280 | 12 | 2,882 ms | 0 |
| two runs, random words (`sweep-runs.cjs two`) | 90,000 | 14 | 1,499 ms | 0 |
| three runs (`sweep-runs.cjs three`) | 100,000 | 12 to 14 | 1,864 ms | 0 |
| four to seven runs (`sweep-runs.cjs five`) | 80,000 | 12 | 2,277 ms | 0 |
| mixed pieces repeated (`sweep-runs.cjs mixed`) | 60,000 | 8 | 1,406 ms | 0 |

With 14 at once, some sweeps had lines over 3 s: one piece 10 (up to 4,074 ms,
`sweep-final-14.log`), mixed 138 (up to 5,776 ms, `sweep-runs-mixed-14.log`), two pieces one line
stopped at 10 s and six more. The rows above are their runs with fewer at once.

Each alone:

- The 100 slowest of each set of several runs (`sweep-runs.cjs <worktree> alone <set> 100`): same
  306 ms, two 264 ms, three 402 ms, four to seven 480 ms, mixed 1,425 ms.
- The slowest of the one-piece and one-run sweeps (`solo.cjs`): 1,372 ms at most under load, 565 ms
  when re-run on an idle machine. The slowest of the two-piece sweep (`alone.cjs`): 1,497 ms at most.

So the slowest line found takes under 2 s on its own. It is the slowest found, not a bound.

## Several runs of spaces: round 1 code, final code

`block.cjs` (through `highlightCodeBlocks`); round 1 module rebuilt by `round1.cjs` from the
inspector's patch.

| Line (runs of 1,400 spaces; 990 for three) | Round 1 | Final |
| --- | --- | --- |
| `class C { delegate`, run, `delegate`, run, `x` | 73 s | 0.2 s |
| `class C { operator`, run, `operator`, run, `x` | 71 s | 0.06 s |
| `class C { int`, run, `int`, run, `x` | 28 s | 0.09 s |
| `class C { ref`, run, `(a, b)`, run, `ref`, run, `,` | 38 s | 0.3 s |

The new tests on the round 1 module (`round1-fail.log`): `pass 0, fail 3` (66 s, 24 s, 39 s).

## C1: the test lines, limit 5,000 ms

The tests on a copy of `out/` whose grammar module gives the published grammar (`c1-old.log`, run
while other comparisons ran): 15 tests, 3 pass (the comparisons of colours), 12 fail.

| Test line | Length | Published grammar |
| --- | --- | --- |
| `f(` + `var .` | 140 | 156 s |
| `(` + `.end ` | 140 | 54 s |
| `class A : B { public ` + `[] ` | 64 | 24 s |
| `f(int[` + `, ` | 64 | 24 s |
| `x = (` + ` (a)` | 100 | 22 s |
| `a.b<` + ` <a>` | 66 | 33 s |
| `class A : B { public ` + spaces | 1,500 | 29 s |
| `delegate` twice | 2,827 | 396 s |
| `int` twice | 2,817 | 140 s |
| three runs | 2,993 | 161 s |
| `f(` + `var .` in a C# fence inside Markdown | 140 | 53 s |

The twelfth is the rewrite check.

## C5: one replacement removed

A copy of the compiled module without the `)\s+` replacement of `SPACES_BEFORE_A_SPACE`
(`c5-removed.log`): the rewrite check fails with `a replacement no longer applies where it did`.

## C4: random lines, both themes

Final module, tokens compared one by one (content, both colours, font style):

- `random.cjs`, lines of 50 characters at most, seeds 1 to 5, 200,000 each: 1,000,000 lines, 0 differences.
- `members.cjs` (class members with gaps around the interface name), seed 1 20,000, seeds 2 to 5
  50,000 each: 220,000 lines, 0 differences.
- `longruns.cjs` (words and punctuation with runs of up to 40 spaces or tabs, 200 characters at
  most, about half with a run of 20 or more), seeds 1 to 12, 10,000 each: 120,000 lines, 0 differences.
