# CR-545 verification, fifth pass (posted description only)

Head: 76bebdc4c5b70b842bd6a97f63ef2527152fa0b6

Description only. No product check, probe, build or link fetch was redone. The fourth pass's note is kept whole
in `work/verifier/r5/verify-pass4.md`; its claims are carried below.

Short names: W = this `work/` folder, R3 = `W/verifier/r3`, R4 = `W/verifier/r4`, R5 = `W/verifier/r5`.

## In short

- The body posted at 20:38:27Z claims nothing I found to be more than true.
- It holds no internal id outside "Internal references" and no Copilot, Co-Authored-By or "Generated with" line.
- No product claim changes.

## 1. State (76bebdc)

- `git -C <worktree> rev-parse HEAD` = `76bebdc4c5b70b842bd6a97f63ef2527152fa0b6`; `status --porcelain`: empty.
- `git ls-remote origin`: the branch at `76bebdc4...`, `main` at `a6e80842...`.
- `gh pr view 607 --json ...`: head `76bebdc4...`, `OPEN`, draft, `MERGEABLE` / `CLEAN`,
  `closingIssuesReferences: []`, checks only `SUCCESS` or `SKIPPED`.

## 2. The two edits (76bebdc)

`gh pr view 607 --json body --jq .body` saved as `R5/body-now.md`; GraphQL `userContentEdits` saved as
`R5/body-edits.json`; then `python -I R5/check_body.py W`. Output: `posted == work/pr-body.md: True`,
`posted == latest edit: True`. One edit since the fourth pass (previous 20:33:29Z, latest 20:38:27Z).

The diff from the fourth pass's body (`R4/body-now.md`) has two changes and no other:
- `- [ ] Verified` became ``- [x] Verified at `76bebdc` ``. True: the log (`$CHANTIER log CR-545`) holds
  `verdict result=VERIFIED head=76bebdc4...` at 20:37:24Z, and the head has not moved.
- "accepted this as an exception" became "accepted the forms named here as an exception". True: the forms the
  body names are those of `03-change-spec.md`, "Accepted exception" (an HTML comment or a `$$` block directly
  above; a definition over two lines directly above or after; an `{index}` directive directly after), which
  records O-127's "the named combinations". The acceptance no longer reads as covering the "other such
  neighbours". The fourth pass's point 1 under "For the record" is closed.

## 3. The posted body's rules (76bebdc)

Same script, on the posted body:
- CR, order, question, round, lease, batch, role and planning words or ids outside "Internal references":
  `0 hit(s)`. Inside it: `CR-545 comment-images; follow-up of CR-543 comments-in-file.`
- Copilot, Co-Authored-By, "Generated with", Claude, Anthropic, Assisted-by, robot sign: `0 hit(s)`.
- `STALE` / `UNVERIFIED`: one hit, "one stale allowance removed" (`.secrets.baseline`), not a mark.
- Local paths: 14 hits, all the `s:/` of `https://` addresses; no user name or home folder.

`gh pr view 607 --json commits`: the three commit messages hold no Copilot, Co-Authored-By or "Generated with"
line; each has `Assisted-by: Claude:Sonnet-5.5`. The title is `fix(vscode): keep an image or a URL whole in a
comment`.

Renders (`gh api repos/.../pulls/607 -H "Accept: application/vnd.github.html+json"`, `body_html`): 11 `h2`
sections, 1 `details`, 2 tables, 3 images, 7 of 7 boxes ticked, ``Verified at `76bebdc` `` shown.

## 4. Carried claims

All carried from 76bebdc: same head, and the diff of section 2 leaves their lines unchanged. Commands and
outputs are in `R5/verify-pass4.md` and `R4/verify-pass3.md`.

- The accepted exception covers the six failing forms the third pass found (`w-comment-above`, `w-math-above`,
  `w-linkdef-two-above`, `w-linkdef-title-after`, `w-footnote-two-after`, `c-index-after`: 14px, none on
  `main`). Accepted by the owner (O-127), not fixed.
- The wording in `docs/user/review-comments.md`, the skill's `references/examples.md` and the
  `SwRS-MDOKFSTUDIO-REVIEW-226` S2 row is wrong for those forms; accepted, left to a follow-up.
- The body's other claims ("no page, style or renderer file", "CI green", heavy run 47401718418 `success`,
  "Local gates" with `W/gates/preflight-76bebdc.log` first line `76bebdc4...`, "Review", Impacts, CHANGELOG
  line), the clip and picture links answering 200, and the look at the two pictures.
- The product claims judged in the earlier passes, including those carried from a37d67c (Deliverables, no other
  regression against `main`, image and `<img>` behaviour, Known gaps on the items sampled, tests failing on the
  old code, before and after pictures, performance).

## For the record (not counted as failures; carried from 76bebdc)

- Commit `7ffeb47e` and the round 8 entry of `requirements/tiers/log.md` repeat the over-wide "takes the whole
  block" sentence.
- The follow-up item does not name the harmless cases where the product is exact although the SwRS row says it
  widens.
- The body's pictures carry no SHA; the project's PR template and guideline ask for none.

## Refusals, slips and leftovers

- No CLI refusal and no write guard refusal.
- The Edit tool is not available in this session ("No such tool available: Edit"), so this note was written
  whole with Write, after the copy aside.
- Slip: one call chained `mkdir -p` and `cp -n` with `&&` (that copy).
- No background task and no process started. No commit, push, merge, tracker post, PR edit or cache clearing.
- New files: `R5/verify-pass4.md`, `R5/body-now.md`, `R5/body-edits.json`, `R5/check_body.py`.

VERIFIED
