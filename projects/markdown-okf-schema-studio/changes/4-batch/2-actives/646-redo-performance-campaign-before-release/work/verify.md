# Verify CR-646 (pass 1)

Result: VERIFIED (pass 3: rebase onto bff19da, delta only; pass 2: the PR description re-checked as posted; pass 1 claims 1-6 carried)
Head: da431c1a2e8ace406ba8cfbb07741785e384df06
open: none

Pass 2 (PR 751 body, `gh pr view 751`, head still 382229a8): the local `just check` claim is now proven by the Driver's note in `chantier log CR-646` ("before first push at 382229a: just check: ... pass; unit step stopped ...") and work/check-steps.log (16 steps passed, unit not run); Review box backed by "r1 approved at 77a1f1ea, committed as 382229a8"; Verified box unchecked; CI box matches `gh pr checks 751`; Wording lines applied; renders; matches the diff. PASS.

## Claims (judged at 382229a8)

1. Diff adds only the report. `gh pr view 751 --json files` -> `["docs/performance/2026-12-19-performance-analysis.md"]`; `git diff --stat origin/<base>...HEAD` -> 1 file, 292 insertions. PASS.
2. Text equals the study report. `git show HEAD:docs/performance/2026-12-19-performance-analysis.md` vs `04-study-report.md`: `cmp` -> SAME. PASS.
3. One full SHA. `grep -o '[0-9a-f]{40}'` on the report -> only 77a1f1ea0d14bc0e7ecadc218ce6d40e2a46de63; it equals `origin/chantier/batch-15/cr-645-...` tip (`git rev-parse`), `git merge-base --is-ancestor` exit 0; `git log origin/main..77a1f1ea` lists only the two CR-645 commits, so main at 531ed6eb (with CR-642) is its ancestor. campaign-summary.md, kpi.md, profile-summary.md name the same commit. PASS.
4. Figures spot-check (report vs work/ files and the 2026-12-11 report), all match, "same/better/worse" words consistent with the 10 % rule:
   - 500 kB: first readable 802/1062 (campaign-summary l.182); compose 113/160 (l.186; old 106/141 in 12-11 l.91); Save 369/854 (l.187; old 1605/2175 l.92); toggle 91/111; block open 63/91 (old 230/244); source keystroke 90/107 (old 890/1044); commit 114/159 (old 867/997).
   - 2 MB: first readable 978/2008 (l.233; old 2003/2318); complete 8619/9664 (old 11122); compose 487/618 (old 420/453); Save 2950/3682 (old 5707/6886); toggle 345/548 (old 695/32247); block open 213/347 (old 1281/1770); commit 305/431 (old 5102/35493); keystroke 234/264 (old 2983/3827).
   - KPIs: kpi.md comment-selection 9.5/40, 42 samples; comment-create 108.4/1170, 27 samples; old 9.8 and 482 (12-11 l.59-60).
   - Memory: RSS 382.5 and 345.7 MB (summary l.214, 265), old 514 and 505; -26 % and -32 % check out. Comment full page assignments 3,2,3 = 8 (l.252). Profile 503.2 and 3006.8 ms, 2 assignments (profile-summary.md).
   - Failures: six thread failures (500k-1..3, 2m-1..3) timed out on the Resolve click, 331-336 retries. PASS (more than ten figures).
5. No home folder or account name. `grep -i "gaeta|users|home|C:\\|/c/"` on the report -> only "Windows 11 Home" (l.5); on the posted PR body -> nothing. PASS.
6. CI at the head. `gh pr checks 751`: static, static-windows, security, embed, viewer-graph, visual-scope, checks pass; heavy jobs skipping. The unit step is in `static`; it passed in CI, not locally. PASS. No long gate pass at the head (ship `off:` says so); no `handback ready` claimed here.
7. PR description (posted body, `gh pr view 751`): renders (headings, table, details fold; no images). Matches the diff (one file, no code). Figures match the report. Unverified gap and the failed thread journey are stated. Review/Verified/CI boxes unchecked, no approval claimed. No `issue:` line. FAIL on the local `just check` claim (see Failed).

Wording: Test plan: "- [ ] No behaviour change" -> "- [x] No behaviour change" (proof: claim 1, diff is one Markdown file)
Wording: Test plan: "- [ ] Local gates: `just check` ran at `77a1f1e` plus this file, every step passed except `unit`, not run (hangs locally; CI is the gate)" -> "- [ ] CI green at 382229a: static, static-windows, security, embed, viewer-graph, visual-scope"
Wording: Known gaps: "`just check` ran at this head except its `unit` step, which hangs locally on the host-web Chromium tests; CI runs it." -> "" (or: "`unit` does not finish locally (host-web Chromium tests); CI's `static` job runs it.")

## Pass 3 (delta, judged at da431c1a)

7. Rebase only. `git range-diff 77a1f1e..382229a bff19da..da431c1` -> `1: 382229a8 = 1: da431c1a` (identical patch). `git log bff19da..da431c1` -> one commit; `merge-base --is-ancestor bff19da da431c1` exit 0. `git diff bff19da da431c1 --stat` -> only docs/performance/2026-12-19-performance-analysis.md, 292 insertions, same as before (77a1f1e..382229a). `git diff 382229a da431c1` outside the report -> empty (the raw diff touches test/integration/realInput/codeRetarget.ts only because the base moved with CR-645). Report figures untouched. PASS.
Claims 1-6 carried from 382229a8: patch identical, report text unchanged.
