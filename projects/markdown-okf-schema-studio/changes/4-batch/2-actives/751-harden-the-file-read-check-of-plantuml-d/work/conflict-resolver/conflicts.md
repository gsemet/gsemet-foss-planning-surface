# CR-751 rebase on origin/main (9108e58b3)
rebase: done; CR commit amended, head de0b0ca43d8680eb1ad420370ebab12940acd9a3
gate: `just check` on de0b0ca43, clean tree: PASS (exit 0)
open: none

## CHANGELOG.md (textual conflict, resolved)
Both sides kept under "Unreleased": the CR-751 line first (newest on top, as the file does), then
every line of origin/main unchanged. No BOM before or after.

## requirements/tiers/log.md (auto-merged, layout fix)
Git dropped the blank line between the CR-736 entry and the CR-751 heading. Added back, in the CR commit.

## Semantic conflict: guard #3 and #4 (settled, on the coordinator's order to edit and amend)
- Old lines (withheld) and (withheld): expectations obsolete.
  - PlantUML 1.2026.8 source ((withheld), (withheld), (withheld)): quotes are
    kept, so this is not a library name; the file opened is below a folder named (withheld) or (withheld), inside
    the root. Read from the source, PlantUML not run.
  - origin/main's check (bundled from 9108e58b3 and run) accepts both, except with restricted reads.
- New #3 and #4 climb above the root, in the shape of #1 and #2: (withheld).
- The narrowing ((withheld)): with it removed, #1 to #4 still passed, the second reading refusing
  them too. Added #5 to #8, the same four lines inside an open (withheld) comment, which only the reading as
  written examines. With the narrowing removed in the build output, #5 to #8 all fail; with it, (withheld) passes.
- origin/main's check refuses all 48 variants of the eight lines.
- main's (withheld) is unchanged; no file under src/ changed by this step.
- Other silent dependence on the old rule: the two rules were compared on every (withheld) call of the
  PlantUML tests ((withheld)): no difference. Positive control with the old #4 line: differences
  seen. The CR's two own containment tests (plantUmlIncludes.ts, plantUmlOpenedFiles.ts) already use
  main's rule.

## Checks on the final head
- (withheld): pass. PlantUML tests (`node --import ./scripts/register-myst-patches.mjs --test
  out/test/core/render/plantUml*.test.js`): 142 pass, 0 fail.
- (withheld): pass, unit and release-tests included (the earlier release-tests failure did not recur).
- (withheld), (withheld): also run inside (withheld), pass.
- Gate logs: work/gates/conflict-resolver-just-check-de0b0ca43.txt (pass), -ec95ab3b9.txt (first run, fail).
- No merge commit over origin/main; nothing pushed.
