# Inspector, round 4: FIX-REQUIRED

Head `0afb09dc2f9712dbbcfd393563e9376e282375c4`, judged on the uncommitted round 4 worktree and `work/pr-body.md`.
Confidence 0.96. Copied from the Inspector's reply; not re-run by the Driver.

## Blocking

1. `src/page/modules/plantumlDiagram.ts:171`: a `'` or `/' '/` comment, `!theme`, `!$a`, `skinparam` or YAML front
   matter before `@startebnf` leaves a failing grammar rendered, source hidden (real engine, light and dark); base
   showed it; no test.
2. `src/page/modules/plantumlDiagram.ts:173`: a drawn grammar with a `(* Syntax error! *)` comment under
   `!option handwritten true` or `!theme sketchy-outline` ends error, source shown (preview page, light and dark),
   against the order and DIAG-032 S8; no test.
3. `src/page/modules/plantumlDiagram.ts:180`: a drawn grammar with `mainframe Syntax error!` ends error, source shown
   (preview page, light and dark), so a drawn diagram that writes those words is taken for an error, against the order;
   no test.
4. `pr-body.md`, Known gaps: the first bullet tied the missed EBNF error to `!include` only (corrected in the local
   file after this review).
5. `pr-body.md`, Autonomous decisions: "a drawn diagram that writes those words still counts as drawn" was untrue for
   cases 2 and 3 (corrected in the local file after this review).

## Minor

- `requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-032.md:140`: the Known issue names only the include case, not
  lines before `@startebnf` in the diagram itself.
- `test/page/modules/plantumlDiagram.test.ts:453`: the fixture's capture script is not in the repository, although
  DIAG-032 says a new engine release needs the fixture captured again.
- `pr-body.md`, Changes: the engine bullet omitted the JSON, YAML and unsupported-kind pictures (corrected in the local
  file after this review).
