Head: cef236c70fe383f87b70a305d40f1c3a0953c59d

# CR-602 verification, round 4 (PR 695, draft, base main 36a98ab)

Previous judgment kept as `work/verify-0eba8a1.md` (NOT VERIFIED at 0eba8a1). Raw logs: `work/scratch/v4-*.log`. Evidence: `work/verifier/evidence/` (`before-after.md` = the base 36a98ab "before", unchanged; `perf-after-summary-cef236c-asshipped.md`, `perf-after-summary-cef236c-noconf.md`). All judged at cef236c70fe383f87b70a305d40f1c3a0953c59d unless a claim says otherwise.

## Claim 8 (a save no longer renders the document): holds where the page takes the update; not for a create under the repository's own `sphinx/conf.py`

Command, from the worktree root: `just perf-campaign --document 500k,2m,comments --journey comment --launches 3` (run folder `out/reports/perf-campaign/20261212-141722-cef236c7`; log `work/scratch/v4-perf-asshipped.log`; machine idle, load 2 to 13 % before each launch).

As shipped (the repo's `sphinx/conf.py`, MyST extensions on), `renders.after.patches - renders.before.patches` per launch, read from `launches/<doc>-<n>.json`:
- 500k-1, 500k-2, 500k-3: 5, 5, 5
- 2m-1, 2m-2, 2m-3: 5, 5, 5
- comments-1, comments-2, comments-3: 5, 5, 5
So each of the 45 saves (all creates) still renders and posts a content patch: the coder's report is confirmed. Reloads (full page assignments): 0 in all 9 launches.

With `sphinx/conf.py` hidden during the run (`mv sphinx/conf.py sphinx/conf.py.hidden-by-verifier`, the same command, then `mv` back; `git status --short` empty and `ls sphinx/conf.py` present afterwards; run folder `20261212-143347-cef236c7`; log `work/scratch/v4-perf-noconf.log`):
- 500k-1..3: patches 0, 0, 0; 2m-1..3: 0, 0, 0; comments-1..3: 0, 0, 0 (reloads 0 in all).

So the update path works for the campaign documents (included files, diagnostics) when the placement check can be trusted; the guard on `conf.py` extensions sends a create of this repository back to the render, as the PR now says.

Reply, resolve, reopen and delete: the campaign journey `comment` only creates comments (5 saves); there is no campaign journey for them, so no timing of them was measured by me. That they take the update path, even with the repository's `conf.py`, rests on tests I ran: `a reply to a thread renders nothing` and `a stage with included files takes the update` (session; 0 renders, 1 `previewThreadChange`), the web-host test `CR-602: a reply in read-write mode adds no render and no load`, and the Chromium equivalence tests for reply, resolve and the four delete shapes (claim 10). The `conf.py` guard is read in `src/session/features/threadChanges.ts:138` ("the pages a new thread's placement check rendered are those of a render without a `conf.py`'s ..."), and applies to creates only (the code line names the placement check; I did not run a reply with `conf.py` in a real window).

## Claim 9 (500 ms "Save to highlight" at 500 kB): NOT met as shipped; met at 500 kB only with `conf.py` hidden; the PR says so

Medians / p95 of 15 saves (3 launches), ms; before = base 36a98ab (`before-after.md`):

| document | before | after, as shipped | after, `conf.py` hidden |
|---|---|---|---|
| 500k mix (target 500) | 1579.6 / 2526.9 | 875.1 / 1467.2 | 427.8 / 934.8 |
| 2m mix | 5382.2 / 6324.3 | 4110.6 / 6979.8 | 1577.7 / 3446.4 |
| 2m comments variant | 3952.5 / 4340.7 | 2962.4 / 3751.5 | 1168.3 / 2021.4 |

The coder's figures (850.1 / 3678.2 / 2884.2 and 419.9 / 1520.1 / 1151.9) reproduce within run-to-run variance at 500 kB and for the comments variant (within 3 %), and at 2 MB hidden within 4 %; the 2 MB as-shipped median differs by 12 % (3678.2 vs 4110.6) and its p95 by 40 % (4972.8 vs 6979.8): that figure is noisy. The 500 ms target is not met as shipped (875.1 ms) nor at 2 MB in either mode; the PR's Known gaps says the same ("not met in this repository"). Honest and accepted.

## Claim 10 (tests for hidden panel, undo/redo, typed edit, included files, diagnostics)

- `npm run compile` then `node --import ./scripts/register-myst-patches.mjs --test out/test/core/comments/threadOnlyChange.test.js out/test/core/comments/threadCreateChange.test.js out/test/session/threadChangeSession.test.js out/test/core/protocol/hostToPage.test.js out/test/core/protocol/pageToHost.test.js out/test/page/pageMessages.test.js` -> `tests 270, pass 270, fail 0` (`v4-tests-1.log`).
- Same runner on `out/test/page/threadChangeInChromium.test.js threadCreateInChromium.test.js commentRestyle.test.js out/test/host-web/webStudio.test.js` -> `tests 54, pass 54, fail 0, skipped 0` (`v4-tests-2.log`).
- Present and passing in `test/session/threadChangeSession.test.ts`: `a stage with included files takes the update, and so does one whose diagnostics stay where they are` (0 renders, 1 change, the dependencies unchanged, 2 diagnostics kept), `a hidden panel renders the current text`, `an undo and a redo of a comment action render: no comment action claims them` (2 renders, 1 change), `two previews of the document are both updated, and a typed edit afterwards renders`, `a page that took content patches and reported the stage ready takes the update; one still patching renders`, `a diagnostic stays where it is when it names no line or a line above the first changed one`.
- Equality with a render for included files, in Chromium: `a thread change of a document with included files gives the page a full load gives` and `a new thread of a document with included files gives the page a full load gives` pass (`v4-tests-2.log`; the documents include a file twice, with a list, table, tab-set, task item and code fence).
- "Fail or do not exist on the previous code": the included-files and diagnostics-above-the-change cases fail on 0eba8a1 by construction: `git show cef236c7 -- src/session/features/threadChanges.ts` replaces `stage.dependencies.length === 0 && stage.diagnostics.length === 0` by `diagnosticsStay(stage, claim)` (I read the diff; I did not run the new tests on 0eba8a1). The hidden panel, undo and redo tests assert behaviour kept from the base (the render), so they pass there too; they are guards of the fallback, not of new behaviour.
- A diagnostic on or below the first changed line still renders (PR Known gaps names it); I ran the `diagnostics stay` unit case only, not a Chromium case for a diagnostic equal to a render's lines.

## Claim 3 (the posted description against the head)

- Renders: sections, mermaid sequence diagram, bullets read as markdown. No image. No `**UNVERIFIED:**` left, no `STALE`.
- Diff agrees: classifier, session `threadChanges.ts`, page `threadChange.ts`, create files, protocol, requirements, CHANGELOG all in `git diff --stat origin/main...HEAD` (53 files).
- CHANGELOG: line under `## Unreleased` with `PR #695` and figures (before 1579.6 / 5382.2; after 419.9 / 1520.1; with `conf.py` 850.1 / 3678.2). The figures are the coder's run, within the variance above; mine are in the table of claim 9.
- Review box: `Review: inspector approved round 4, committed as cef236c` agrees with the Driver's notes (`r4 approved at 0eba8a1, committed as cef236c7`).
- CI box: `gh pr checks 695` at cef236c: checks, embed, report, security, static, static-windows, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope `pass`; acceptance, gallery, integration, pages, perf, release, release-check, stress, tag-release, toc-loop `skipping` (pull request path).
- Local gates box: the Driver's note is `before first push at 0eba8a1: just check: pass`; no note at cef236c. The coder's `work/scratch/check-r4.log` (`check: passed`, 207.2 s) ran on the uncommitted round 4 tree, and CI `static` passes at the head. Not a fault of the code; see Wording.
- Fact without proof: "1.6 s on a 500 kB document and 5.7 s on a 2 MB one" (Summary): my before medians are 1579.6 ms and 5382.2 ms (p95 6324.3); 5.7 s is not in my evidence. See Wording.
- Fact not proved: the Summary says "on a document with included files or without them" for any comment action; the create case with this repository's `conf.py` is named right after. Accurate enough.

## Claim 4 (requirements, CI list)

- `just requirements-lint` at the head -> exit 0; last line `use case diagrams: 100 StRS checked, all parse (Mermaid 12.4.1)` (`v4-req-lint.log`).
- CI list: see claim 3. Gates: no long gate pass at cef236c is recorded (`ship ... off=['no long gate passed at cef236c (chantier gate)']`; the handoff box `[ ] long gate passed` shows none configured in chantier.yaml, to ask the steering session). Not run by me; it is the Driver's to settle at handback.

## Wording

Wording: Summary: "1.6 s on a 500 kB document and 5.7 s on a 2 MB one before the highlight showed" -> "1.6 s on a 500 kB document and 5.4 s on a 2 MB one before the highlight showed"
Wording: Summary: "on a document with included files or without them, now tells" -> "now tells"
Wording: Impacts: "500 kB mix 1579.6 ms before, 850.1 ms after; 2 MB mix 5382.2 ms before, 3678.2 ms after; 2 MB comments variant 3952.5 ms before, 2884.2 ms after." -> "500 kB mix 1579.6 ms before, 875.1 ms after; 2 MB mix 5382.2 ms before, 4110.6 ms after (it varies by about 10 % between runs); 2 MB comments variant 3952.5 ms before, 2962.4 ms after." (optional: the coder's figures reproduce within noise except this 2 MB one)
Wording: Impacts: "the medians are 419.9 ms, 1520.1 ms and 1151.9 ms." -> "the medians are 427.8 ms, 1577.7 ms and 1168.3 ms." (optional, same reason)
Wording: Known gaps: "850.1 ms median at 500 kB, 3678.2 ms at 2 MB" -> "875.1 ms median at 500 kB, 4110.6 ms at 2 MB" (if Impacts is changed)
Wording: Known gaps: "with it hidden, 500 kB reaches 419.9 ms and 2 MB stays at 1520.1 ms" -> "with it hidden, 500 kB reaches 427.8 ms and 2 MB stays at 1577.7 ms" (if Impacts is changed)
Wording: Known gaps: "" -> "- Reply, resolve, reopen and delete are not timed by the campaign (its comment journey creates comments); their update path is shown by tests, not by a measure."
Wording: Test plan: "- [x] Local gates: `just check` passed on the round 4 tree (cef236c)." -> "- [x] Local gates: `just check` passed on the round 4 tree before its commit; CI `static` passes at cef236c."

## Background tasks

Both campaigns ran as host background tasks and ended (exit 0, tasks reported completed); one polling shell I started was stopped with TaskStop. No probe app, server or port left. `sphinx/conf.py` restored, `git status --short` empty at the head.

## Verdict

The CR meets its specification: a comment action of a document with included files or diagnostics above the change takes the update path (0 patches in 9 launches with `conf.py` hidden; tests and Chromium equivalence pass), the fallbacks are tested, requirements lint and CI pass, and the description states the gaps (500 ms not met, create under `conf.py` still renders) that my measures confirm (5 patches per 5 saves as shipped). Remaining differences are the description's figures (run variance) and the 5.7 s, given as Wording.

VERIFIED

## Description pass at cef236c70fe383f87b70a305d40f1c3a0953c59d (posted body of PR 695, `gh pr view 695`, headRefOid cef236c7)

Judged at cef236c70fe383f87b70a305d40f1c3a0953c59d. The body applies the earlier Wording lines (5.4 s, 875.1/4110.6/2962.4, 427.8/1577.7/1168.3, the reply/resolve/delete gap, the Local gates line). Figures match claims 8 and 9; no UNVERIFIED, no STALE, no image; Review box agrees with `r4 approved at 0eba8a1, committed as cef236c7`; CI box agrees with the forge list in claim 3. Remaining differences:

Wording: CHANGELOG line: "500 kB 1579.6 ms before, 419.9 ms after; 2 MB 5382.2 ms before, 1520.1 ms after; with such a `conf.py`, 500 kB 1579.6 ms before, 850.1 ms after; 2 MB 5382.2 ms before, 3678.2 ms after" -> "500 kB 1579.6 ms before, 427.8 ms after; 2 MB 5382.2 ms before, 1577.7 ms after; with such a `conf.py`, 500 kB 1579.6 ms before, 875.1 ms after; 2 MB 5382.2 ms before, 4110.6 ms after" (the line of the diff carries the coder's figures, the description mine)
Wording: Test plan: "- [x] Review: inspector approved round 4, committed as cef236c" -> "- [x] Review: approved, committed as cef236c" (a role and a round outside Internal references)
Wording: Test plan: "`just check` passed on the round 4 tree before its commit" -> "`just check` passed on the tree before its commit" (a round outside Internal references)
