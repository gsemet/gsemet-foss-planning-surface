# CR-673 verification: VERIFIED

Head: 462e7ae4a35dabd90b730eb52d62bfe29d8d4738
open: none

All claims judged at `462e7ae`, full pass. Before: `771f1f60`. Pairs: `verifier/evidence/before-after.md`. Probes: `verifier/` (run from the CR worktree; their trees under `out/verifier/` were removed, `git status` clean after).

Single cases run here, under the "changes what a check covers" exception: `editEqualitySharding.test.js`, the `review-comments.md` case of both Chromium test files (on a mutant), the one list case of `visualScope.test.js`. No suite, gate, lint or `just check` was run.

## 1. The new check fails on `review-comments.md` with the previous corpus code and passes at the head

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

SHA `462e7ae`. Mutant (previous pattern), `node --test --test-name-pattern="docs/user/review-comments"`:

```
✖ an edited page is the loaded page: docs/user/review-comments.md (1.73ms)     ... find no paragraph to edit   tests 1, fail 1, todo 0
✖ an edited Studio is the loaded Studio: docs/user/review-comments.md (1.30ms) ... find no paragraph to edit   tests 1, fail 1, todo 0
```

The Studio test is red although the cases of this document are to-dos. Code: `assertTestsSomething(document, cases)` follows `chosen(document)` and precedes `launchHost`; the module loads (the tests are registered per document).

## 3. Refusals on prepared text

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

SHA `462e7ae`. `node verifier/probe_lists.cjs` (the case "the list of the equality tests holds their shipped documents and itself, nothing else"):

```
head list: exit 0; pass 1
a shipped document missing: exit 1; fail 1 (- 'docs/user/review-comments.md')
the list itself missing: exit 1; fail 1 (- 'scripts/equality-scope-paths.txt')
another path added: exit 1; fail 1 (+ 'docs/index.md')
```

## 5. The verdicts of `just ci-visual-scope`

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

Every successful run ends stderr with `ci-visual-scope: visual=<v> equality=<e>`. This change against its own base (`just ci-visual-scope 771f1f60`): `true true`.

## 6. `checks` accepts skipped jobs in the two cases only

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

SHA `462e7ae`. Parsed `ci.yml`: `equality` needs `visual-scope`, `if: needs.visual-scope.outputs.equality == 'true'`; `visual` to `visual-4` and `report` keep `outputs.visual`. All four shards of the matrix ran in run 51508501862. Live log of that run: job `visual-scope` `ci-visual-scope: visual=true equality=true`; job `checks` `visual scope: true; equality scope: true`. `git diff 771f1f60 HEAD -- justfile` changes comment lines only.

The "`equality` alone" case on the real CI cannot be shown by this PR (it is in the visual scope); the specification expects this and asks for claims 5 and 6 instead.

## 8. The tests really run, and CI at the head

SHA `462e7ae`. Run 51508501862 (`workflow_dispatch`, `headSha` 462e7ae4a35d..., conclusion success; every job that ran is green, `checks` included). `gh pr checks 794` reports no checks: the PR is `CONFLICTING` with its base until the stack is rebuilt. Reports downloaded by the Verifier (`scratch/verifier-after-51508501862`, before: `scratch/verifier-before-51473419657`), `python -I verifier/junit_compare.py`:

```
before: 326 cases   after: 335 cases   removed: []   added: 9 (Studio, docs/user/review-comments.md)
state changed: []   failed and not a to-do: []
page   docs/how-we-test.md          9 passed, shard 4
Studio docs/how-we-test.md          9 to-do, shard 4, 0 failing
page   docs/user/review-comments.md 9 passed, shard 4
Studio docs/user/review-comments.md 9 to-do, shard 4, 9 failing ("after undo: the edited Studio is not the loaded one", insert point)
```

The nine failing to-dos are what the specification allows ("may be reported as to-dos"); every revived page case passes.

Gate before the first push: Driver's note `before first push at aa193c34: just check: pass`, log `work/gates/check-aa193c34.log` (ends `check: passed`, `EXIT=0`). No long gate is defined in `chantier.yaml`; CI covers the head.

## 9. Time (specification section 3)

SHA `462e7ae`. Job durations from `gh run view`: before (51473419657) 413, 379, 356, 402 s; head (51508501862) 439, 360, 446, 448 s. `included files` moved from shard 4 to shard 3; no case removed (claim 8), `git diff` changes no time limit. Shard 4's job is still the longest by 2 s, within run-to-run noise; its test time is not the longest (Studio 341 s and page 121 s, shard 3: 372 and 153 s), so the move is judged to meet the section.

The comment above `EQUALITY_SHARDS` names run 51498131829 (`aa193c3`): its reports give Studio 359, 267, 232, 366 s in the old layout and 54.4 s for `included files`, so 359, 267, 286, 312 s as written. "Page test shorter in every shard" holds at the head.

## 10. Requirements and texts (section 4)

SHA `462e7ae`, `git diff 771f1f60 HEAD`. DELIV-035 S5 rows carry the two verdicts, the equality list and the two accepted cases of `checks`, matching claims 4 to 6; WORK-015 has the verification note for S13; `requirements/tiers/log.md` has a dated entry; `AGENTS.md`, `CONTRIBUTING.md`, `ci.guidelines.md` rule 13, `docs/how-we-test.md`, `test-levels.svg` (label and description) and the comments of `ci.yml`, `justfile`, `visual-scope.sh`, `visual-scope-paths.txt` say when `equality` runs; a `grep` for `visual scope|visual-scope|equality` found no stale statement. No `CHANGELOG.md` line. No product file (`src/`) in the diff. Requirements lint: job `static` green in run 51508501862, not rerun.

## 11. Existing assertions change only for the second verdict

SHA `462e7ae`, diff of `test/build/`: two stdout lines, the last stderr line, the "not a pull request" message, the `outputs` of `visual-scope`, the condition of `equality`, and the `checks` helper and its log line. No assertion removed.

No image captured and none carried by the PR.
