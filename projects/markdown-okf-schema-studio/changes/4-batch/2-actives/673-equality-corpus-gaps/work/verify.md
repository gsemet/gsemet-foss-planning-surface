# CR-673 verification: VERIFIED

Head: 5ea21cce94db228711520d952314412f92b7b236
open: none

Delta pass after a restack: head `462e7ae` (base `9f63a42`) to `5ea21cc` (base `a81680c`). Claims 8, 9, 10 and 12 judged at `5ea21cc`; claims 1 to 7 and 11 carried from `462e7ae`.
CI at the head: run 51534151127, success.

Before of the carried claims: `771f1f60`. Pairs: `verifier/evidence/before-after.md`. Probes: `verifier/`. No suite, gate, lint, `just check` or single case was run in this pass.

## 1. The new check fails on `review-comments.md` with the previous corpus code and passes at the head

carried from 462e7ae: the CR's three test commits are unchanged (claim 12), and the base move touches neither the equality test files nor the two shipped documents.

SHA `462e7ae`, before `771f1f60`. `node verifier/probe_corpus.cjs` (head's `assertTestsSomething` on each corpus, each reading its own shipped files):

```
== base corpus 771f1f60, head's assertTestsSomething
docs/how-we-test.md: 9 edits, 9 change the text; check passes
docs/user/review-comments.md: 9 edits, 0 change the text; check FAILS: docs/user/review-comments.md: the edit "replace a word (first)" leaves the text unchanged
== head corpus 462e7ae
docs/how-we-test.md: 9 edits, 9 change the text; check passes
docs/user/review-comments.md: 9 edits, 9 change the text; check passes
15 documents, refused: none
```

`node --test out/test/page/editEqualitySharding.test.js`: head 7 of 7 pass. Head with the previous `PROSE` pattern: 6 pass, 1 fails, `docs/user/review-comments.md: the edit equality tests find no paragraph to edit`. The documentation text is not in the diff.

## 2. The check runs in the test of the document, before Chromium, in both Chromium tests

carried from 462e7ae: same reason as claim 1.

SHA `462e7ae`. Mutant (previous pattern), `node --test --test-name-pattern="docs/user/review-comments"`:

```
✖ an edited page is the loaded page: docs/user/review-comments.md (1.73ms)     ... find no paragraph to edit   tests 1, fail 1, todo 0
✖ an edited Studio is the loaded Studio: docs/user/review-comments.md (1.30ms) ... find no paragraph to edit   tests 1, fail 1, todo 0
```

The Studio test is red although the cases of this document are to-dos. Code: `assertTestsSomething(document, cases)` follows `chosen(document)` and precedes `launchHost`; the module loads (the tests are registered per document).

## 3. Refusals on prepared text

carried from 462e7ae: same reason as claim 1.

SHA `462e7ae`. `node verifier/probe_corpus.cjs`, texts of the Verifier's own:

```
headings, list and fence only: 0 edits; FAILS: prepared/x.md: the edit equality tests find no paragraph to edit
empty document: 0 edits; FAILS: ... find no paragraph to edit
prose with no word to replace: 9 edits; FAILS: prepared/x.md: the edit "replace a word (first)" leaves the text unchanged
wrapped prose with : ; ( ) ": 9 edits; passes
a shipped document with edits and an empty case list: FAILS: prepared/x.md: the edit equality tests find no case to run
an edit that changes nothing among good ones: FAILS: prepared/x.md: the edit "nothing" leaves the text unchanged
```

## 4. The two lists agree, and a test keeps them so

carried from 462e7ae: neither list, the corpus nor `visualScope.test.ts` changed.

SHA `462e7ae`. `node verifier/probe_lists.cjs` (the case "the list of the equality tests holds their shipped documents and itself, nothing else"):

```
head list: exit 0; pass 1
a shipped document missing: exit 1; fail 1 (- 'docs/user/review-comments.md')
the list itself missing: exit 1; fail 1 (- 'scripts/equality-scope-paths.txt')
another path added: exit 1; fail 1 (+ 'docs/index.md')
```

## 5. The verdicts of `just ci-visual-scope`

carried from 462e7ae: the base move changes nothing under `scripts/`, `.github/` or the `justfile`.

SHA `462e7ae`. `node verifier/probe_scope.mjs`: the real recipe and lists, one commit per case in a scratch clone. `<v> <e>` are the two stdout lines.

```
visual list path (src/core/render/incrementalRender.ts)        true true
only docs/how-we-test.md                                       false true
only docs/user/review-comments.md                              false true
only scripts/equality-scope-paths.txt                          false true
CONTRIBUTING.md (neither list)                                 false false
docs/user/review-comments.mdx (neighbour)                      false false
shipped document renamed away (old path)                       false true
file renamed into a shipped path (new path)                    false true
shipped document deleted                                       false true
visual path and shipped document                               true true
push, and workflow_dispatch, document on neither list          true true
empty diff                                                     false false
unknown base                                                   exit 1, stdout empty, "cannot find the merge base of origin/no-such-branch and HEAD; fetch the base"
each list missing, each list empty (4 runs)                    exit 1, stdout empty, "cannot read the scope list ..." / "... holds no entry"
```

Every successful run ends stderr with `ci-visual-scope: visual=<v> equality=<e>`.

Seen again on the real CI at `5ea21cc`, job `visual-scope` of run 51534151127: `3 of 151 changed paths are on the list of the equality tests`, `visual=true equality=true`.

## 6. `checks` accepts skipped jobs in the two cases only

carried from 462e7ae: `ci.yml` is unchanged by the move.

SHA `462e7ae`. `node verifier/probe_checks.cjs`: the `run` script of `checks` read from `ci.yml`, every result (success, failure, cancelled, skipped) of the six jobs under `false/false`, `false/true`, `true/true`, plus other jobs skipped or failed and missing verdicts.

```
combinations run: 12346 of 12346
accepted (5):
  false/false all success      false/false six skipped
  false/true  all success      false/true  equality success, five others skipped
  true/true   all success
```

So `equality` skipped, failed or cancelled with verdict `true` is refused, as are any other skip, any failure and a missing verdict with a skip. (All success with no skip passes whatever the verdicts, as before this change.)

## 7. Workflow wiring, and `preflight` unchanged

carried from 462e7ae: `ci.yml` and `justfile` are unchanged by the move.

SHA `462e7ae`. Parsed `ci.yml`: `equality` needs `visual-scope`, `if: needs.visual-scope.outputs.equality == 'true'`; `visual` to `visual-4` and `report` keep `outputs.visual`. `git diff 771f1f60 462e7ae -- justfile` changes comment lines only.

At `5ea21cc`, job `checks` of run 51534151127 logs `success success success success success success; visual scope: true; equality scope: true`.

The "`equality` alone" case on the real CI cannot be shown by this PR (it is in the visual scope); the specification expects this and asks for claims 5 and 6 instead.

## 8. The tests really run, and CI at the head

SHA `5ea21cc`. `gh run view 51534151127`: `pull_request`, `headSha` 5ea21cce94db..., completed success; `static`, `static-unit`, `static-windows`, `static-windows-unit`, `security`, `viewer-graph`, `embed`, `visual-scope`, `visual` to `visual-4`, `equality` 1 to 4, `report` and `checks` all success. Skipped: the jobs a pull request does not run (`release-check`, `integration`, `acceptance`, `perf`, `stress`, `toc-loop`, `gallery`, `tag-release`, `release`, `pages`).

The run checked out `Merge 5ea21cce... into cc2e3a2b...` (the CR-669 branch, the PR's base when the run was created; the PR's base is now the CR-671 branch). `git merge-base --is-ancestor cc2e3a2b 5ea21cce` exits 0, so the tree tested is the head's.

Reports downloaded by the Verifier (`scratch/verifier-after-51534151127`), `python -I verifier/junit_compare.py`, against `462e7ae` and against the runs before the CR (51473419657):

```
vs 462e7ae:  335 -> 335 cases   removed: []   added: 0   state changed: []   failed and not a to-do: []
vs before:   326 -> 335 cases   removed: []   added: 9 (Studio, docs/user/review-comments.md)   state changed: []   failed and not a to-do: []
page   docs/how-we-test.md          9 passed, shard 4
Studio docs/how-we-test.md          9 to-do, shard 4, 0 failing
page   docs/user/review-comments.md 9 passed, shard 4
Studio docs/user/review-comments.md 9 to-do, shard 4, 9 failing ("after undo: the edited Studio is not the loaded one", insert point)
```

So the product changes of the new base turn no equality case. The nine failing to-dos are what the specification allows ("may be reported as to-dos"); every revived page case passes.

Gate: no long gate is defined in `chantier.yaml`; CI covers the head. Before the first push: Driver's note `before first push at aa193c34: just check: pass`, log `work/gates/check-aa193c34.log` (first line `check: format passed (0.4 s)`, ends `check: passed`, `EXIT=0`). `handoff CR-673` shows the head 5ea21cc.

## 9. Time (specification section 3)

SHA `5ea21cc`. `gh run view`, seconds of jobs `equality` 1 to 4:

```
before the CR      (51473419657)   413  379  356  402
9d7df50, no move   (51500829983)   379  381  284  592
462e7ae            (51508501862)   439  360  446  448
5ea21cc            (51534151127)   367  335  349  400
```

The move of `included files` brought shard 4 from 592 s, far the slowest, to 448 and 400 s. At the head every shard job is shorter than before the CR, and the longest (400 s) is under the longest before (413 s). Shard 4's job is still the longest, by 33 s in this run (2 s at `462e7ae`); shard 1, one document this CR does not touch, varies by 72 s between those two runs, and Studio test times at the head are 268, 266, 276, 334 s against 359, 267, 286, 312 s computed in the comment of `EQUALITY_SHARDS`. Judged to meet the section: the gap is within what the runners vary. No case removed (claim 8), no time limit changed (claim 12).

## 10. Requirements and texts (section 4)

SHA `5ea21cc`. `git diff a81680c2 5ea21cce -- requirements/tiers/log.md` adds the one dated CR-673 entry (10 lines). On the file at the head: no `###` heading twice, one entry each for CR-669 to CR-675, no heading without a blank line before it. So the dropped fourth commit leaves neither a duplicate CR-674 entry nor an entry run into the next. Job `static` success in run 51534151127.

The other texts (DELIV-035, WORK-015, `AGENTS.md`, `CONTRIBUTING.md`, `ci.guidelines.md`, `docs/how-we-test.md`, `test-levels.svg`, comments) are carried from 462e7ae: the same patch on a base that does not touch what they describe. No `CHANGELOG.md` line of this CR, no `src/` file in `git diff --stat a81680c2 5ea21cce`.

## 11. Existing assertions change only for the second verdict

carried from 462e7ae: the CR's diff of `test/build/` is the same patch (claim 12).

SHA `462e7ae`, diff of `test/build/`: two stdout lines, the last stderr line, the "not a pull request" message, the `outputs` of `visual-scope`, the condition of `equality`, and the `checks` helper and its log line. No assertion removed.

## 12. The restack keeps the CR's patch

SHA `5ea21cc`. `git range-diff 9f63a42..462e7ae a81680c..5ea21cc`:

```
f8330417 = ad69761a test: fail the equality tests on a page they cannot edit
ae549a58 = a41cb6b9 test: record the new durations of the equality shards
b69869e0 = 5ea21cce test: balance the equality shards
462e7ae4 < -        docs: put the requirements log in form   (added one blank line; claim 10)
```

The other `<` lines are commits of the old base range. `git rev-parse HEAD origin/<branch>` gives 5ea21cce twice; worktree clean; `merge-base a81680c2 5ea21cce` is a81680c2.

No image captured and none carried by the PR.
