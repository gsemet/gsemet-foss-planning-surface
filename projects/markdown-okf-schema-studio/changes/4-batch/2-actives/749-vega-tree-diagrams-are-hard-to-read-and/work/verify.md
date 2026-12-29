# CR-749 verification

Result: VERIFIED (C1 to C8); C9 UNVERIFIED (CI still running at this head)
Head: 2b3a95599df65920208e40b701ab95db87ef8f44
Base: b5d1943dbab206ab6ad260c102ef884fbe6c87be (stack move from ed5058e on 515fa1c)
PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/905 (draft); description not judged
open: C9 UNVERIFIED (pending checks of run 52552332951); do not take this pass as green CI

## The move (judged at 2b3a955)

- `git rev-parse HEAD`, `git ls-remote origin <branch>` and `gh pr view 905 --json headRefOid`: all 2b3a95599df65920208e40b701ab95db87ef8f44; `git status --porcelain`: empty.
- `git range-diff 515fa1c..ed5058e b5d1943..2b3a955`: one commit on each side; the only difference shown is context in `CHANGELOG.md` (the base's CR-732 and CR-744 lines).
- `git diff <base>..<head> -- . ':!CHANGELOG.md' ':!requirements/tiers/log.md' | git patch-id --stable`: 6d3df6884f8de699c0e956708c938a901edd2094 for both. The added and removed lines of those two files are the same (`diff` of the `+`/`-` lines: no difference).
- `git merge-base --is-ancestor 515fa1c b5d1943`: yes. The base adds 5 commits, 94 files. Shared with the CR: `CHANGELOG.md`, `requirements/tiers/log.md`, `SKILL.md`, `references/examples.md`. `git grep` for conflict markers on them: none. The base's hunks in `examples.md` and `SKILL.md` are about comments on diagrams, not charts. The base changes neither `vegaChart.ts` nor the chart visual scenarios; it does change `htmlExport.ts`, `renderPipeline.ts` and `resource-policy.ts`.
- Seen, not judged: on the forge the PR's base is the CR-747 branch (515fa1c), so `gh pr view 905` lists 6 commits, 5 of them the base's.

## Claims

The way out is used for the three targeted test files only, because the CR changes what they cover and the base edits the same skill files (`writingSkill.test.ts` limits the length of `SKILL.md`). Log: `work/verifier/head-2b3a955-unit.log` (first line the SHA): `npm run compile`, then `node scripts/node-test.mjs unit` on `vegaChart`, `chartCsp`, `writingSkill`: `tests 65, pass 65, fail 0, skipped 0`, `exit 0`.

C1: PASS at 2b3a955. Same run: "a full Vega text mark with no colour is drawn in the page foreground and font, in light and dark" passes. It failed on the base f2b88ee (`base-unit.log`).

C2: PASS at 2b3a955. Same run: "the fill of a full Vega text mark and the config.text.fill of the spec win over the foreground" passes, with the rest of the 65.

C3: PASS carried from a896079: the CR's patch is unchanged (patch-id above) and the base changes no chart source, scenario or chart example. Judged then by `head-capture.log` and `base-capture.log` (v27, v28). The visual jobs at 2b3a955 are pending.

C4: PASS carried from a896079: same reason. 5 links from node centre to node centre within 1 px at a896079; they miss on the base.

C5: PASS carried from a896079: same reason. No link crosses a label and the treemap labels are black.

C6: PASS carried from a896079: same reason; v29 (export, JavaScript off) and v30 (Restricted Mode). The base does change `htmlExport.ts`: I did not draw v29 again, and the pending visual jobs are what runs it at this head.

C7: PASS at 2b3a955. Same run: 65 of 65 over the three files. The CR's test diff is unchanged (patch-id above).

C8: PASS carried from a896079: the CR's patch is unchanged and no picture is new or changed, so none was opened again. The PR body's pictures were compared and looked at then.

C9: UNVERIFIED at 2b3a955. `gh pr checks 905` at 15:29:23Z: `visual-scope` pass; `static`, `static-unit`, `static-windows`, `static-windows-unit`, `visual` 1 to 4, `equality` 1 to 4, `security`, `embed`, `viewer-graph` pending; real VS Code jobs and release jobs skipped. `gh run view 52552332951`: `headSha` 2b3a955, `status` in_progress, created 15:27:00Z. Not waited for, as the brief asks. No `just check` at this head is recorded. The green CI at ed5058e and a896079 is for older commits.

## Refusal

A command of mine that wrote two scratch lists under `/tmp` was refused: "refused: a shell write to /tmp/cr749-own.txt is outside the folders this agent may write in (...)". Nothing was written; the comparison was run without files.

## Images

No new or changed image; none opened in this pass. The earlier look (no username, no home folder) stands.
