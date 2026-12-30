# CR-751 rebase on origin/main (9108e58b3)
rebase: done, head ec95ab3b94a1445420205708440709399f6fdc3a
gate: `just check` on ec95ab3b9 + unstaged log.md fix: FAIL (exit 1)
  unit: `the file-read check: guard`, "not refused": guard #3, #4 (9678 pass, 1 fail, 103 skipped)
  release-tests: `test_chained_test_merge_of_a_linear_stack_passes` (`git commit` exit 1, empty stderr);
    its file rerun alone: 21 passed
open: "Semantic conflict: guard #3 and #4" (needs a code or test decision); log.md fix to commit

## CHANGELOG.md (textual conflict, resolved)
Both sides kept under "Unreleased": the CR-751 line first (newest on top, as the file does), then
every line of origin/main unchanged. No BOM before or after.

## requirements/tiers/log.md (auto-merged, layout fix, NOT committed)
Git dropped the blank line between the CR-736 entry and the CR-751 heading. Added back in the working
tree after the rebase; it is the worktree's only modification (`git status`: ` M requirements/tiers/log.md`).
Whoever commits next takes it in.

## Semantic conflict: guard #3 and #4 (not resolved)
- Cases (`GUARD_CASE`, test/core/render/plantUmlFileReadCases.ts), "refused before this change; they stay refused":
  - #3 `!theme t from "<a/../..>" /' c '/`
  - #4 `!theme t from "<a/../..>'/'/`
- CR-751 intent: both are refused.
- origin/main intent (46368e1f4, "fix: read files and folders whose name starts with two dots"; new
  src/core/path/isWithin.ts, used by resource-policy.ts): only a `..` segment or another drive leaves the root.
- Why they clash: `<a/../..>` normalizes to the name `..>`. The old rule (`startsWith("..")`) took it as
  outside; the new rule takes it as a folder inside the root.
- Cause checked: with the old rule put back in memory only, `guard` passes.
- Not checked: what PlantUML itself reads for these two lines; the test was not run at the old head 175c1291d.
- To decide (Coder): if PlantUML reads only inside the folder, these two expectations are obsolete; if it
  reads above it, the PlantUML check must refuse them itself, without undoing main's `isWithin`.
- Side note: in that in-memory run (no `--test`, no patches hook), `hostile lines and texts stay fast`
  failed; it passed in both normal runs.

## Other checks on the rebased head
- `npx tsc -p .`: pass.
- `node --import ./scripts/register-myst-patches.mjs --test out/test/core/render/plantUml*.test.js`:
  141 pass, 1 fail (`guard`).
- `npm run check:limits`: pass. `just requirements-lint`: pass (2 title-length warnings).
- Gate log: work/gates/conflict-resolver-just-check-ec95ab3b9.txt; step logs in the worktree's out/reports/check/.
