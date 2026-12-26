# CR-687 verification: VERIFIED

Head: fe4af8758944bfc9d0478f52b18b4365515db9f8
Base: dd299b5424db5cdc8c97d2cf4f7f206252c91039. Short second pass at the same head: C11 judged again, the rest carried.
Failed or UNVERIFIED: none. `just check` itself was not run at this head: C11 rests on CI running each of its steps on the same tree.
open: none

## Claims

C1: PASS, carried from ae90f3a: source and tests identical; `static-unit` passes at fe4af87. Then: head test passes (270 chunks), base `270 !== 0`; built bundle 0 of 300, rerun at fe4af87.

C2: PASS, carried from ae90f3a: same reason. Then: head passes, base `270 !== 0`; built host sanitizes 0 of 300, rerun at fe4af87.

C3: PASS, carried from fe4af87: same head and base. Footnote document, second render 0 of 600 blocks (built bundles); `static-unit` passes. The very large fence test, carried from ae90f3a: head `[1, 0]`, base `[1, 1]`.

C4: PASS, carried from ae90f3a: identical patch. Edit in first, middle, last of 270 chunks: 1 and 1 (base `270 !== 1`); built bundle 1 / 0 / 1 rerun at fe4af87.

C5: PASS, carried from ae90f3a: identical patch, `static-unit` passes. The eight `CR-687 C5` tests (257 / 8,000,000; 257 / 12,000,000; 401 / 4,000,000; a render with no entry evicts nothing).

C6: PASS, carried from ae90f3a: identical patch, `static-unit` passes. Four `CR-687 C6` tests (throw, fallback, overlap, whole render).

C7: PASS, carried from fe4af87: same head and base. `static-unit` and `equality (1..4)` pass; `git diff --stat dd299b54..HEAD` lists no existing equality test; warm page equals cold page.

C8: PASS, carried from ae90f3a: `contentCaches.test.ts` unchanged by the CR, `bundleSplit.test.ts` passes in `static-unit` at fe4af87.

C9: PASS, carried from ae90f3a: the delta does not change what the figures measure. `coder/c9-measure.mjs` at both SHAs (`verifier/evidence/c9-before.txt`, `c9-after.txt`): 400 chunks, edit render / sanitize 1108 / 229 ms before, 29 / 16 ms after; 1,600 blocks 1600 runs before, 0 after; characters held identical to the body's table.

C10: not a claim of this specification: the campaign document went to another change.

C11: PASS at fe4af87 (judged again).
- CI: `gh pr checks 817`: 18 pass (`checks` included), none fail or pending; real VS Code jobs and release jobs skipped. Run 51919209145: `head_sha` = head, `run_attempt` 2, `conclusion` success.
- `visual` re-run (job 160531618822): "an image whose first address fails loads with the second" passes (1.2 s); pass 131, fail 0, skipped 0; `ci-visual: passed`. The first attempt's timeout (`verifier/evidence/ci-visual-fe4af87.log`) did not recur at the same head.
- CI tree: the jobs check out merge d6d9ee3f of the head; its tree 046753c4 = `git rev-parse HEAD^{tree}`.
- `just check`: its 18 steps against CI at this head. `static` (`STUDIO_STEPS_SKIP` of `unit`, `check-secrets`) passes 16, `check: passed`; `static-unit` passes `unit` (358 s), `check: passed`; `check-secrets` is covered by `security`'s detect-secrets on the committed files (7 high, new 0; `security-scan: passed`). The worktree is clean.
- Proof lines: `verifier/evidence/ci-fe4af87-rerun-excerpt.log` (full logs in `scratch/ci-fe4af87/`).
- Not run: the local `just check` command at fe4af87 (`conflict-resolver/conflicts.md`; last local pass at ae90f3a, `gates/check-ae90f3a.log`). The constitution (section 4) also asks one run before the push: that was not done for the restack push.
- Carried from fe4af87 (same head): S19 free and present, GFM-007 note rewritten, markers, `requirements/tiers/log.md` entry, one `perf:` line under `## Unreleased`, TRUST-022, `skills/`, `docs/cfm/` unchanged.

C12: PASS, carried from ae90f3a: the delta changes no sentence of Known gaps or Impacts. Read in the body as posted on PR 817: the three out-of-scope points, the two-preview consequence with the HEAD side-by-side view, the campaign left out.

## The delta of the restack (first pass at fe4af87, carried)

- `git range-diff 5d285785..ae90f3a4 dd299b54..fe4af875`: one commit; only `CHANGELOG.md` and the two requirement files differ, by their context (the conflict in GFM-007).
- The CR's `src` and `test` patch is identical (diff of the two patches without index and hunk lines: exit 0).
- The new base changes `highlight.ts` (C# grammar) in other hunks than the CR's: C3 was checked again with the built bundles.
- Merged GFM-007 keeps the base's S13, file entries and known-issue removal, and the CR's three file entries and cache note; every `implemented_in_files` path exists.
- `git diff --check dd299b54..HEAD`: exit 0; no conflict marker; origin/main (`98d52a9f`) in the head; 0 merge commits.
- At this pass: remote branch = head = PR `headRefOid`; base `dd299b54`; `mergeStateStatus` CLEAN; draft.

## Built bundles at fe4af87 (carried)

`tsc -p .`, `node esbuild.mjs` (exit 0), then `node --require probe-hook.cjs probe.cjs . 300`, also with `PROBE_FOOTNOTE=1` and `cold`.
Chunks rendered / blocks highlighted / chunks sanitized, 300 sections, 600 code blocks:

| Step | Chunked | With a footnote (rendered whole) |
| --- | --- | --- |
| 1 cold open | 300 / 600 / 300 | 0 / 600 / 0 |
| 2 one-word edit | 1 / 0 / 1 | 0 / 0 / 0 |
| 3 edit undone | 0 / 0 / 0 | 0 / 0 / 0 |
| 4 second render | 0 / 0 / 0 | 0 / 0 / 0 |

Warm page against cold page: `cmp exit 0`, 651531 characters.

## Note for the closing

The PR description was not judged in this pass. Its test plan and review lines still cite ae90f3a, including "`just check` passed at `ae90f3a`": at fe4af87 the recorded proof is CI, not a local `just check`.
