# CR-653 description pass
Head: 14874272c4d9162e7c1603f2e6b362af49a29403
Body read from the forge (gh pr view 688 --json body) at head 14874272; it equals work/pr-body.md plus five images after the fold (the image block is not in pr-body.md, as posted).

## Checked, OK at 14874272
- Renders: sections, details fold closed with `</details>`, five image links after it. The 5 asset URLs answer 403 to an anonymous curl (user-attachments need a session); resolve not provable here.
- Deliverables match the diff (20 files: batch-timeline.js, -top.js, -pick.js, pan-drag.js, pan.js option off by default, 5px DRAG, 0.42 opacity in DESIGN.md/css, hint in en/fr, docs/chantier-web.md and its png).
- Gates, CI, long gate, review (log: "r2 approved at 8478b203, committed as 14874272"), Verified at 14874272: recorded in verify.md and the log.
- Known gaps match verify.md UNVERIFIED (Firefox, WebKit, live board; 0 and 2 slot bands patched data).

## Failed
1. "Evidence: before at da98f24, after at 1487427" and "after at 1487427" in Summary: work/verifier/evidence/before-after.md says After = 8478b203d582204e8e59bd78913b531eede04c1c, and the after PNGs date 05:41 local, before the 14874272 commit (05:59 local). The head moved past the images' proof (verify.md says only two-selected was retaken, which the file dates and before-after.md do not show). Fix: retake the three after images at 14874272 and update before-after.md, or say "after at 8478b20" in the body and its Test plan box.
2. Test plan box "New or changed tests (they fail on the previous code)" is checked with no recorded proof in verify.md, the gates or the notes (no run of the new tests on the base).

## Wording
- Wording: Summary: "after at `1487427`" -> "after at `8478b20`" (only if images are not retaken)
