# Description check, PR 731

NOT VERIFIED
Head: 854030fbc1194c6939e915103d09231225676f43
Failed: Known gaps: verify.md leaves UNVERIFIED a separate phone-size social card picture (evidence 7) and the heavy `gallery` build (evidence 8); the body names neither as UNVERIFIED (it only says the `gallery` job was still running in the last Test plan line).
open: add them to the UNVERIFIED bullet.

## Checked at 854030f (gh pr view 731 --json body; headRefOid 854030f)
- Renders: sections, details fold, mermaid, three images resolve (assets URLs). Body equals work/pr-body.md plus the three images.
- SwRS 038..041: StRS-DELIV-004 and files SwRS-MDOKFSTUDIO-DELIV-038..041 exist in the diff; DELIV-013 changed to nine links (read in the file). pass.
- Claims vs diff (git diff --stat origin/main...HEAD, 46 files): docs/cfm, test/site/cfm*.ts, cfmSpecExamples.test.ts, hostServer.ts, buildSite/siteHead/siteHeader, justfile, package.json, ci.yml comment, .vscodeignore, requirements, glossary, how-we-test, CONTRIBUTING, AGENTS.md all match. CHANGELOG.md line is in the diff and unmentioned (wording below).
- CI at 854030f: gh pr checks 731 green; heavy run 50045583231: all jobs success except `gallery` in progress; body says so. pass.
- Images (opened once each): cfm-top-wide.png, cfm-top-narrow.png, cfm-social-1200x630.png: no username, no home folder. pass.

Wording: Details/Changes: "`.vscodeignore`: the specification is not shipped in the extension." -> add a bullet "`CHANGELOG.md`: one line under Unreleased."
Wording: Known gaps: "- **UNVERIFIED:** the display on Ubuntu (fonts, Chromium), ..." -> add "the card at phone size as a separate picture, and the site build of the heavy `gallery` job (still running)".

## Pass 2 (failed items only) at 854030fbc1194c6939e915103d09231225676f43
Result: VERIFIED. Body read from `gh pr view 731 --json body`, headRefOid 854030f.
- Known gaps UNVERIFIED line now names the phone-size card picture (verify.md line 47) and the heavy `gallery` build (verify.md line 4; run 50045583231 `gallery` in_progress, others skipped/success): pass.
- CHANGELOG.md line: `git diff origin/main...HEAD -- CHANGELOG.md` has one added line; body Changes lists it: pass.
- Images unchanged (3 URLs same), passed earlier.
Wording: none
