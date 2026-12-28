# PR #711 description, as posted: VERIFIED

Head: f9eda22210109f2840329b7ccdcd8fc58e77ea7a
Failed: none
Wording: 7, below
Still open in the text itself, and stated there: `just check` on macOS (UNVERIFIED, jobs pending)

`<W>` is the CR's work folder. All checks judged at f9eda22.

## Posted text and head: pass

`gh pr view 711 --json headRefOid,title,body`: head f9eda22210109f2840329b7ccdcd8fc58e77ea7a, title "feat(cards): write release notes for readers who do not know the feature". `diff --strip-trailing-cr` of the posted body against `<W>/pr-body.md` differs by one trailing blank line only. The blob ids of the five changed files equal those of `<W>/scratch/inspector-diff-2.patch`.

## Renders: pass

`gh api repos/gsemet/chantier/pulls/711 -H "Accept: application/vnd.github.html+json"`: all sections, both quoted items, the Details fold and the six task boxes (4 checked, 2 unchecked) render. No image in the body, so no image look. No pull request template or description rule in the project.

## Matches the diff: pass

`git diff 19ec4d0..f9eda22`: `release-template.md`, `topics/release-evidence.md`, `topics/release-notes.md`, `test_help_topics.py`, `test_release_template_card.py`. Each is in Changes; nothing claimed is missing. The writing rules on ids, unfamiliar words and bold setting names are not spelled out (Wording 4).

## Facts and boxes: pass

| Claim | Proof |
| --- | --- |
| Published item and its rewrite | `verify.md` claim 3 |
| Tests read the new text, refuse the removed sentences; pass at head, fail on base | `verify.md` claim 5 (14 passed; base 4 failed, 10 passed) |
| Local gates: None (box unchecked) | the template's wording; no note of a run at f9eda22 |
| Sample read cold, three items understood, ten of eleven questions | `verify.md` claims 1 and 2 |
| Review approved at 19ec4d0, committed as f9eda22 | `chantier log CR-669`: "r2 inspector approved at 19ec4d0...", "r2 approved, committed as f9eda22" |
| CI: Linux, Windows, scenario, both eval dry runs passed; macOS queued | `gh pr checks 711`: ubuntu, windows 1/2 and 2/2, scenario, both eval-dry-run pass; macos 1/2 and 2/2 pending |

The sample was written before its template's last edit: `evidence/sample-release-notes.md` is dated 03:26, round 2 ran from 03:29 and the commit is 03:33. `diff <W>/scratch/inspector-diff-1.patch <W>/scratch/inspector-diff-2.patch` shows that the only edit is the "After" cell of the new banned-constructions row. No rule changed and the sample was judged at f9eda22, so the proof carries; the text does not say it was carried (Wording 1).

## Gaps, decisions, ticket: pass

Known gaps holds the one unproven claim and the gaps of `verify.md` (picture, Graph tab, `chantier web`). The autonomous decisions match `02-answers.md` (D1, Q1 to Q4) and `<W>/coder/r1.md` (breaking highlights). The specification has no `issue:` line. The Review box names a recorded pass.

## Wording

Wording: Test plan: "a sample of release notes written from the changed template at `f9eda22`, read cold by someone who did not write it" -> "a sample of release notes written from the changed template before its last edit (one example row, no rule changed), read at `f9eda22` by someone who did not write it and had seen nothing else about the features"
Wording: Test plan: "No before and after run: the change is to a text template" -> "No before and after screenshot: the change is to a text template"
Wording: Impacts: "are longer and explain each new feature" -> "are longer and explain each highlighted new feature"
Wording: Changes: "a new Performance section; an eleventh self-check question." -> "a new Performance section; an eleventh self-check question; no requirement id or CR number in the notes, unfamiliar product words explained where they first appear, setting names in bold."
Wording: Summary: "A feature item in the shipped release template now says what the feature is and why the reader cares, how to use it, and its limits" -> "The shipped release template now asks each feature highlight to say what the feature is and why the reader cares, how to use it, and its limits"
Wording: Known gaps: "The sample holds three highlights only" -> "The sample of release notes written to try the template (not part of this PR) holds three highlights only"
Wording: Known gaps: "which is not on the path" -> "a command the plugin install does not put on the PATH"
