# CR-724 verification (delta): VERIFIED

Head: d30e79bf7a3873cf93959b4e9802c7f8e1c4f29c

open: none
C1-C13: PASS. Full pass at 8147b64d (only C6 failed), then this delta pass.
d30e79bf7 is a restack of 3d845ff8: same 4 commits in range-diff, same tree (e1053a80), so what holds for one holds for both.
Steering question (does the JAR read a file through the two private forms that the head accepts and main refuses): NO, see below.

## Basis

Judged at d30e79bf7 (remote branch head = PR 876 head; origin/main ea11446b). `<worktree>` is the CR worktree, `<v>` is `work/verifier`, `<private>` is the private probe folder outside the planning surface.
`npm run compile` in the worktree: exit 0; git status clean after all runs. I ran targeted tests only; no suite or gate. The JAR was not run in this pass.

## Claims

C1: PASS, carried from 8147b64: the delta does not touch it. `node --test` on the compiled `plantUmlJarIncludes.test.js` and `updateTool.test.js`: 39 pass, 0 fail (`<v>/node-targeted.log`). Re-read at d30e79bf7 after the restack: the `update` recipe still makes its three calls through the installed `ncu` with no `--package=npm-check-updates`, and `npm-check-updates` is a devDependency.

C2: PASS, carried from 8147b64: the `update` recipe is unchanged. Disposable clones: after `npm ci`, three calls of the locked 23.1.1 from the clone's `node_modules` (`<v>/evidence/c2-ncu-calls.log`); without `node_modules`, exit 1 at the first call and the lock file unchanged (`c2-absent.log`).

C3: PASS, carried from 8147b64: catalogs, script and tests unchanged by the delta; both catalogs still name ref v1.18.0 and package.json is 1.18.0. `pytest test/build/test_plugin_manifests.py test/build/test_release.py`: 117 passed (`<v>/pytest-targeted.log`).

C4: PASS, carried from 8147b64: same files and run; the version commit moves `ref` in both catalogs only, and uncommitted edits of either catalog are refused.

C5: PASS, carried from 8147b64: the catalogs are unchanged and the install reads the tag. `claude plugin validate . --strict` exit 0; Claude Code and Codex, temporary profiles, installed 1.18.0 with `skills/` identical to v1.18.0 byte for byte (`compare-claude.log`, `compare-codex.log`). The disclosures of that pass (Codex fetched into scratch, a path-length retry, install notes) still apply.

C6: PASS at d30e79bf7.
- DIAG-048 now says: "With the PlantUML 1.2026.8 JAR, `!includeurl`, the unquoted includes with no space, the image forms and `sprite` are read; the quoted includes with no space and `!import` were not seen to read a file and are refused as a precaution." `requirements/tiers/log.md` carries the same sentence.
- That sentence matches what I measured at 8147b64d with the official 1.2026.8 JAR (`<v>/evidence/jar-probe.log`, `jar-probe-allow-parent.log`; carried: same JAR, not rerun).
- A form not read is still refused: every line of that probe, checked again at this head without any process: 80 rows, 80 refused, 0 accepted (`<v>/delta/check-only.log`).

C7: PASS at d30e79bf7. `node --test` on the compiled `plantUmlJarIncludes.test.js`: 38 pass, 0 fail, 0 skipped, with "the other forms that read a file are checked like an include". All compiled `plantUml*.test.js`, with `--import ./scripts/register-myst-patches.mjs`: 85 pass, 0 fail. Before the change (carried from 8147b64d, test file and main's module unchanged): 29 pass, 9 fail (`<v>/node-before-change.log`).

C8: PASS at d30e79bf7. Same run: "a new form that leaves the workspace shows the message and starts no process".

C9: PASS at d30e79bf7. Same run: "a file included with !includeurl is followed into its own includes".

C10: PASS at d30e79bf7. Same run: "long hostile lines of the new forms are checked in linear time", 244 ms for the whole test.

C11: PASS at d30e79bf7. Same run: "a name that reads no file is not refused".

C12: PASS, carried from 8147b64: the reading code is unchanged; the installed copy was identical to the checkout's `skills/`. CI job visual-3 at d30e79bf7: 28 examples read from the installed writing skill, 175 pass, 0 fail, 0 skipped.

C13: PASS at d30e79bf7.
- `work/just-check-r7.log` (cited, not rerun): first line "check: format passed (0.6 s)", last "check: passed". The log names no SHA; `$CHANTIER handoff CR-724` records the pass "before push at 3d845ff81", the same tree.
- CI is no longer pending: the restack removed the conflict (PR 876 mergeable) and CI ran at d30e79bf7. Every job that ran passes; integration, acceptance, perf, stress, toc-loop, pages, gallery and the release jobs are skipped (`<v>/delta/pr-checks.log`).

## The two private forms (names only)

The head refuses both, as origin/main does.
- Exact private texts and their variants, direct and in an included file, workspace and restricted: 32 rows, main refuses 24, head refuses the same 24 with the same message; the other 8 are controls both accept (`<private>/verifier-delta/probe.log`).
- Search around the changed condition: 600,000 cases, 0 refused by main and accepted by the head.
- Differential rerun of `out/cr724-diff/`, seed 11: 3,657,083 cases, 1,432,335 refused by main, 0 of them accepted by the head (`<private>/verifier-delta/differential.log`).
- Code: the one change to the check since 8147b64d only narrows an exemption, and what it still exempts origin/main does not examine.

So the answer is No. It rests on the check's answers, the code and these bounded searches (Windows path handling), not on a JAR run: a refused diagram starts no process, so what the JAR would do with these inputs does not enter the answer and is not claimed here.
As `work/coder/r7.md` records, no test in the repository guards this narrowing.

## Scope

Deeper preprocessor forms are out of this CR and were not probed. The PR description was not judged. No image was captured.
