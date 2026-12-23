# Equality tests: no document tests nothing, no doc change skips them

## Goal

The edit equality tests check that a page that took an edit is the page a fresh load gives. Two of their documents are shipped documentation pages: `docs/how-we-test.md` and `docs/user/review-comments.md`.

After this change:

- a shipped document that gives the tests nothing to edit fails them, instead of passing;
- a pull request that changes only one of these documents runs the equality tests, and not the rest of the visual stage.

Only the tests and the CI change. The product does not change.

**This change starts after CR-669** (`normal-cr-in-40-minutes-to-green-ci`) is merged. CR-669 creates the job `equality` and the target `just ci-equality [SHARD]` used here. Its names below come from its specification and its worktree on 2026-12-23. If the merged names differ, use the merged ones.

## Today

Read at `ea6babe6`:

- **A document that tests nothing.** `shippedDocuments()` in `test/page/editEqualityCorpus.ts` edits only the paragraphs that match `PROSE`: a single line of letters and simple punctuation, over 50 characters.
  - `docs/user/review-comments.md` has none. Its replacements and insertions change nothing, and its deletions remove nothing.
  - In CI run 51065182605, its page test passed in 19.8 s by comparing a page with itself, and its Studio test passed in 88 ms with no case.
  - `docs/how-we-test.md` has two such paragraphs.
- **A change that does not run its test.** `scripts/visual-scope.sh` gives one verdict, `visual`, from `scripts/visual-scope-paths.txt`. No file under `docs/` is in that list. CR-669 makes `equality` depend on the same verdict.

## What changes

### 1. A document with nothing to edit fails

In `test/page/editEqualityCorpus.ts`:

- A shipped document with no editable paragraph gets an empty list of edits, never edits that do nothing.
- A shared check, called by both Chromium tests, fails a document when:
  - it has no edit;
  - or one of a shipped document's edits leaves its text unchanged.
- The message names the file and the cause, for example: `docs/user/review-comments.md: the edit equality tests find no paragraph to edit`.

Where the check runs matters:

- **In the test of the document**, before Chromium starts and outside the cases. In `test/host-web/editEqualityInChromium.test.ts`, the cases of shipped documents are to-dos (`divergenceOf`), so a failure inside a case would not turn the test red.
- **Not while the module loads**: one bad document must not stop the tests of the others.
- **After the filter of the Studio test**: `chosen()` drops edits that leave the text unchanged. It stays, because the edits of included files rely on it, but a document left with no case fails.
- **Also without a browser**, in `test/page/editEqualitySharding.test.ts`, on the shipped files themselves. That file is part of `just unit`, so every pull request runs it.

`docs/user/review-comments.md` must pass this check when the change ships, with cases that really edit it. How is decision 1, below.

### 2. A change to a shipped document runs the equality tests alone

**The list.** A new file, `scripts/equality-scope-paths.txt`, has the format of `scripts/visual-scope-paths.txt`. It holds the two shipped documents and itself. A test keeps it equal to the list `SHIPPED` of the corpus (section "Evidence").

**The verdict.** `scripts/visual-scope.sh`, run by `just ci-visual-scope`, prints two lines on stdout instead of one: `visual=<true|false>`, then `equality=<true|false>`.

| Run | `visual` | `equality` |
| --- | --- | --- |
| Push to `main`, or dispatch | `true` | `true` |
| Pull request that changes a path of the visual list | `true` | `true` |
| Pull request that changes a path of the equality list, and none of the visual list | `false` | `true` |
| Any other pull request | `false` | `false` |

- Stderr keeps its explanations, names the paths that match the equality list, and ends with both verdicts.
- A renamed file still counts by its old and its new path.
- With no merge base, or a list that is missing or empty, the script still fails with nothing on stdout.

**The workflow**, `.github/workflows/ci.yml`:

- The job `visual-scope` gets a second output, `equality`.
- The job `equality` runs when that output is `true`. All its shards run: the owner asked for the job, not for a part of it.
- `visual`, `visual-2`, `visual-3`, `visual-4` and `report` keep the condition `visual`.
- `checks` accepts skipped jobs in two cases only:

| `visual` | `equality` | Accepted |
| --- | --- | --- |
| `false` | `false` | exactly six skipped: the four visual jobs, `equality` and `report` |
| `false` | `true` | exactly five skipped: the four visual jobs and `report`; `equality` must succeed |

Any other skip, failure or missing verdict fails `checks`, as today. `just preflight` does not change: it always runs both stages.

### 3. Time

`docs/user/review-comments.md` goes from no Studio case to nine. It is in the same shard as `docs/how-we-test.md` in CR-669's layout. If that shard becomes the slowest equality job, move documents between shards in `EQUALITY_SHARDS`. No case is removed and no time limit is raised. The comment above `EQUALITY_SHARDS` takes the new figures and names their run.

### 4. Requirements and documents

- **`SwRS-MDOKFSTUDIO-DELIV-035`, S5**: the rows on `just ci-visual-scope`, on the skipped jobs and on `checks` take the two verdicts. A new row covers the equality list.
- **`SwRS-MDOKFSTUDIO-WORK-015`**, verification notes for S13: a corpus document with nothing to edit fails.
- Then `just requirements-update` and a dated entry in `requirements/tiers/log.md`.
- **Texts that say when `equality` runs**: `AGENTS.md`, `CONTRIBUTING.md`, rule 13 of `.agents/guidelines/ci.guidelines.md`, `docs/how-we-test.md` with the description in `images/how-we-test/test-levels.svg`, and the comments of `ci.yml`, the `justfile`, `scripts/visual-scope.sh` and `scripts/visual-scope-paths.txt`.
- **Changelog**: no line. The pull request says "No user-facing change".

## Decisions

From `02-answers.md`, 2026-12-23:

1. **Batch** (owner): this item joins the running batch, batch-16.
2. **A change to a corpus document only** (owner): "Lancer leur job seul (Recommended)", that is, run their job alone. Only the equality tests run in addition, in the job CR-669 gives them, not the whole visual stage.
3. **A document with no editable paragraph** fails the test instead of passing, as the request says.
4. **Order**: this change builds on CR-669 and waits for it.
5. **Spec critic**: no, the change covers tests and CI scope only.

## Out of scope

- The to-do marks of the Studio test (`divergenceOf`) and the behaviour behind them.
- The cost of the `diagrams` document, which CR-669 measures.
- The visual list: no document is added to it. `test/build/visualScope.test.ts` still expects `docs/how-we-test.md` outside it.
- Adding documents to the corpus or removing any.

## Evidence

### Before the push

1. **The gap is caught.** The new check in `editEqualitySharding.test.ts` fails on `docs/user/review-comments.md` with the corpus code of the base, and passes at the head. Show both outputs. It reads the shipped files, not copies.
2. **The refusals**, on a prepared text, because the shipped files can no longer hold these cases: a document with no editable paragraph, and an edit that changes nothing. Each fails with its message.
3. **The two lists agree.** A test in `test/build/visualScope.test.ts` fails when a document of `SHIPPED` is missing from `scripts/equality-scope-paths.txt`, or when the list holds anything but those documents and itself.
4. **The verdicts.** `test/build/test_visual_scope.py` covers the four rows of the first table on scratch repositories, each shipped document alone, a renamed one, and the errors.
5. **The gate.** The same file covers both accepted cases of `checks`, and refuses `equality` skipped, failed or cancelled when its verdict is `true`.
6. Existing assertions change only for the second verdict; the pull request explains each one.
7. **The tests really run**: `just ci-equality` on the shard that holds the two documents, with Chromium. The report shows nine page cases and nine Studio cases for `docs/user/review-comments.md`. The Studio cases may be reported as to-dos.

### On the CI, at the pushed head

8. All equality shards are green, with the same cases as before plus the Studio cases of `docs/user/review-comments.md`. Give the duration of each shard before and after.

This pull request changes `test/page/`, so it runs the whole visual stage. It cannot show the "equality alone" case on the real CI: points 4 and 5 prove it by test, and the first later pull request that changes only one of the two documents will confirm it. The pull request says so.

## Decisions of the Chief of Staff

1. How `review-comments.md` gets editable paragraphs: widen what counts as an editable paragraph (paragraphs wrapped over several lines, and `:`, `;`, `(`, `)`, `"`). The documentation keeps its text.
2. If a revived page case finds a real difference: hand the change back with the failing case; the product fix is its own change request. The case is neither removed nor marked as a to-do without the owner's word.

## Open questions

None.
