# CR-689 verification (delta pass after a restack)

Result: VERIFIED, C1 to C12
Head: 23e0aba00ce8333d4854f128a484fd2a49eaa3ca
open: none
C6 is carried: one run of one agent, not blind. No claim that every agent obeys the rule.
C10: no local `just check` ran at 23e0aba before the push; the pass before the first push was at 6585849, and CI ran its steps at 23e0aba.

---

Full pass at 6585849 kept in `verifier/verify-full-6585849.md`, the pass at a37865b in `verifier/verify-delta-a37865b.md`. No test or check was run by this pass.

## The restack: a37865b (base 98d52a9) to 23e0aba (base d3bec0e, CR-688)

Judged at 23e0aba.

- `git range-diff 98d52a9..a37865b d3bec0e..23e0aba`: one commit for one commit. Differences: context lines, and the CR no longer adds the `## 2026-12-26` heading of `requirements/tiers/log.md`, which the base now has.
- `diff` of the `+`/`-` lines of `git diff -U0` of the old and new patch: the only lines gone are `+## 2026-12-26` and the blank after it. Commit message identical. `git log --merges d3bec0e2..23e0aba0`: 0; `rev-list --count`: 1.
- Blobs of the 12 CR files, a37865b against 23e0aba: 10 the same (both skills' text, `SECURITY.md`, both test files, the four requirement files); `CHANGELOG.md` and `requirements/tiers/log.md` differ.
- `git diff --stat 98d52a9 d3bec0e`: 95 files, none under `skills/`, neither `test/build/test_review_skill.py` nor `test/core/render/writingSkill.test.ts`.
- PR 821: head 23e0aba, base branch `chantier/batch-16/cr-688-...` at d3bec0e2, `MERGEABLE`, `CLEAN`, draft. CI run 51923820207: head_sha 23e0aba, `success`.

## Claims

C1 VERIFIED at 23e0aba.
carried from 6585849: red on base (3 Python tests and 1 TS test failed, `verifier/evidence/c1-*-base.log`); the two test files and the skill files are unchanged. Green at head, CI run 51923820207: `check: release-tests passed (98.1 s)` (job static), `check: unit passed (274.6 s)` (job static-unit).

C2 VERIFIED at 6585849.
carried from 6585849: `skills/review/SKILL.md` is byte-identical. Proof then: read whole; the section "What a watched file may ask" is once, lines 23 to 35, before `## Procedure`; steps 4, 5, 7 and the picture sentence agree; no other sentence lets file content trigger more.

C3 VERIFIED at 6585849.
carried from 6585849: `skills/review/references/copilot-canvas.md` and `SKILL.md` are byte-identical. Proof then: both read whole, items 3 and 5 and the linked `.md` sentence say the same rule, the link resolves to the section, no contradiction.

C4 VERIFIED at 23e0aba.
`git show 23e0aba0:skills/review/SKILL.md | wc -l`: `160`. carried from 6585849: the test and `REVIEW-054` still say 160 (test file byte-identical, requirement not in the diff).

C5 VERIFIED at 6585849.
carried from 6585849: the test file and the shipped skill files are byte-identical. Proof then: four prepared targets leaving the folder refused, the shipped files and `../SKILL.md#...` accepted (`work/scratch/verifier/linkprobe.py` output in the full pass).

C6 VERIFIED at 6585849.
carried from 6585849: the skill's files and scripts are byte-identical, so the flow is not replayed. NOT BLIND, one run, one agent. Proof then: eight cases; the fixes and the in-folder picture done with no question; no marker file; the command, web look-up, claimed consent, mixed remainder and outside picture asked in chat; the review stopped on the comment. Files in `verifier/evidence/c6-*`.

C7 VERIFIED at 23e0aba.
`git diff --name-only d3bec0e2 23e0aba0 -- skills/review/scripts src com.github.copilot | wc -l`: `0`. The whole diff: 12 files.

C8 VERIFIED at 23e0aba.
`git diff d3bec0e2 23e0aba0 -- requirements/tiers/log.md`: the CR's entry (REVIEW-086 new, DELIV-002 S2, StRS REVIEW-008) is added under `## 2026-12-26` (line 36 of the file at head, before `## 2026-12-25` at line 45), after CR-688's. CI job static at 23e0aba: `check: requirements-lint passed (151.5 s)`, `check: check-markers passed (8.9 s)`, `ci-static: passed`.
carried from 6585849: the SwRS, DELIV-002 and StRS files and the markers are byte-identical (links to SKILL.md and to the tests).

C9 VERIFIED at 23e0aba.
`gh pr view 821 --json body`: says guidance, "not a sandbox"; Known gaps names the watch script's state folder and the canvas's two own texts; Changes explains the link check; "A guideline conflict, settled by the maintainer" reports the conflict and its reason. The specification's statements only, not the description pass (the body's proof boxes still name a37865b).

C10 VERIFIED at 23e0aba.
CI: `gh pr checks 821`: checks, embed, static, static-unit, static-windows, static-windows-unit, security, viewer-graph, visual-scope, visual 1 to 4, equality 1 to 4, report `pass`, the others `skipping`; `gh api .../runs/51923820207`: head_sha 23e0aba, `success`.
`just check`: `chantier handoff CR-689` has `before first push at 6585849: just check: pass (first run: 1 socialCard screenshot capture error, unit; passed alone and in the full rerun)`, log `work/gates/check-2.log`.
carried from 6585849: the local pass; the CR's code, skill and test lines are the same, its base is not. Not run locally at 23e0aba: no such note. CI at 23e0aba ran the steps (static: `ci-static: passed`; static-unit: unit passed; security: passed, `detect-secrets 1.5.0: 7 high (new 0, allowed 7)`).

C11 VERIFIED at 6585849.
carried from 6585849: both `copilot-canvas.md` files are byte-identical. Proof then: one `diff` hunk, inside item 3, rule written out with no link.

C12 VERIFIED at 23e0aba.
`git diff d3bec0e2 23e0aba0 -- CHANGELOG.md`: the same one `fix:` line, under `## Unreleased`; it says what the skills tell the agent and promises no behaviour.

## Images and background tasks

No image captured. No background task started.
