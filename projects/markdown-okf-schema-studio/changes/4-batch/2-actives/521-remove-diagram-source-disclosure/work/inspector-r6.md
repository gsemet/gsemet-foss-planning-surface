# Inspector, round 6: FIX-REQUIRED

Head `8042208af35f483c84bcebd1d6862d33c0c783fc`, judged on the uncommitted round 6 worktree and `work/pr-body.md`.
Confidence 0.95. Copied from the Inspector's reply; not re-run by the Driver.

## Blocking

1. `src/page/modules/plantumlDiagram.ts:182`: the engine reads `@startjson5` or `@startjsonc` as JSON, but the kind must
   equal `json`, so unparsable data there now ends `rendered`, source hidden (real engine, light and dark); 8042208
   ended it `error`: a regression of this round.
2. `test/page/plantumlErrorPicture.test.ts:57`: no failed row uses a suffixed start word such as `@startjson5` (nor does
   the fixture), so the 24 PlantUML tests pass while that failed figure hides its source.
3. `pr-body.md`, Known gaps: neither these bullets nor DIAG-032 Known issues say a failing `@startjson5` or
   `@startjsonc` diagram counts as drawn, while Changes says JSON data that does not parse marks the figure failed
   (the local file was amended after this review).

## Minor

- `src/page/modules/plantumlDiagram.ts:182`: `@startebnf2` or `@startebnfx` with a bad rule draws "Syntax error!" and
  ends `rendered`, as on 8042208; whatever fixes the suffixed JSON kinds should cover these or list them as a known miss.
- `src/page/modules/plantumlDiagram.ts:177`, carried: earlier rounds outside this diff were not re-judged, and
  `just check` and preflight were read from the r6 logs (exit 0), not rerun; rerun: 24/24 tests of the two PlantUML test
  files, fixture equal to the live engine in 114/114 renders, 8042208 wrong on 21.
