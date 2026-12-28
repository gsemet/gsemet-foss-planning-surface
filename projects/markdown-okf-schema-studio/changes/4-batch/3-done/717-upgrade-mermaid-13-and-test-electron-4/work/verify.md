# CR-717 verification, delta pass after the stack restack (PR 858)

Result: VERIFIED. No claim failed; C13 and part of C10 are UNVERIFIED.
Head: c49acdbecf3cb56ae1b023971c059d17c45522c8

- UNVERIFIED: C10 (the pictures of the visual scenarios are not on the PR; a set by diagram type is)
- UNVERIFIED: C13 (no heavy CI run at this head)

Still running when judged: CI `equality (3)` and `report` (run 52375080329).

## The restack (old 5265e89c on 7f437c17, new c49acdbe on 8a05cbc7)

- Worktree clean; `git rev-parse HEAD` = c49acdbe, equal to the PR head. `origin/main` (c055fb2f) and 8a05cbc7 are
  ancestors. `git log --merges origin/main..c49acdbe`: empty.
- `git range-diff 7f437c17..5265e89c 8a05cbc7..c49acdbe`: four commits match four. Commit 3 is identical; 1, 2
  and 4 differ only in context lines from the new base (`CHANGELOG.md`, `requirements/tiers/log.md`, one test).
- The CR touches the same 61 files before and after. Every file the base did not also change is identical at both
  heads. In the overlap, `package.json`, `requirements/tiers/log.md`, `test/embed/rendering.test.ts`,
  `test/visual/capture_final_checks.py` and `test/walks/diagrams.test.ts` carry the same added and removed lines.
  `CHANGELOG.md` keeps the CR's entry and the base's entries.
- Conflict marker search at c49acdbe: no match.
- Base delta: no change to the Mermaid modules, `diagramElements.ts` or `scripts/`.

## CI at this head (run 52375080329)

`gh pr checks 858`: pass for `static`, `static-unit`, `static-windows`, `static-windows-unit`, `security`,
`embed`, `viewer-graph`, `visual-scope`, `visual`, `visual-2`, `visual-3`, `visual-4`, `equality (1)`, `(2)` and
`(4)`. Pending: `equality (3)`, `report`. Skipped (not run on a pull request): `integration`, `acceptance`,
`perf`, `stress`. The merge CI tested (085fd013 + c49acdbe) has the same tree as c49acdbe.
No test or check was run here. No long gate exists in `chantier.yaml` (`chantier handoff CR-717`).

## Claims

C1 VERIFIED. SHA c49acdbe. CI `static`, `static-unit`, `static-windows`, `static-windows-unit` and `security` pass
(the steps of `just check`; the local command was not run). `git grep -nE 'mermaidAPI|themeCSS' c49acdbe -- src`:
no match. Lock file: `mermaid` 13.0.0, `@vscode/test-electron` 4.0.0, the three `@mermaid-js` plugins 13.0.0.

C2 VERIFIED. carried from 5265e89: the CR's source and tests for it are unchanged. CI `visual` (which runs
`test:breakout`) passes at c49acdbe.

C3 VERIFIED. carried from 5265e89: same reason, CI `visual` passes at c49acdbe. The old-names probe was not rerun.

C4 VERIFIED. carried from 5265e89: no file of the check changed; CI `static-unit` passes at c49acdbe.

C5 VERIFIED. carried from 5265e89: same reason.

C6 VERIFIED. carried from 5265e89: same reason. The embed package part, missing then, is now proven: job `embed`
passes at c49acdbe and `test/embed/rendering.test.ts` calls `assertDrawnByPlugins`.

C7 VERIFIED. carried from 5265e89: no file of the check changed.

C8 VERIFIED. carried from 5265e89: `scripts/` and the test are unchanged.

C9 VERIFIED. carried from 5265e89: no file of the check changed.

C10 UNVERIFIED (in part). SHA c49acdbe; pictures taken at 5265e89c.

- Proven: `gh pr view 858 --json body` links 24 before and after pictures at assets commit 95455a1; all 24 are in
  that commit. They cover sequence in four themes, flowchart in light, dark and cream, mindmap in light, dark and
  high contrast, and the other types in light and dark. The body lists what a reader can see change. The CR's
  drawing code is the same at both heads.
- Not proven: the claim names the visual scenarios. Their 19 pictures (`verifier/evidence/ci-*-head.png`) are not
  on the PR.
- Look: the 24 PR pictures were each opened (copies in `work/scratch/pr-images-95455a1/`; their bytes differ from
  the local `-final.png` files). No username, no home folder, no path. Labels say before ef8600c1 (12.4.1) and
  after 5265e89c (13.0.0). No new fault beyond the differences already listed; none fails a claim.

C11 VERIFIED. SHA c49acdbe. Job `security`: `security-scan: passed` (blocking findings 0, failures 0), stale
allowances 0 for detect-secrets and plugin-scanner. Sizes in the same log: VSIX 14.45 MB as `vsce` counts
(about 15.1 million bytes), embed package 10365.0 kB (about 10.6 million). The PR gives 14.6 to 15.1 MB and 10.1
to 10.6 MB; the "before" figures are carried from the earlier builds (`work/base-package*.log`).

C12 VERIFIED. SHA c49acdbe. `static-windows-unit` passes; unit step `just ci-static windows-unit` 384 s
(20:06:33 to 20:12:57 UTC), beside 274 s of run 52115401433. Whole job 7 min 52 s of the 15 min limit.

C13 UNVERIFIED. SHA c49acdbe. `gh run list --branch`: the only `workflow_dispatch` run is 52275189307 at c35968c
(STALE). Dispatch `gh workflow run ci.yml --ref <branch> -f heavy=true` before the merge.

C14 VERIFIED. SHA c49acdbe. `CHANGELOG.md` line 5, under `## Unreleased`, names Mermaid 13.

## Notes

- The PR description was not judged (the closing pass does it).
- One command of this pass was refused and not retried outside the allowed folders: "refused: a shell write to
  /tmp/old.txt is outside the folders this agent may write in (<home>/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-717;
  <home>/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/717-upgrade-mermaid-13-and-test-electron-4);
  the shell follows the same rule as Write and Edit". The comparison was then made in memory, writing no file.
- One background search of my own was stopped with `TaskStop` and reported ended. No probe app or server started.
