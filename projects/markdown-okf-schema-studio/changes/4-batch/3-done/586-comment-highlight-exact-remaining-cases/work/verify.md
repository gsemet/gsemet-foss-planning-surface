# CR-586 Comment highlight: exact placement in the remaining cases

Head: 8f7f7f133026f2401a60058add66fb4c09a641b6

PR 675 (draft, base main). Judged SHA of every claim below: 8f7f7f13, unless it says `carried from`.
Base: origin/main b425e9d6. Previous judgment: 41ddfae0, NOT VERIFIED on F1 and F2.

Paths: `V` is `work/verifier`. "base" is b425e9d6 compiled in an ignored folder of the worktree's
`out/`, removed after the run.

The user's decision for this CR (2026-12-10, in the Verifier's prompt and in the handoff notes): no
further docs round; the sentences that understate how far a page selection widens, listed in the
PR's Known gaps, are left to a follow-up documentation change. What Known gaps lists is accepted.

## Result

F1 and F2 are cleared (documented, and listed in Known gaps). The code fixes behave after the rebase
onto CR-588, no regression was found, CI and preflight are green at the head, and the posted
description holds. Three wording points and one documentation point are left, none changing the
verdict. The three wording points were applied since: see claim 14.

## Claims

### 1. Head and what moved since the last judgment

`git rev-parse HEAD` -> `8f7f7f133026f2401a60058add66fb4c09a641b6`; the same on the pushed branch
(`git ls-remote origin`) and on the PR (`gh pr view 675 --json headRefOid`). `git merge-base
--is-ancestor origin/main HEAD` -> contained; `git log --merges origin/main..HEAD` -> 0.

`git range-diff 3701e616..41ddfae0 origin/main..HEAD`:

```text
1:  fa2f8c41 ! 1:  84bfc222 fix(render): highlight the commented passage instead of its whole block
2:  41ddfae0 ! 2:  4e448a5f docs: name the pull request in the comment highlight changelog line
-:  -------- > 3:  8f7f7f13 docs: list the known limits of the comment highlight and of copy
```

The added and removed lines of `src` and `test` are the same before and after the rebase
(`diff` of the changed lines of `git diff 3701e616 41ddfae0 -- src test` and of `git diff
origin/main HEAD -- src test` -> 0 lines differ).

### 2. F1 cleared: the `<img>` shapes are in the known limits and in Known gaps

`V/probe.js` on `cases-gaps.js`, `cases-gaps2.js`, `cases-gapsr7.js` (outputs in `V/head-8f7/`).
`node V/cmp.js V V/head-8f7 -head` -> `gaps: 29 cases, 0 differ`, `gaps2: 6 cases, 0 differ` against
the results the last judgment failed on. Those shapes are now stated in
`docs/user/review-comments.md` lines 161-193 (tag closing a directive after a table, rule, target
line, math, `%` or link definition; tag under a footnote definition of one token, of several words,
a heading one, after a blank line), and Known gaps bullets 1 and 2 name them. Bullet 1: an image
closing a tab item after a table or a rule is highlighted from the start of the tab set, at head and
base. Bullet 2: under a token footnote the tag alone shows a badge and a page selection leaves the
image out; under a heading footnote it shows a badge.

"The previous release does the same": `git diff --stat v1.16.0 3701e616 -- src` -> empty (carried
from 41ddfae0: the release and that base do not move), and head and base b425e9d6 give the same on all
of them (`V/base-b425/`: 29 and 6 cases, 0 differ in highlight, badge or error) for
these shapes.

### 3. F2 cleared: the copy cases are listed

`V/probe-copy.js` and `V/probe-copy-deflist.js` (head and base, `balanceEdges` off and on):

- a word under a heading that opens a tight list item (top level, numbered, setext, nested, quote)
  copies the heading with its marker, at head and base; inside a note it copies the word;
- a word in the first paragraph of a definition that `$$` follows with no blank line copies the whole
  definition list, at head and base; with a blank line it copies the word;
- the other cases of the CR copy exactly the selected word at head.

Known gaps bullet 3 and `docs/user/settings.md` list both.

### 4. Known gaps bullets 4 and 5 are true

`V/cases-gapsr7.js`, head and base: words under a heading opening a tight list item take the whole
top-level list (nested too), exact inside a note; words in a tab item with `$$` inside a note take
the whole note. Bullet 4 says so, and that the known limits and REVIEW-226 say less. Bullet 5 ("may
also state imprecisely") agrees with the definition-list copy of claim 3.

### 5. The fixes behave after the rebase onto CR-588

`node V/cmp.js V V/head-8f7 -head` (this head against the results of 41ddfae0):

```text
request: 74 cases, 0 differ, 2 errors
limits: 55 cases, 0 differ, 2 errors
places: 24 cases, 0 differ, 0 errors
alone: 37 cases, 0 differ, 0 errors
gaps: 29 cases, 0 differ, 0 errors
gaps2: 6 cases, 0 differ, 0 errors
chip: 5 cases, 0 differ, 5 errors
raw: 10 cases, 0 differ, 1 errors
```

The errors are the same "no Comment button" ones as at 41ddfae0.

`V/cases-table-rows.js` (paragraph before `$$`, tight two-line item, bare table, final backslash, at
top level and in a tab item, note, card, warning, alert): head highlights exactly the word in 23 of
24, where base widens most of them. The 24th, `$$` in a tab item, takes the whole tab set at head and
base (`V/cases-tabmath.js`: with or without a blank line before `$$`), the limit that
`review-comments.md` lines 202-204 states.

Real page flow, `V/probe-flow.js` (select in Chromium, Comment, Save, the posted message through
`CommentsController`, the written document rendered again), `V/head-8f7/flow.txt`:

- code inside a code block, in 9 documents (top level, after a paragraph followed by `$$`, in a note,
  in a quote, in a tight item, under an indented heading, in a note before an own-line `<img>`, after
  a final backslash, second of two identical blocks): the comment is saved, the highlight is the
  selected code in that block, no badge, the code is unchanged; the same at base (`flow-base.txt`);
- code in a footnote definition has no Comment button, at head and base alike;
- prose (tight item, footnote word, quoted table cell, paragraph before math, indented heading, final
  backslash, item beside a two-line code span): the highlight is exactly the selected word.

### 6. Tests

`STUDIO_REQUIRE_CHROMIUM=1`, compiled head, 9 files (`inFilePlacement`, `rawCopy`, `commentMarkers`,
`mystRawHtml`, `commentInContainerInChromium`, `codeTarget`, `codeTargetComments`, `commentCompose`,
`commentCodeTargets`): `tests 163, pass 163, fail 0` (`V/head-8f7/tests-head.txt`).
The head tests of `inFilePlacement`, `rawCopy`, `commentMarkers`, `commentInContainerInChromium`
against base `src`: `tests 108, pass 100, fail 8` (`tests-on-base.txt`).

### 7. No regression against base b425e9d6

`V/diff-page-8f7.js`, `V/diff-planner-8f7.js` (96 adversarial sources), the same figures as at
41ddfae0:

```text
{"sources":96,"selections":691,"placedSame":392,"placedNarrower":261,"placedWorse":2,"copySame":428,"copyNarrower":235,"copyWorse":28}
{"sources":96,"selections":713,"same":668,"narrower":0,"worse":15}
```

carried from 41ddfae0 (the figures and the CR's source patch have not changed) for what the "worse"
rows are: the 28 longer copies are fixes (base copied only the first line of a tight item); the 2
placements select a hidden HTML-comment body that has no Comment button; the 15 are a passage
starting at the first character of a footnote definition, the documented limit.

### 8. Documented limits sampled

Start under `$$` refused; moved thread under `%` refused; after raw HTML and a blank line a badge (the
second word exact), in a quote from the quote's start; note after a table from the note's start
(second word exact); version note and tab with a footnote taken whole; after a footnote definition of
several words, or a heading one, and a blank line a badge (`V/cases-after-fn.js`, head and base
alike); first word after a fenced block in a quote or an alert highlighted from its start
(`V/cases-quote-fence.js`, head and base alike).

### 9. No performance cost

carried from 41ddfae0: the CR's `src` patch is unchanged (claim 1). `V/perf.js`, 5104-line document,
median of 7: render base 182 ms, head 191 ms (`V/perf.txt`). A comment starting at a footnote
definition's first character costs one more placement attempt (about +220 ms there), once.

### 10. CI

`gh pr checks 675` at 8f7f7f13: checks, report, security, static, static-windows, viewer-graph,
visual, visual-2, visual-3, visual-4, visual-scope pass; gallery, acceptance, integration, pages,
perf, release, release-check, stress, tag-release, toc-loop skipping.

### 11. Preflight

`work/gates/preflight-8f7f7f1.log`, first line `rm -rf out .artifacts`; line 41 `check: passed`; line
72 `ci-static: passed`; line 320 `security-scan: passed for commit
8f7f7f133026f2401a60058add66fb4c09a641b6 (blocking findings 0, failures 0)`; line 321 `ci-security:
passed`; visual, viewer-graph, integration, acceptance, perf, report and gallery skipped on Windows.
`handoff CR-586`: "preflight passed at 8f7f7f133026f2401a60058add66fb4c09a641b6". I did not run it.

### 12. Requirements update

`just requirements-update` -> exit 0, `0 indexes updated`, `0 requirement OKF projections updated`;
`git status --short` empty afterwards.

### 13. PR description, as posted

- `gh pr view 675 --json body` equals `work/pr-body.md` (carriage returns aside).
- GitHub's `body_html`: 9 sections (Summary to Internal references), 17 table rows, 12 images, 6
  boxes, all checked. No STALE mark.
- The link to `review-comments.md` names the head; the blob there (`e9a50b49`) equals
  `git rev-parse HEAD:docs/user/review-comments.md`.
- Test plan: tests fail on the previous code (claim 6); requirements (claim 12); one changelog bullet
  under Unreleased (`git diff origin/main..HEAD -- CHANGELOG.md`); preflight (claim 11); CI (claim
  10). Review: log notes "r6 inspector approved at fa2f8c4168745c04e6b933351218d60282d16123" (`git
  diff fa2f8c4 41ddfae0 -- src test` empty) and "move 41ddfae..8f7f7f1 (conflict) inspector approved
  at 8f7f7f133026f2401a60058add66fb4c09a641b6".
- Autonomous decisions: after raw HTML and a blank line, a moved thread on the tag alone in a note
  shows a badge and the page grows by 15.6 px (`V/head-8f7/places.txt`, `note-raw-blank-alone`).
- No `issue:` line in the request; no archive path or `delivery.md` in the diff.
- The 12 images: downloaded, byte-identical (sha256) to the before and after PNGs of `V/evidence/`
  (carried from 41ddfae0: captured then, before = 3701e616, code patch unchanged), and each opened
  again: they show what their row says; no username and no home folder.

## Cannot be shown

A real VS Code webview; GitHub's own rendering of the Markdown markers.

## Left for the follow-up documentation change (not claims of the PR)

- `docs/user/review-comments.md` lines 131-134 (and the matching REVIEW-226 text) say a passage that
  starts right after a footnote definition and a blank line shows a badge. With a one-token
  definition (`[^1]: note`) it is highlighted exactly, at head and base (`V/cases-after-fn.js`).
  The limit is overstated, not hidden.

## Description pass after the wording changes (claim 14)

Judged SHA 8f7f7f133026f2401a60058add66fb4c09a641b6; only the posted description of PR 675.

- Head: `git rev-parse HEAD` in the worktree and `gh pr view 675 --json headRefOid` -> `8f7f7f13`;
  `git status --short` empty; the PR is a draft on `main`, `MERGEABLE`, title unchanged.
- Posted body = `work/pr-body.md` (`git diff --no-index --ignore-space-at-eol` -> one trailing blank
  line added by the fetch only).
- Against the body judged in claim 13 (GitHub's `userContentEdits`, edit of 20:43:36Z;
  `work/scratch/body-judged.md`, `body-posted.md`), `git diff --no-index --word-diff` -> three
  changes, the three Wording lines of the previous pass, nothing else:
  1. Deliverables, `$$` row: adds "or in a tab item (display math in a tab item widens to the tab
     set, as before)". Proof: claim 5, `V/cases-tabmath.js` (head and base).
  2. Known gaps bullet 3: adds "outside a note or an alert". Proof:
     `node --import <worktree>/scripts/register-myst-patches.mjs V/probe-copy-alert.js <worktree> out`
     -> `heading-item-top: off="- ## Title" on="- ## Title"`; `heading-item-note` and
     `heading-item-alert-{note,tip,important,warning,caution}`: `off="words" on="- words"` (no
     heading copied).
  3. Test plan, Review: adds "at `fa2f8c4`". Proof: `log CR-586` "r6 inspector approved at
     fa2f8c4168745c04e6b933351218d60282d16123".
- GitHub's `body_html`: 9 sections (Summary to Internal references), 2 tables, 17 rows, 12 images
  served, 6 boxes all checked, no fold, no STALE mark, no unrendered table row.
- The 12 image attachments are the ones of claim 13 (no URL in the word diff): the look is carried
  from 8f7f7f1: same immutable attachments, already opened at this head.
- `gh pr checks 675`: checks, report, security, static, static-windows, viewer-graph, visual,
  visual-2, visual-3, visual-4, visual-scope pass; the others skipping.

VERIFIED
