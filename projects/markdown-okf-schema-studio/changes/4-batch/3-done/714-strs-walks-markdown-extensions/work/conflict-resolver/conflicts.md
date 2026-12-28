# CR-714 rebase onto CR-718 (1fd0f694)
result: done, `git rebase --onto 1fd0f694 ef8600c1`; 3 commits and messages kept; head 2d750317adb2c6a03ccd61ae6023a0e288c9606c; tree clean; not pushed.
gate: the rules name `just check`; not run (the order says no `just check`, no walks).
ran at adc097c1, aed372bf, 2d750317: `npm run compile && node --test out/test/site/howWeTest.test.js`: pass, 13/13 at each.
ran at each: `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md`:
  2d750317 passed; adc097c1 and aed372bf fail "line 14: a heading needs exactly one blank line before it".
  Same failure on the original 87a8dc32 and 98fb8287; the third commit fixes it. Left as is, to keep every commit.
open: none

## Conflict: test/walks/bench.ts (commit 87a8dc32)
- `Walk` interface: kept the base's members (documentChanges, typeInEditor(text, line?), replaceInEditor, undoInEditor, and the rest) and added the CR's `appliedEdits()`.
- `typeInEditor`: the base's signature covers the CR's `typeInEditor(text)` (no line: at the end); one declaration.
- `openWalk`: kept the base's `openPreview` body, dropped the CR's older return object, added `appliedEdits` to the base's one. `documentChanges` stays beside it (used by the base's walks; `appliedEdits` by markdown-extensions.test.ts).

## Merged by git without conflict
- requirements/tiers/log.md: the CR-714 entry sits under `## 2026-12-28`, after CR-713's and before the CR-710 MyST one.
- alertTitle, mystFeatures, mystPaletteRendering, documents, checkboxToggle, html-policy tests.
- CHANGELOG.md, docs/how-we-test.md ("Groups with acceptance files:" is one line), project guidelines, ci.yml, package.json: the CR changes none; they are CR-718's.

## Not verified
- No walk, acceptance or unit test run besides howWeTest: the CR's walks have only been type-checked against the base's bench.
