# CR-649 description pass (PR 681 at daadf41df99bc1901b2f1bfe8b57239303037248)

Verdict: NOT VERIFIED (one unproven stated fact)

Body read from `gh pr view 681 --json body` at head daadf41df99bc1901b2f1bfe8b57239303037248.

## Passes
- Renders: sections, fold (`<details>`), six images with https URLs; Internal references holds CR-649, batch-36 only.
- Diff match: files named under Changes exist in `git diff --stat origin/main...HEAD` (cr_times.py, history.py, batch_times.py, status_steps.py, state.py, times.py, api/*, the js files, docs, DESIGN.md). Known gaps match verify.md "Not shown" and the second-pass note.
- Test plan boxes: gate scenario pass at daadf41 (log 20261217-004223.log), CI 8 jobs (gh pr view statusCheckRollup length 8, per brief all pass), Verified at daadf41 (verdict log 2026-12-17T00:16:21Z), Review: `r3 approved at 5a5d76b6, committed as daadf41d` in `log CR-649`.
- Images (the six, opened as images from verifier/evidence, the files the Driver attached): none shows a user name or home folder (the only name is the project "chantier"); captions: before-b35 and before-live at f3b9b2b (base, matches `base=f3b9b2b8`); after-archive-b35, after-live, after-closed-with-times captioned 5a5d76b (captured 00:27 at 5a5d76b, per before-after.md; the delta daadf41 touches Gantt/Time cards/`bar()` only, so the Timeline images stay true); after2-closed-gantt-en captioned daadf41 (captured 01:15 after the delta, verify.md claim 2). Captions correct.

## Fails
- Impacts: "the lead's started/returned counts no longer inflated": no proof in verify.md, gates or evidence (verify.md carries only "running batch-36 lane heads (19, 0 duplicates)"; the lead's chip counts were never measured or judged). Prove it or remove the clause.

## Wording (not failing)
Wording: Test plan: "Review: approved at `daadf41` (committed as `daadf41`; the earlier rounds at `90de810`, `5a5d76b`)" -> "Review: approved at `5a5d76b` (committed as `daadf41`; the earlier round at `90de810`)"
Wording: Test plan: "(the first four pairs at `5a5d76b`, the labels fixed since)" -> "(the first five images at `5a5d76b`, the closed Gantt at `daadf41`, after the labels fix)"
