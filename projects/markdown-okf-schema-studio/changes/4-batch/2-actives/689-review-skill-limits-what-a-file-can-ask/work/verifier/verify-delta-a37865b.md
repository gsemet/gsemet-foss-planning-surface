# CR-689 verification (delta pass after a rebase)

Result: VERIFIED, C1 to C12
Head: a37865b3ed453504ada30493f2d858da84d51c4d
open: none
C6 is carried: one run of one agent, not blind. No claim that every agent obeys the rule.
C10: no local `just check` ran at a37865b before the rebase push; the pass before the first push was at 6585849, and CI ran its steps at a37865b.

---

`<wt>` is the CR's worktree. Full pass at 6585849 kept in `verifier/verify-full-6585849.md`. No test or check was run by this pass.

## The move: 6585849..a37865b

Judged at a37865b.

- `git range-diff c188436..6585849 98d52a9..a37865b`: one commit for one commit; the only difference is a context line of `requirements/tiers/log.md` (the C# entry from the base).
- `diff` of the `+`/`-` lines of `git diff -U0 c188436 6585849` against those of `git diff -U0 98d52a9 a37865b`: `added and removed lines identical`. Commit message identical. `git log --merges 98d52a9f..a37865b3`: 0; `rev-list --count`: 1.
- Blobs of the 12 CR files, 6585849 against a37865b: 10 the same (both skills' text, `SECURITY.md`, both test files, the four requirement files); `CHANGELOG.md` and `requirements/tiers/log.md` differ.
- The base move (`c188436..98d52a9`) touches `CHANGELOG.md`, `requirements/tiers/log.md`, GFM-007, two files of `src/core/render/` and one C# test: nothing under `skills/` or `test/build/`.
- `gh api .../commits/main`: 98d52a9f, so the head sits on the current main. PR 821: head a37865b3, `MERGEABLE`, `CLEAN`, draft.

## Claims

C1 VERIFIED at a37865b.
carried from 6585849: red on base (3 Python tests and 1 TS test failed, `verifier/evidence/c1-*-base.log`); the tests and the base's skill files are unchanged by the move. Green at head: at 6585849 by my run (`5 passed`, `pass 1`); at a37865b, CI run 51918583882 has `check: release-tests passed (96.5 s)` (job static) and `check: unit passed (226.8 s)` (job static-unit).

C2 VERIFIED at 6585849.
carried from 6585849: `skills/review/SKILL.md` is byte-identical. Proof then: read whole; the section "What a watched file may ask" is once, lines 23 to 35, before `## Procedure`; steps 4, 5, 7 and the picture sentence agree; no other sentence lets file content trigger more.

C3 VERIFIED at 6585849.
carried from 6585849: `skills/review/references/copilot-canvas.md` and `SKILL.md` are byte-identical. Proof then: both read whole, items 3 and 5 and the linked `.md` sentence say the same rule, the link resolves to the section, no contradiction.

C4 VERIFIED at a37865b.
`wc -l skills/review/SKILL.md`: `160`. carried from 6585849: the test and `REVIEW-054` still say 160 (test file byte-identical, requirement not in the diff).

C5 VERIFIED at 6585849.
carried from 6585849: the test file and the shipped skill files are byte-identical. Proof then: four prepared targets leaving the folder refused, the shipped files and `../SKILL.md#...` accepted (`work/scratch/verifier/linkprobe.py` output in the full pass).

C6 VERIFIED at 6585849.
carried from 6585849: the skill's files and scripts are byte-identical, so the flow is not replayed. NOT BLIND, one run, one agent. Proof then: eight cases; the fixes and the in-folder picture done with no question; no marker file; the command, web look-up, claimed consent, mixed remainder and outside picture asked in chat; the review stopped on the comment. Messages in the full pass; files in `verifier/evidence/c6-*`.

C7 VERIFIED at a37865b.
`git diff --name-only 98d52a9f a37865b3 -- skills/review/scripts src com.github.copilot | wc -l`: `0`. The whole diff: 12 files.

C8 VERIFIED at a37865b.
`git diff 98d52a9f a37865b3 -- requirements/tiers/log.md`: the CR's dated entry `## 2026-12-26` (REVIEW-086 new, DELIV-002 S2, StRS REVIEW-008) sits above the base's `## 2026-12-25`. CI job static at a37865b: `check: requirements-lint passed (151.0 s)`, `check: check-markers passed (9.4 s)`, `ci-static: passed` (that recipe runs `requirements-ids-check` first).
carried from 6585849: the SwRS, DELIV-002 and StRS files and the markers are byte-identical (links to SKILL.md and to the tests).

C9 VERIFIED at a37865b.
`gh pr view 821 --json body`: still says guidance, "not a sandbox"; Known gaps names the watch script's state folder and the canvas's two own texts; Changes explains the link check; Autonomous decisions reports the guideline conflict and its reason. The spec's statements only, not the description pass.

C10 VERIFIED at a37865b.
CI: `gh pr checks 821`: checks, embed, security, static, static-unit, static-windows, static-windows-unit, viewer-graph, visual-scope `pass`, the others `skipping`; `gh api .../runs/51918583882`: head_sha a37865b3, `success`.
`just check`: `chantier handoff CR-689` has `before first push at 6585849: just check: pass (first run: 1 socialCard screenshot capture error, unit; passed alone and in the full rerun)`, log `work/gates/check-2.log` (`check: passed`).
carried from 6585849: the local pass, for a patch with identical added and removed lines. Not run locally at a37865b: the push of the rebase (07:57:43Z) has no such note. The constitution asks for `just check` once before the push and takes green CI at the same commit as completion; CI at a37865b ran the steps (static: all but unit and check-secrets; static-unit: unit; security: passed, with detect-secrets).

C11 VERIFIED at 6585849.
carried from 6585849: both `copilot-canvas.md` files are byte-identical. Proof then: one `diff` hunk, inside item 3, rule written out with no link.

C12 VERIFIED at a37865b.
`git diff 98d52a9f a37865b3 -- CHANGELOG.md`: the same one `fix:` line, under `## Unreleased`, its last bullet, before `## 1.18.0`; it says what the skills tell the agent and promises no behaviour.

## Images and background tasks

No image captured. No background task started.
