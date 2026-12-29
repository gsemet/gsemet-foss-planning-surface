# CR-749 verification

Result: VERIFIED (C1 to C9)
Head: 38601f6932ac1987b192f1aa226d9c262402f445
Base: fe8faaf1a58dd2899e2b72b80afc0b94a6252eab (origin/main)
PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/905 (draft); description not judged
open: none

## The move and the delta (judged at 38601f6)

- `git rev-parse HEAD`, `git ls-remote origin <branch>`, `gh pr view 905 --json headRefOid`: all 38601f6932ac1987b192f1aa226d9c262402f445; `baseRefName` main at fe8faaf1a, `ls-remote origin main` the same; `git status --porcelain`: empty.
- `git rev-parse b5d1943^{tree} fe8faaf^{tree}`: both e59f68aaddb6198d49b3367061a3423fd176fc4d. `git rev-parse 2b3a955^{tree} 850046a8^{tree}`: both c0b2b876a1f08638b6f6d944689fb36f0738a274. The base and the CR commit hold the same files as at the last judged head.
- `git diff --stat 2b3a955 38601f6`: `AGENTS.md | 5 +++--`, 1 file. It is the whole delta.
- `git range-diff 515fa1c0..ed5058ef fe8faaf1a..850046a8`: one commit on each side; the only difference shown is context in `CHANGELOG.md`. `git patch-id --stable` without `CHANGELOG.md`, `requirements/tiers/log.md`, `AGENTS.md`: 6d3df6884f8de699c0e956708c938a901edd2094 for both; the `+`/`-` lines of the two logs are the same (`diff`: "same").

## The docs commit (38601f6, judged at 38601f6)

- `git diff 850046a8 38601f6`: the `test/` bullet of "Structure" in `AGENTS.md`, nothing else.
- What it names exists: `ls -d` shows `docs/how-we-test.md`, `sphinx/tests/`, `sphinx/tests/fixtures/`, `test/security`, `test/release`, `test/build`, `test/integration`, `test/visual`; `git ls-files` shows the acceptance tests under `test/integration/acceptance/`. The removed `tests/fixtures/` does not exist (`ls tests`: "No such file or directory").
- `test/build/test_guideline_isolation.py` reads `AGENTS.md`; it is in the `release-tests` recipe of the `justfile`. Job 162608794381 (`static`) at this head logs `check: release-tests passed (83.0 s)`. Not run here.

## Claims

C1: PASS carried from 2b3a955: same files (trees above). Judged then by `work/verifier/head-2b3a955-unit.log`: "a full Vega text mark with no colour is drawn in the page foreground and font, in light and dark" passes; it failed on the base f2b88ee (`base-unit.log`).

C2: PASS carried from 2b3a955: same files. Same log: "the fill of a full Vega text mark and the config.text.fill of the spec win over the foreground" passes.

C3: PASS carried from a896079: the CR's patch is unchanged and the base changes no chart source, scenario or chart example. Judged then by `head-capture.log` and `base-capture.log` (v27, v28). Jobs `visual` to `visual-4` pass at 38601f6.

C4: PASS carried from a896079: same reason. 5 links from node centre to node centre within 1 px; they miss on the base.

C5: PASS carried from a896079: same reason. No link crosses a label and the treemap labels are black.

C6: PASS carried from a896079: same reason; v29 (export, JavaScript off) and v30 (Restricted Mode). The base's change to `htmlExport.ts` is covered by the visual jobs, which pass at 38601f6.

C7: PASS carried from 2b3a955: same files. Same log: `tests 65, pass 65, fail 0, skipped 0` over `vegaChart`, `chartCsp`, `writingSkill`. Jobs `static-unit` and `static-windows-unit` also pass at 38601f6.

C8: PASS carried from a896079: the CR's patch is unchanged and no picture is new or changed, so none was opened again. The PR's pictures were compared and looked at then.

C9: PASS at 38601f6. `gh pr checks 905` at 16:06Z: `visual-scope`, `static`, `static-unit`, `static-windows`, `static-windows-unit`, `visual` 1 to 4, `equality` 1 to 4, `security`, `embed`, `viewer-graph`, `report` pass; none fails or is pending. Skipped, not counted as green: `acceptance`, `integration`, `perf`, `stress`, `toc-loop`, `gallery`, `release-check` (real VS Code and release jobs, by the project's PR rules). `gh run view 52555467889`: `headSha` 38601f6932ac1987b192f1aa226d9c262402f445, `status` completed, `conclusion` success. No `just check` at this head is recorded; C9 rests on the CI.

## Images

No new or changed image; none opened in this pass. The earlier look (no username, no home folder) stands.
