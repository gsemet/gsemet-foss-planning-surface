# CR-705 rebase on origin/main

- Result: rebased on `1b846272`, 2 commits (`dea2ff0c`, `e35a284d`), head `e35a284d`, no merge commit, clean tree. Not pushed.
- Gate: `fnm exec -- just check`: passed on the second run (tests 8869, fail 0, skipped 67; 1037.6 s).
- First run failed, one test of `unit`, `test/page/commentRestyle.test.js`: "one reply restyled 25597 elements, more than 100"; that file alone then passed 3 of 3, with no change in between.
- open: none

## Commit 1: CHANGELOG.md, "Unreleased"

Both lines kept: this CR's one-Undo fix first, then main's side preview reload fix.

## Commit 2: .github/workflows/ci.yml, job `acceptance`

- Matrix: `block-editing` and `palette-slash` join main's shards, in the order of `test/shared/e2eGroups.ts`.
- Job limit (conflict): main's measured 5 minutes stays for `rendering-core`, `lifecycle-sync` and `trust-security`; the two unmeasured shards get main's ceiling, 30, for their first heavy run.
- Step limit (merged without a conflict, wrongly): this branch's 20 had replaced main's 3 for every shard. Now 3 for the measured shards and 20 for the two new ones.
- `test/build/test_workflows.py`, changed to follow: its expression reader knows `matrix.*`, and the budget test evaluates both limits for each shard (step below job, job at most 30, step at most 20).

## Commit 2: test/walks/bench.ts

- Kept this branch's bench (one preview per page, edit and save keys, Undo history, settings, file dialog, reopen).
- It serves its pages through main's `test/walks/pageServer.ts`; its own copy of the path helpers and main's single panel block are gone.

## Commit 2: requirements/guidelines/project.guidelines.md, "Benches"

- Bench bullets: this branch's two (what the bench stands for; simulated inputs) replace main's shorter first one, then main's workspace window bullets follow.
- Acceptance groups: the sentence lists the five groups.

## Commit 2: docs/how-we-test.md

- Walks: this branch's wording on documents shared with real VS Code, then main's sentences on the workspace walks.
- Acceptance: the sentences of the four groups kept; "Groups with acceptance files" names the five on one line (`test/site/howWeTest.test.ts` reads that line only).

## Checked, no change

`requirements/tiers/log.md` merged alone: this CR's entry and main's are under one `2026-12-27` heading.

## Other checks

Run on the resolved tree before `git rebase --continue`; the committed tree is that tree (`c6baa2e8`).

- `just dev`: passed.
- `just requirements-update`: passed, no file changed.
- `npm run test:walks` (compiled and bundled first, Chromium required): 63 of 63, none skipped.
- The acceptance tests in real VS Code were not run.
- `just check` is longer than the foreground limit of the shell: run in the background, waited for with a bounded poll. No task is left running.

## Left for others

- Set the limits of `block-editing` and `palette-slash` from the first heavy run that has them. `.agents/guidelines/ci.guidelines.md` rule 11 still says 5 and 3 for each shard.
- `test/walks/vscodeWindow.ts` (from main): its fake text editor's `edit()` returns false, while this CR saves a block through `TextEditor.edit` when a text editor shows the document. No workspace walk edits a block today; one that did would see the save refused.
