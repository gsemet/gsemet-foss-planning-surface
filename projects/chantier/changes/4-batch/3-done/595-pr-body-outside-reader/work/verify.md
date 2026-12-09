Head: 6dabc84362f2469b3cb40b1813b5ea5e9205d9d3

Run in the worktree, `uv run --no-sync --project . chantier --project <surface>/projects/chantier help <topic> --batch batch-34` (the printed topics are quoted below by section of the spec).

1. Section 1, card equals the approved prototype (judged 6dabc84).
   Command: diff of `references/pr-template.md` and `prototypes/pr-template.proposed.md` with CRs stripped.
   Output: one differing line, 75, the "Local gates at `<sha7>`" box comment. That comment is identical to `origin/main`'s (`git show origin/main:.../pr-template.md | grep 'Local gates'`, line 105), i.e. CR-588 landed first: the allowed difference. Branch is on top of origin/main (`merge-base --is-ancestor`).
   The card's Blocking line (line ~100): "Blocking: a false or unproven claim, a delivered change or a gap left out, a decision invented or dropped, a missing ticket, the Review box checked with no recorded pass. The rest is a fix you name, never blocking." It names a delivered change left out. "The rules" has 7 bullets; "Internal references is last, outside the fold" (rule 1 and audit 9); "no None, no empty section" (rule 2).

2. Section 2, printed `help verifier-description` (judged 6dabc84).
   Printed: "`NOT VERIFIED` when: it does not render (line breaks, sections, the fold, images that resolve; an empty section left out is no fault); it differs from the diff at the pushed head: a claimed change missing, a delivered one unmentioned; a claim stated as fact has no proof ..., a checked box with no recorded proof, a `STALE` mark left, a proof the head moved past; a gap is left out (bullet or section missing): an `**UNVERIFIED:**` claim, a pair `before-after.md` says was not captured, a failed claim accepted rather than fixed; a decision is invented or dropped, or a ticket of an `issue:` line is missing; the Review box is checked ... with no Driver's note of an approved pass at its SHA ...; an image fails the look, or a project rule refuses the PR for the fault."
   "Every other fault leaves the verdict: an internal reference outside Internal references ..., a chantier role as the doer, an undefined term, a badly worded bullet; an unchecked box whose proof is recorded, a recorded proof with no SHA shown, a carried proof with no earlier SHA or reason; an empty or "None" section, a missing ticket verb. Write each ... as `Wording: <section>: "<as posted>" -> "<replacement>"` (`title` ...; empty left adds, empty right removes; a SHA comes from the record), and reply one more line `Wording: <count>, in <file>`."
   Result: wording and proof-form faults are no cause of refusal; non-rendering and a delivered change left out still refuse. The role-name line and the pointer to "The rules" bullets are gone.

3. Section 3, printed `help closing` (judged 6dabc84).
   Step 1: "... the pre-post audit, the `Wording:` lines of the full pass applied, the post". Step 2: "(`VERIFIED` with `Wording:` lines: apply them, post again and go on, no new pass; `NOT VERIFIED` is fixed in the description, those lines included, then a new short `verifier` start ...): `closing: description pass VERIFIED at <sha7>`" (exact note text kept). Last paragraph: "... except, after a carried verdict, the edit that only changes SHA marks ..., and the edit that only applies the `Wording:` lines of that pass."

4. Section 4, printed `help inspector-audit` and `help cr-rounds` (judged 6dabc84).
   inspector-audit: "A missing file is `blocking`; a failed item is `blocking` only as the card's "Blocking:" line (or the project's rule) says, any other is `minor`: `pr-body.md: <section>: <fault>; <words to change>`." Matrix and Carry bullets unchanged; no list of proof-form faults; no sentence or proof-form fault is a cause of refusal.
   cr-rounds: "A `minor` item on `pr-body.md` is applied by you to the file with no new `inspector` (its `APPROVE` is recorded first)." The blocking-on-pr-body.md rule is unchanged.

5. Section 5, printed `help cr-handback` (judged 6dabc84): "When the body's Known gaps lists a gap, the text ends with `gaps: ...`". `git diff origin/main -- docs/use-cases.md`: "Impacts and Test plan, folded in one collapsed "Details" block, and last, outside it, Internal references. A section with nothing to say is left out."

6. Section 6 size guard (judged 6dabc84). `pytest test_help_topics.py test_handback_text.py -q`: `63 passed in 65.37s`. Figures set: verifier-description=2000 (< 2004 ceiling), inspector-audit=1120 (< 1249), closing=2002, cr-rounds=2854. cr-handback 1891 unchanged in size.

7. Search of `references/` (judged 6dabc84) for text still asking "None" in a PR section or placing Internal references in the fold.
   `grep -rnE '"None"|None:|...'` on topics and cards: pr-template.md lines 15 and 93 say the opposite (no "None"); line 75 is the "Local gates" box value "None: the PR's CI is the pre-push gate" (a Test plan box value, allowed by the spec); verifier-description.md line 12 lists "None" as a wording fault; handback-refused.md:6 quotes the CLI refusal (`Known gaps is not "None"`), expected. Other "None" hits are unrelated prose (merge-under-grant, release-ship, ticket-summary, wake-status). `grep 'Internal references'`: concepts.md:43 (name only there), retake-notes.md:7 (Deliverables, Internal references: no fold), verifier-description.md, pr-template.md, docs/use-cases.md: none places it in the fold.

8. Gates (judged 6dabc84). Long gate log `20261209-102329.log` first line: `gate CR-595 branch chantier/batch-34/cr-595-the-pr-body-is-written-for-an-outside-re head 6dabc84362f2469b3cb40b1813b5ea5e9205d9d3`, last line `result: pass at 6dabc84362f2469b3cb40b1813b5ea5e9205d9d3`; `handoff 595` shows `[x] long gate passed`. `gh pr checks 605`: 8 checks, all pass (just check x5, eval-dry-run x2, scenario ubuntu). Pre-push `just check: pass` at 6dabc84 per handoff notes. Diff touches no CLI source and no agent file (8 files: cards, topics, docs/use-cases.md, test_help_topics.py).

9. Posted description pass (judged 6dabc84, PR #605 read with `gh pr view 605 --json body,headRefOid`: headRefOid 6dabc84362f2469b3cb40b1813b5ea5e9205d9d3), by `help verifier-description` of the worktree's build (`--project .`).
   Renders: sections, one fold (Details) with Internal references last outside it. Matches the 8-file diff (`git diff --stat origin/main`): template, 5 topics, use-cases, test figures, all listed. Proofs name 6dabc84 or carry 65d4fb7 (log note `r1 approved at 65d4fb71`); CI box matches `gh pr checks` 8 pass; Known gaps has the UNVERIFIED bullet; Human decisions present; no STALE; no image.
   Result: no blocking fault.

Wording: none.

VERIFIED
