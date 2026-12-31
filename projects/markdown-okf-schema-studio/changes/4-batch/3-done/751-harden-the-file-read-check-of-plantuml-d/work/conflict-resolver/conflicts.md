# CR-751 rebase on origin/main (dc84f3805)
rebase: done; 3 commits replayed, head 1afa4b336, no merge commit, nothing pushed
gate: `just check` NOT run (the coordinator's order); run instead on 1afa4b336: `just dev`, `npx tsc -p .`,
  the plantUml and writingSkill tests (167 pass, 0 fail), `check:limits`, `check:boundaries`,
  `just requirements-lint`: all exit 0
open: none

## CHANGELOG.md (commit 1 of 3)
All three new lines of main kept, then the CR-751 line, then the older lines. No line of main is missing.

## src/core/render/plantUmlIncludes.ts, imports (commit 1 of 3)
Both kept: main's import of the include line pattern, and the CR's imports of its new modules. The
type import the CR dropped stays dropped.

## src/core/render/plantUmlIncludes.ts, constants (commit 1 of 3)
Neither copy kept, because each side had moved one constant out of this file:
- the include line pattern: main moved it, unchanged, to plantUmlIncludeLine.ts, shared with the
  reading of diagram elements. The check of the lines as written now uses that one;
- the sprite line pattern: the CR moved it, unchanged, to plantUmlLineReads.ts.
main made no other change to the file-read logic, so nothing else had to move into the CR's modules.

## requirements/tiers/log.md, docs/user/plantuml.md (auto-merged, read)
Every entry of main is there, with the CR's; the blank lines are right.

## Is the text PlantUML receives still the text judged? Yes
- In plantUmlRenderer.ts the same `source` goes to the check and then to the JAR or command. main did not
  change that file, nor anything under src/session, src/host-vscode, src/host-api or src/node-services.
- The comment features read the diagram's text and the drawing; they add no mark and rewrite nothing before
  PlantUML runs. This is from reading the code; PlantUML was not run.
- The strict reading keeps its own, wider include pattern (plantUmlCommands.ts); not merged with main's.

## Commit count
The order said 4 commits; the branch had 3 over its old base (de0b0ca43, 5b61255ae, d22ac7dc2). All 3 are
replayed, with message and trailer; `git range-diff` shows commits 2 and 3 identical.

## Other checks
- main's PlantUML comment tests (core and session) and diagramTarget: 75 pass, 0 fail.
- `check:exports` and `check:markers`: pass.

---

# Earlier rebase, on 9108e58b3 (kept as written)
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
