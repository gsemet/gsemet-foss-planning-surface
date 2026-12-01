# Inspector, round 5: FIX-REQUIRED

Head `0afb09dc2f9712dbbcfd393563e9376e282375c4`, judged on the uncommitted worktree (rounds 4 and 5) and
`work/pr-body.md`. Confidence 0.92. Copied from the Inspector's reply; not re-run by the Driver.

## Blocking

1. `src/page/modules/plantumlDiagram.ts:158`: unparsable JSON/YAML with a `title`, `!theme blueprint` or a `<style>`
   document background ends `rendered`, source hidden (real engine, light and dark, 16/16 renders), against DIAG-032 S8
   and spec decision 3; already in HEAD.
2. `test/page/plantumlErrorPicture.test.ts:26`: no JSON or YAML failure row has a title, a theme or a style background,
   so the 24 PlantUML tests pass while those failed figures hide their source.
3. `pr-body.md`, Known gaps: no bullet says a JSON or YAML data error with a title, such a theme or a style background
   is missed and hides its source, while Changes says JSON or YAML data errors mark the figure failed (bullet added to
   the local file after this review).

## Minor

- `requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-032.md:132`: Known issues omit the false positive the PR body
  states (salt, boxless mind map or WBS root writing an engine message), and `plantumlDiagram.ts:152` still says such a
  diagram does not match.
- `pr-body.md`, Impacts: the before and after screenshots still read "provisional, to be added", although the round 4
  order asks for them.
- `src/page/modules/plantumlDiagram.ts:171`, carried: earlier commits re-probed only on error pictures; round 4
  findings 1-3 are fixed; compile, 24 tests, limits, markers, boundaries, exports and okfreq lint pass; the fixture
  matches the live engine in 80/80 renders; `just check` not rerun.
