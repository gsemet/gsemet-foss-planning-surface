# CR-684 measures (round 1, final code, Windows 11, 16 logical processors, Shiki 4.6.1)

## C2: the four lines of the trial table

One process per measure, grammar loaded first; an old run is stopped after two minutes.
Script: `scratch/lines.cjs`; old values: `scratch/lines-old.log` (timed while other commands ran).

| Line | old 100 | old 140 | new 100 | new 140 | new 3,000 |
| --- | --- | --- | --- | --- | --- |
| `f(` + `var .` | 1.7 s | over 120 s | 3 ms | 4 ms | 51 ms |
| `(` + `.end ` | 1.7 s | over 120 s | 3 ms | 3 ms | 64 ms |
| `class A : B { public ` + `[] ` | over 120 s | over 120 s | 19 ms | 24 ms | 37 ms |
| `f(int[` + `, ` | over 120 s | over 120 s | 4 ms | 4 ms | 16 ms |

## C2: slowest line at 3,000 characters

| Sweep | Lines | Slowest, 8 processes at once | Over 10 s |
| --- | --- | --- | --- |
| one piece repeated (`scratch/sweep.cjs`, `sweep-final.log`) | 36,540 | 627 ms | 0 |
| two pieces repeated (`scratch/sweep-pairs.cjs`, `sweep-pairs-final.log`) | 30,000 | 479 ms | 0 |
| one long run of spaces or tabs (`scratch/sweep-spaces.cjs`, `sweep-spaces.log`) | 11,280 | 1,689 ms | 0 |

Alone (`scratch/solo.cjs`): 1.8 s for `class A : B { public operator` + tabs + `(`, the slowest found;
1.6 s for `public A() : base(implicit operator` + tabs + `[`. None over 3 s.

## C1: the test lines, limit 5,000 ms

| Test line | Length | Published grammar | Rewritten |
| --- | --- | --- | --- |
| `f(` + `var .` | 140 | 128.6 s | 0.35 s (first test, patterns compiled) |
| `(` + `.end ` | 140 | 35.9 s | 1 ms |
| `class A : B { public ` + `[] ` | 64 | 17.9 s | 11 ms |
| `f(int[` + `, ` | 64 | 13.0 s | 1 ms |
| `x = (` + ` (a)` | 100 | 15.8 s | 4 ms |
| `a.b<` + ` <a>` | 66 | 16.4 s | 1 ms |
| `class A : B { public ` + spaces | 1,500 | 13.8 s | 0.18 s |
| `f(` + `var .` in a C# fence inside Markdown | 140 | 35.5 s | 0.11 s |

Margin: the slowest rewritten case is 14 times under the limit; the fastest published case is 2.6
times over it.

## C4: random short lines, both themes

Final module, tokens compared one by one (content, both colours, font style):

- `scratch/random.cjs`, seeds 1 to 5, 200,000 lines each: 1,000,000 lines, 0 differences.
- `scratch/members.cjs` (class members with long gaps around the interface name), seed 1 20,000
  lines and seeds 2 to 5 50,000 each: 220,000 lines, 0 differences.
