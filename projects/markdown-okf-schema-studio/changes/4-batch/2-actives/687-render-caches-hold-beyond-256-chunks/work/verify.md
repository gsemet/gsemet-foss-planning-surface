# CR-687 verification: NOT VERIFIED

Head: fe4af8758944bfc9d0478f52b18b4365515db9f8
Base: dd299b5424db5cdc8c97d2cf4f7f206252c91039. Delta pass after a restack (previous: VERIFIED at ae90f3a).
Failed: C11 (heading "Claims"): CI is not green at this head; job `visual` (and the `checks` summary) red.
The red test is very likely a flake (see "The red CI job"); one re-run of the failed job would tell.
open: C11

## The delta

- `git range-diff 5d285785..ae90f3a4 dd299b54..fe4af875`: one commit; only `CHANGELOG.md` and the two requirement files differ, by their context (the conflict in GFM-007).
- The CR's `src` and `test` patch is identical: `diff <(git diff 5d285785..ae90f3a4 -- src test | grep -v '^index\|^@@') <(git diff dd299b54..fe4af875 -- src test | ...)` gives `diff exit 0`.
- The new base changes `highlight.ts` (C# grammar, CR-684), a file the CR also changes, in other hunks: C3 was checked again with the built bundles.
- Merged GFM-007: CR-684's S13, its file entries and the removal of the C# known issue stay; the CR's three file entries and its cache note are there; every `implemented_in_files` path exists.
- `git diff --check dd299b54..HEAD`: exit 0; no conflict marker; `98d52a9f` (origin/main) is in the head; 0 merge commits; remote branch = head; PR 817 `headRefOid` = head, `MERGEABLE`, draft.

## Built bundles at fe4af87

`tsc -p .` and `node esbuild.mjs` (exit 0), then `node --require probe-hook.cjs probe.cjs . 300`, also with `PROBE_FOOTNOTE=1` and `cold`.
Chunks rendered / blocks highlighted / chunks sanitized, 300 sections, 600 code blocks:

| Step | Chunked | With a footnote (rendered whole) |
| --- | --- | --- |
| 1 cold open | 300 / 600 / 300 | 0 / 600 / 0 |
| 2 one-word edit | 1 / 0 / 1 | 0 / 0 / 0 |
| 3 edit undone | 0 / 0 / 0 | 0 / 0 / 0 |
| 4 second render | 0 / 0 / 0 | 0 / 0 / 0 |

Same counts as at ae90f3a (base 5d28578, step 4: 300 / 600 / 300). Warm page against cold page: `cmp exit 0`, 651531 characters.

## The red CI job

- `gh pr checks 817` at fe4af87: `static`, `static-unit`, `static-windows`, `static-windows-unit`, `security`, `embed`, `viewer-graph`, `equality (1..4)`, `visual-2..4`, `visual-scope` pass; `visual` fail, `checks` fail; real VS Code jobs skipped.
- `visual` (job 160522477389, run 51919209145): one failing test, `test/host-web/hostBridgeInChromium.test.ts` "an image whose first address fails loads with the second...", `frame.waitForFunction: Timeout 30000ms exceeded.` Log: `verifier/evidence/ci-visual-fe4af87.log`.
- The same test passed at ae90f3a with the identical CR patch (1.3 s, `ci-visual-ae90f3a.log`) and at the new base dd299b5 (1.1 s, `ci-visual-dd299b5.log`).
- The CR does not change the test or `src/host-web`; its document is two lines with no code, far under every cache bound, where the CR's eviction changes nothing (inference from the diff, not a run). No re-run was made and the test was not run here: both belong to the Driver and CI.

## Claims

C1: PASS, carried from ae90f3a: source and tests identical; `static-unit` passes at fe4af87. Then: head test passes (270 chunks), base `270 !== 0`; built bundle 0 of 300, rerun at fe4af87.

C2: PASS, carried from ae90f3a: same reason. Then: head passes, base `270 !== 0`; built host sanitizes 0 of 300, rerun at fe4af87.

C3: PASS at fe4af87 (judged again, `highlight.ts` moved under it): footnote document, second render 0 of 600 blocks; `static-unit` passes. The very large fence test, carried from ae90f3a: head `[1, 0]`, base `[1, 1]`.

C4: PASS, carried from ae90f3a: identical patch. Edit in first, middle, last of 270 chunks: 1 and 1 (base `270 !== 1`); built bundle 1 / 0 / 1 rerun at fe4af87.

C5: PASS, carried from ae90f3a: identical patch, `static-unit` passes. The eight `CR-687 C5` tests (257 / 8,000,000; 257 / 12,000,000; 401 / 4,000,000; a render with no entry evicts nothing).

C6: PASS, carried from ae90f3a: identical patch, `static-unit` passes. Four `CR-687 C6` tests (throw, fallback, overlap, whole render).

C7: PASS at fe4af87: `static-unit` and `equality (1..4)` pass; `git diff --stat dd299b54..HEAD` lists no existing equality test; warm page equals cold page (above).

C8: PASS, carried from ae90f3a: `contentCaches.test.ts` unchanged by the CR, `bundleSplit.test.ts` passes in `static-unit` at fe4af87.

C9: PASS, carried from ae90f3a: the figures measure render and sanitize steps the delta does not change (the new base touches only the C# grammar; the measured blocks are not C#). `coder/c9-measure.mjs` rerun then at both SHAs (`evidence/c9-before.txt`, `c9-after.txt`): 400 chunks, edit render / sanitize 1108 / 229 ms before, 29 / 16 ms after; 1,600 blocks 1600 runs before, 0 after; characters held identical to the body's table.

C10: not a claim of this specification: the campaign document went to another change.

C11: FAIL at fe4af87. The specification asks for `just check` passing on the rebased head and green CI at that head. CI: `visual` and `checks` red (above). `just check`: the last pass on record is at ae90f3a (`work/gates/check-ae90f3a.log`, first line that SHA); no note or log at fe4af87; its static, unit and security steps are covered by the green CI jobs. The rest holds: S19 still free and present, GFM-007 note rewritten, markers, `requirements/tiers/log.md` entry, one `perf:` line under `## Unreleased`, TRUST-022, `skills/`, `docs/cfm/` unchanged.

C12: PASS, carried from ae90f3a: the delta changes no sentence of Known gaps or Impacts. Read again in the body as posted on PR 817: the three out-of-scope points, the two-preview consequence with the HEAD side-by-side view, the campaign left out.

## Note for the closing

The PR description was not judged in this pass. Its test plan and review lines still cite ae90f3a.
