# CR-545 verification, fourth pass (after order O-127)

Head: 76bebdc4c5b70b842bd6a97f63ef2527152fa0b6

Short pass. The head is unchanged since the third pass; since then the owner accepted its two failed items
(A-43 (a), order O-127) and the PR body was edited. No probe, build or measurement was redone and no sweep
was run. The third pass's note, with its NOT VERIFIED and all its commands, is kept whole in
`work/verifier/r4/verify-pass3.md`; its failed facts are repeated below.

`git -C <worktree> rev-parse HEAD` = `76bebdc4...`; `git status --porcelain` empty;
`git ls-remote origin` gives the branch at `76bebdc4...` and `main` at `a6e80842...`;
`git merge-base --is-ancestor origin/main HEAD` succeeds. `gh pr view 607`: draft, open, head `76bebdc4...`,
`MERGEABLE` / `CLEAN`, no closing issue reference.

Short names: W = this `work/` folder, R3 = `W/verifier/r3`, R4 = `W/verifier/r4`.

## In short

- The acceptance covers the six forms the third pass found. No other failing form is known to me.
- The posted body names the exception and says nothing I found to be false.
- No other claim fails. Three points of wording are listed under "For the record"; none changes the verdict.

## 1. The accepted exception covers what was found (76bebdc)

Third pass's failed claim S1, carried from 76bebdc: same head, not re-run. Read again from
`R3/results/pixels-fall-{head,base}.txt`; `grep -c pixelsSame=false` gives 6 on head and 0 on base
for these cases. All are in a note; the container grows 14.0px and what follows moves down 14.0px.

| Failing case (third pass) | Note height, source to written, head | Base `f2fb635` | Words in `03-change-spec.md`, "Accepted exception" |
|-|-|-|-|
| `w-comment-above`: `<!-- c -->` directly above | 145.4 to 159.4 | same | "an HTML comment ... directly above it" |
| `w-math-above`: `$$` block above | 159.0 to 173.0 | same | "a `$$` block is directly above it" |
| `w-linkdef-two-above`: `[l]:` + `b.md` above | 122.6 to 136.6 | same | "a definition over two lines is directly above or after it" |
| `w-linkdef-title-after`: `[l]: b.md` + `"title"` after | 122.6 to 136.6 | same | the same words |
| `w-footnote-two-after`: two-line footnote definition after | 126.2 to 140.2 | same | the same words |
| `c-index-after`: `:::{index}` after | 122.6 to 136.6 | same | "an `{index}` directive is directly after it" |

- The one other `pixelsSame=false` row of the third pass (`k-bracket`, words probe) is the same on head and
  base: not a regression.
- The acceptance's wording reaches a little past my pixel probes: it also names a footnote definition
  above, `[l]:` + `b.md` after, and every directive and alert. Those combinations rest on the same rule
  (**inferred**; `work/scratch/insp8b-probe.cjs` lists them, I found no saved output and did not run it).
  It accepts no form of another kind.
- The record: `$CHANTIER log CR-545` holds O-127 (2026-12-04T20:31:59Z) and "A-43 answered: (a)".
  The spec, `04-leftovers.md` ("Still worse than `main`, accepted by the owner") and
  `changes/1-inbox/own-line-img-closing-a-directive-adds-pr/intake/request.md` name the same combinations.
  The line references in the leftovers (docs 122, skill 253, rule about 297) were checked by search.

Third pass's second failed claim, now accepted: `docs/user/review-comments.md` (line 122), the skill's
`references/examples.md` (line 253) and the `SwRS-MDOKFSTUDIO-REVIEW-226` S2 row say that a passage ending
on an own-block `<img>` that ends a directive or alert takes the whole block; in the six forms it does not.
Confirmed in `git diff origin/main..HEAD` on those three files. The spec records this as accepted, to be
corrected later; the follow-up item says so.

## 2. The posted PR body (76bebdc)

`gh pr view 607 --json body` saved to `R4/body-now.md`; edit history from GraphQL `userContentEdits` saved
to `R4/body-edits.json`; diffed with `python -I`. Output: `posted == latest edit: True`,
`posted == work/pr-body.md: True`.

Changes since the body the third pass judged (edit of 18:48:47Z), complete:
- 19:08:26Z: "CI green" ticked; "an `{index}` directive directly after it" added; "The commits after
  `a37d67c` change no page, style or renderer file."
- 20:33:29Z: the acceptance sentences in the "Worse than `main`" bullet.

Each is true:
- Combinations named: the six above. The bullet is under "Known gaps", says "not fixed", 14px, preview,
  "The maintainer accepted this as an exception ... to merge as is" (O-127: "Merger telle quelle"), and
  names the user documentation, the writing skill and `SwRS-MDOKFSTUDIO-REVIEW-226` as saying what these
  forms do not do, left for a follow-up change (the inbox item exists).
- "No page, style or renderer file": `git diff --name-only a37d67c..HEAD` lists the clip folder, three
  documentation files, `requirements/tiers/log.md`, `src/core/comments/inFilePlacement.ts` and one test.
- "CI green": `statusCheckRollup` at the head has only SUCCESS and SKIPPED; `gh run view 47401718418`:
  `completed`, `success`, `headSha 76bebdc4...`.
- "Local gates": `W/gates/preflight-76bebdc.log`, first line `76bebdc4...`, `security-scan: passed for
  commit 76bebdc4...`, `ci-security: passed`, `exit 0` (static and security stages only on Windows).
- "Review": the log has `r8 body re-inspection approved at a37d67c...; r8 diff committed as 7ffeb47e ...
  and 76bebdc4`. The two later body edits are listed above.
- "Verified" is unticked.

Rules:
- Search of the body outside "Internal references" for CR, order, question, round, lease, batch and role
  ids and planning paths: none. Inside it: `CR-543`, `CR-545` only. `SwRS-MDOKFSTUDIO-REVIEW-226` is a
  requirement ID of the repository, which the project guideline's list of internal references does not name.
- Search for Copilot, Co-Authored-By, "Generated with", Claude, Assisted-by: none. The three commits
  (`gh pr view --json commits`) carry only `Assisted-by: Claude:Sonnet-5.5`.
- Renders (`body_html` from the forge): the sections as `h2`, one `details` block, two tables, three images.
- The GIF, MP4 and WebM links (pinned to `76bebdc`) answer 200 with 2582054, 978256 and 625679 bytes. The
  two pictures answer 200; their sha256 equal `W/verifier/evidence/before-white.png` and `after-white.png`,
  which I opened: a table with example words and an example.com address, no user name or path.
- Impacts holds a before and after; the CHANGELOG line names `PR #607` and `issue #604`.

## 3. No other claim fails (76bebdc)

Carried from 76bebdc (third pass, same head, unchanged files): the rest of the changed wording; the rule's
test, which fails with the rule disabled (29 pass; 28 pass and 1 fail); the clip under order O-115,
including "VSIX of this head" as **inferred** and its frames showing no user name or path; `just
requirements-lint` (0 errors); the follow-up of the body's other claims.

Carried from a37d67c (through the third pass, same reasons): Deliverables table and samples; no other
regression against `main` in placement, copied words or plain reader; image and `<img>` behaviour; Known
gaps and limits on the items sampled; tests failing on the old code; the before and after pictures;
performance (rule O-100: PASS).

## For the record (not counted as failures)

1. **The acceptance sentence's reach.** The bullet says "There may be other such neighbours." and then "The
   maintainer accepted this as an exception". O-127 accepted "the named combinations". "This" can be read as
   covering unnamed neighbours too, and `04-leftovers.md` puts "There may be other neighbours" under its
   "accepted by the owner" heading. No unnamed failing neighbour is known to me. A body edit such as "accepted
   the combinations named here" would remove the doubt without moving the head.
2. **The same over-wide sentence in two more places** than the acceptance names. Commit `7ffeb47e`: "takes
   the whole block again, so the space under the image stays as it was." `requirements/tiers/log.md`, round 8
   entry: an end there "goes after the whole top-level block again". Neither holds in the six forms. I read
   them as the accepted wording repeated in history records, not as a new failing form.
3. **The follow-up's wording scope.** The third pass also saw harmless cases where the product is exact
   although the SwRS row says it widens (HTML comment, `(tgt)=` or `+++` after the image; an image in a list
   or quote ending a note). No layout shift. The follow-up item does not name them.

Also: the body's pictures carry no SHA. The project's PR template and PR guideline, which rank above the
chantier template, ask for none; the pictures were judged as in the earlier passes.

## Refusals, slips and leftovers

- No CLI refusal and no write guard refusal.
- Slips against the shell rule: `cd` into the CR folder and the worktree, calls chained with `;`, `&&`,
  pipes and one loop. Nothing was written by them outside `work/verifier/r4/`.
- No background task and no process started. No commit, push, merge, tracker post or cache clearing.
- New files: `R4/verify-pass3.md`, `R4/body-now.md`, `R4/body-edits.json`.
- Left as they were: the worktree `verify-545-base`, `worktrees/r6-probe.mjs`, temp folders, the other
  worktrees.

VERIFIED
