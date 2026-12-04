# CR-579 verification of the posted PR description

Head: ee2b8a6c563b99c287e6773bacea609711e4fd1b

Description only (`work/verify.md`, VERIFIED at ee2b8a6, is unchanged). No trial and no gate run.
All claims judged at ee2b8a6. `<CR>` is the CR's folder.

## D1. Posted body, head and form (ee2b8a6)

- `gh pr view 576 --json title,body,headRefOid`: head ee2b8a6c; `git rev-parse HEAD` is the same.
- `gh pr view 576 --json body -q .body | diff --strip-trailing-cr - <CR>/work/pr-body.md`: one extra trailing empty line only.
- Body text read: sections in the template's order, one Details block, a blank line after `</summary>` and before `</details>`, nothing after; no image; no issue line; the CR's name only in Internal references. The rendered page was not opened.

## D2. Against the diff and the earlier judgment (ee2b8a6)

- `git diff <base>...HEAD`: `docs/proofs/t3code.md`, `t3code.json` (`start-driver` means lines only). Summary, Deliverables, table, diagram, Changes, Blast radius and Impacts agree with it and with verify.md C1, C2, C3, C5.
- Known gaps and Autonomous decisions agree with the proof page and `work/coder/r1.md`, `r2.md`.
- `head -n 3; tail -n 3 <CR>/work/just-check.log`: `3796 passed, 39 skipped in 174.22s`.
- `gh pr checks 576`: `just check` (ubuntu, macos, windows), `just eval-dry-run`, `just scenario` (ubuntu) all `pass`, run 47250662116.
- `chantier handoff CR-579`: `r2 approved at 71600ca..., committed as ee2b8a6...`; `[x] verdict VERIFIED`.

## D3. Human decisions: FAILED (ee2b8a6)

Command: `cat <CR>/02-answers.md`.

Output: "The items below without the owner's words are cautious defaults taken for the owner (their
standing word « Stop les questions »)." Items 2, 3 and 4 (light-start-Q2, Q3, Q4) carry no words of
the owner; only item 1 is marked "(owner)". The specification says the same: "light-start-Q1 (the
owner)", Q2 to Q4 unmarked.

The posted Human decisions lists as the owner's:
- "Every means is tried for real before it is written; only a proved one is applied. If none exists, ..." (Q2)
- "No setting of the user or of T3 Code is changed and none of the user's skills or tools is disabled." (Q3)
- "A Driver loses no ability." (Q4)

The template: Human decisions are those "the user took"; decisions taken without the user go in
Autonomous decisions. The owner reads this at merge time as choices they made. Fix: move these
three bullets to Autonomous decisions; keep the first bullet in Human decisions (Q1, with the
owner's rule of 2026-12-03 on precision). A body edit only; no new commit.

NOT VERIFIED
