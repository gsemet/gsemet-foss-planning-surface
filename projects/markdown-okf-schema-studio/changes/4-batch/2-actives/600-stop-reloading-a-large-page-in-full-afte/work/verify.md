# CR-600 verify

Head: e31303af7722a79030453bc97ad10236a72d07ac

All claims judged at e31303af (worktree HEAD = PR head), unless said.

## Claims

1. Tests (E1, E2, E3, E4) pass at e31303af.
   Command: `npx tsc -p .` (exit 0), then `node scripts/node-test.mjs unit out/test/host/previewTiming.test.js out/test/page/runtimeContentPatch.test.js out/test/core/protocol/pageToHost.test.js out/test/host-web/webStudio.test.js out/test/build/perfCampaign.test.js out/test/session/previewManager.test.js out/test/page/runtimeBundle.test.js`
   Output: `tests 152, pass 152, fail 0`. The E1 cases of the spec are all present in previewTiming (1999/10000 ms keep, never-acked 2000, R+30000 and R+29999, chain 10000 then T+2000, chain 1999 + 10000, later receipt restarts guard, failure for newest and earlier, foreign stage, editor opened after a late ready); E2 (3 tests, LIFE-069#S5), E3 (receipt and failure validators), E4 (webStudio.test.ts) present.
   Not run by me: that the new E1 test fails on the pre-change code (judged by reading only: old code reloads at 2000 ms).
2. Code matches section 1 to 3 (read of the diff vs base): two page-state messages, gate "page-state", mode class "read"; page posts receipt first, posts failed then rethrows; refused patch / no container posts neither; host handlers in pageMessages route receipt/failed/ready.
3. Requirements and docs: `just requirements-update` -> "0 indexes updated, 0 requirement OKF projections updated", `git status --short` empty; `just requirements-lint` (okfreq validate with links) only W2 warnings on PALETTE-264 and REVIEW-226 (files this CR does not touch); `just requirements-ids-check chantier/batch-14/cr-597-embeddable-studio-4-4-package-and-sample` -> "check-requirement-ids: passed (0 ids added, 49 refs compared)". LIFE-069, LIFE-071, log.md, glossary, CONTRIBUTING, CHANGELOG changed as section 6 asks.
4. E0 + E5 "after", real window, at e31303af: `just perf-campaign --document 2m --journey type,live --launches 3 --no-quiet-wait` (exit 0, reports `out/reports/perf-campaign/20261212-034448-e31303af`, copy: verifier/evidence/after-e31303af-summary.md). Commit line names e31303af with no "uncommitted changes". Loads 2 to 3 % (launch lines). Reload counts: type 0,0,0; live 0,0,0; all three launches exit 0, both journeys completed. Patches: type 9 and live 24, receipt before ready 33 of 33, ready over 2 s without an earlier receipt 0, delivery over 2000 ms 0, no receipt 0, no ready 0; post to receipt max 84.3 ms (type), 87 ms (live); receipt to ready max 4789.4 ms (type) so the 30 s guard never fired. Block commit median 5182.5 / p95 6718.4 ms, live keystroke 2836.4 / 3024.2 ms (reported, not required). E0 holds, E5 "after" requirement met. No username or home path in the summary (grep gaeta: 0).
5. E5 "before": NOT reproduced by me. Evidence in the CR folder (evidence/E5-before-summary.md, produced by the coder at 2e9abc3 + measuring part): type journey failed in 3 of 3 ("probe: condition not met"), live reload 0,0,0. The "1 reload in each launch" figure rests on launch logs the coder deleted: no proof file.
6. CI: `gh pr checks 691` at e31303af: static, static-windows, security, visual 1-4, embed, viewer-graph, report, checks pass; integration, acceptance, perf, stress skipping (heavy jobs, not run on a PR). No long gate configured for this project (handoff shows none required).
7. PR description re-read from the forge at e31303af (gh pr view 691, headRefOid e31303af): title unchanged; no UNVERIFIED mark, no STALE mark; no 11-24 % load and no per-launch reload claim. Table figures against proof: after 5183/6718 and 2836/3024 ms, reloads 0,0,0 and 0,0,0, 33 of 33 receipts before ready, largest post to receipt 87 ms, no delivery over 2000 ms: all match claim 4 (verifier/evidence/after-e31303af-summary.md). Before column (failed in 3 of 3 with "probe: condition not met"; keystroke 3876/4140, reloads 0,0,0) matches evidence/E5-before-summary.md. Gates line (requirements-update, ids-check, 152 of 152) matches claims 1 and 3. Review box matches the record (r3 approved at 2e9abc3; r4 inspector approved at c966742a with the uncommitted log.md blank line, committed as e31303af). CI box matches claim 6. Sections render. Verified box unchecked, correct.
Wording: Test plan: "- [ ] Verified at `<sha7>`" -> "- [ ] Verified at `e31303a`"

Background tasks: the perf-campaign run was a host background task (id b67ggsdn3), finished (exit 0), VS Code windows closed by the campaign.

## Verdict

Code, tests, requirements, real-window E0/E5-after proven at e31303af; the re-posted description checks against the proof (claim 7). Claim 5 (before run) is covered by the recorded evidence file and the description now claims only what it shows.

VERIFIED
