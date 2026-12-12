Head: 5377c0b09683c8223eb25ce909a58d453fc298f7

Probe: work/verifier/probe.py (reuses scripts/docs_screenshots.py: demo surface, Chromium, fixed clock), outputs work/verifier/probe-after.json and probe-before.json. Server and browser stopped by the script (taskkill of the board's tree); the base worktree is removed at the end.

1. Phone button exists at the end of .phonebar, 390px touch, 5377c0b: probe-after.json phone_en.phone_btn {visible:true, last_child_of_phonebar:true, bottom bar children 10 (same as base 10)}. PASS.
2. A tap switches the language and the label flips, 5377c0b: tap -> lang_attr fr, label "Francais"; second tap -> en, "English" (phone_after_tap_1/2). PASS.
3. 1280px: only the sidebar's button visible, 5377c0b: desktop.sidebar_btn.visible true, phone_btn.visible false. At 390px the sidebar's is hidden. PASS.
4. ?lang= still sets the language, 5377c0b: phone_query_fr lang_attr fr; the choice then holds on a reload with no query (phone_no_query_after_choice: fr). PASS.
5. Screenshots, both languages, before and after: evidence/ (see before-after.md). Look: no username or home folder. Captures PASS.
6. CI at head: gh pr checks 658: 8 jobs pass (5 check, 2 eval-dry-run, scenario ubuntu). Gate log first line: "gate CR-631 branch chantier/batch-35/cr-631-a-language-button-on-the-phone head 5377c0b09683c8223eb25ce909a58d453fc298f7", result pass.
7. Claim "names the other language" (PR Deliverables; spec): FAILED. At 5377c0b in English the phone button reads "English" and in French "Francais", i.e. the current language. Same on the base's sidebar button (probe-before.json desktop: lang en, "English"), so the behaviour is the desktop's own (words.js wordOf(nextLanguage(), 'lang.switch') reads the other file's value), but the PR text says otherwise. Fix the wording, or the label if the intent is the other language.
8. PR description screenshots: FAILED. The spec asks for phone screenshots in both languages in the PR; the body at 5377c0b carries no image and no `No screenshot: <reason>` line (gh pr view 658 body: 0 matches for png, attachments, No screenshot). Attach the four pairs' images (above) captioned 'before bcf51c1, after 5377c0b' in Deliverables.
9. PR "UNVERIFIED: the click itself" gap: now proved by items 1-2 on a touch emulation; remove or restate it as proved (the suite still checks structure only). Still not tried on a real phone.

Wording: Known gaps: "**UNVERIFIED:** the click itself, until the Verifier proves it." -> "Proved by the Verifier on a 390px touch emulation at 5377c0b; the suite checks structure only."
Wording: Test plan: "- [ ] Review: approved at `<sha7>`" -> "- [x] Review: approved at `bcf51c1` (committed as `5377c0b`)"
Wording: Test plan: "- [ ] Evidence: before at `<sha7>`, after at `<sha7>`" -> "- [x] Evidence: before at `bcf51c1`, after at `5377c0b`" (once the images are attached)
Wording: Test plan: "- [ ] CI green at `<sha7>`" -> "- [x] CI green at `5377c0b`"
Wording: Test plan: "- [ ] Local gates at `5377c0b`..." -> "- [x] Local gates at `5377c0b`..." (long gate pass in the log)

## Description pass at 5377c0b09683c8223eb25ce909a58d453fc298f7 (items 1-6 carried from the pass above, same SHA, code unchanged)

Command: gh pr view 658 --json headRefOid,body -> headRefOid 5377c0b09683c8223eb25ce909a58d453fc298f7.
7'. Label wording: body says "with the same label" as the desktop button and records "names the other language" under Autonomous decisions, matching probe-after.json (label "English" in en, "Francais" in fr, same as the desktop's). PASS.
8'. Screenshots: body holds 4 user-attachments images (grep -c on body: 4), each fetched with an authenticated GET: 200 image/png (unauthenticated GET of one: 200). sha256 of the 4 downloads equal the 4 files in verifier/evidence (before-en c3a1e3c0, after-en bdc894c9, before-fr 273e97f2, after-fr f52e2160), which passed the look (no username, no home folder). Captions "before bcf51c1, after 5377c0b" match. PASS.
9'. Stale UNVERIFIED gap: gone; Known gaps restates the click as proved on a 390px touch emulation at 5377c0b, not by the suite, and "not tried on a real phone". PASS.
10. Test plan boxes: tests (coder/r1.md, structure test); local gates: check-changed pass recorded in work/coder/r1.md, long gate pass at 5377c0b (gate log 20261212-090628.log, driver gate event); evidence: before-after.md; review: Driver notes "r1 approved at bcf51c12, committed as 5377c0b0"; CI: 8 jobs pass noted; Verified box unchecked. PASS.
Wording: Test plan: "Local gates at `5377c0b`: `just check-changed origin/main` pass" -> "Local gates: `just check-changed origin/main` pass (run on the same content before its commit); long gate `just scenario` pass at `5377c0b`"

VERIFIED
