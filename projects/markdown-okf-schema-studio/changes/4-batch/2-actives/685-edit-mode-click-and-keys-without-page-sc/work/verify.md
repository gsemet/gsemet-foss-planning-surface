# CR-685 page-scans: verification (delta after restack)

Result: VERIFIED (C1 to C12)
Head: 83f57f8fe298db765050e7d49d326e81dbb22570
Base: e8a3a292c79f6ff258d22358a41053b4f5a2e8a8
Previous: f6405220325c1e2e89a7bc7972507c7194d55352 on 0a076aa77e3a522374d22c4dfd48b3b1a6be79e0
Note (no verdict change): no local `just check` at 83f57f8 (restack); the proof there is the CI, all run jobs green.
Note (no verdict change): C8 figures come from a loaded machine, not an idle one; the PR says so.
open: none

## Delta

- `git range-diff 0a076aa7..f6405220 e8a3a292..83f57f8`: commit 2 identical (`=`). Commit 1 differs in the context lines of `CHANGELOG.md` and `requirements/tiers/log.md` only.
- `git diff --stat f6405220 83f57f8` is the same 6 files as `git diff --stat 0a076aa7 e8a3a292` (base only: CR-684 highlighting, its tests and requirement, CHANGELOG, log). No file of `src/page`, `test/page` or the campaign.
- `git diff e8a3a292..83f57f8 -- CHANGELOG.md requirements/tiers/log.md`: additions only, the CR-685 changelog line (above CR-684, CR-677 line still there) and its whole log entry under `## 2026-12-26`, above the unchanged base entries. No conflict marker seen.
- Forge: PR 813 head 83f57f8, base e8a3a292. `gh api .../compare/main...83f57f8`: ahead 3, behind 0, each commit one parent. Worktree clean.

## Claims

C1 PASS (f640522): carried from f640522: the CR's code and test are unchanged, and the base touches no page file. Red on the base and green at the head there: late top-level block 14/44 then 6/6, inside a container 20/80 then 6/6, tag changed 30/120 then 6/6, block gone 33/153 then 4/4 (3 / 18 groups). The CI unit report of 83f57f8 (`scratch/ci-static-unit-83f57f8/unit/tests-unit.xml`) gives the same head counts: 6/6, 6/6, 6/6, 4/4.

C2 PASS (f640522): carried from f640522: same reason. Base 16/46 or 13/43, head 2/2 (Enter 3/3) for the seven keys. The CI report of 83f57f8 gives 2/2 for six keys and 3/3 for Enter.

C3 PASS (f640522): carried from f640522: same reason. Base 16/46, head 6/6; the CI report of 83f57f8 gives 6/6.

C4 PASS (f640522): carried from f640522: the new tests are unchanged; they read no clock and set no time limit.

C5 PASS (f640522): carried from f640522: `readBlockTree` and its comparison test are unchanged; the test is in the CI unit report of 83f57f8.

C6 PASS (f640522): carried from f640522: `src/page` diff unchanged (`git diff e8a3a292..83f57f8 -- src | git patch-id --stable` = 82133a01f57eb42b431cd69bc26fb238bfaf914e, as before).

C7 PASS (f640522): carried from f640522: the CR changes no existing assertion, and its patch is the same. CI `static-unit` at 83f57f8, run 51918305764, `check/unit.log`: `tests 8321, pass 7877, fail 0, cancelled 0, skipped 443, todo 1`.

C8 PASS (f640522): carried from f640522: the figures and the measured commits (`0a076aa7`, `f640522`) are facts about the runs, and the source patch id is still 82133a01. The posted body still gives both times, document, commits, machine, medians and samples. The two SHAs are no longer in the branch's history, and the head's base now also holds CR-684 (C# highlighting), which the measured builds did not.

C9 PASS (f640522): carried from f640522: campaign code unchanged (commit 2 identical); the posted body still gives 33 min 25 s, every launch finished, every KPI with a sample.

C10 PASS (f640522): carried from f640522: the posted body's "Known gaps" still says the link with the 2026-12-11 freezes is not confirmed and `blankRunHosts.ts` is not changed.

C11 PASS (83f57f8): judged again because the union merge moved the log entry.
- CI `static` job 160519312333 at 83f57f8 (`verifier/ci-static-83f57f8.log`): `check: requirements-lint passed (149.8 s)`, `check-requirement-ids: passed (0 ids added, 16 refs compared)`, `ci-static: passed`.
- The three scenarios and their test links are unchanged (range-diff). The dated entry is whole in `requirements/tiers/log.md` (lines 3 to 10).

C12 PASS (83f57f8):
- Before the first push, on the head then: `before first push at f640522: just check: pass` (`work/gates/check-f6405220.log`).
- Restacked head: no local `just check` (`work/conflict-resolver/conflicts.md` says the prompt excluded it). CI covers it at the same commit, the project's completion gate.
- `gh pr checks 813` at 83f57f8, after waiting for the end: checks, embed, equality 1 to 4, report, security, static, static-unit, static-windows, static-windows-unit, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope all `pass`. integration, acceptance, perf, stress, toc-loop, gallery, pages and the release jobs are `skipping`.

Project long gate: none in `chantier.yaml` or the project's rules.

No image to look at. The PR description was not judged in this pass. Its Test plan still names `f640522` for local gates, review, verification and CI: to update before a description pass.
