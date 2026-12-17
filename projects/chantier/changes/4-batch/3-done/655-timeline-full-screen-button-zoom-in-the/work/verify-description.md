# Description pass CR-655: VERIFIED
Head: fd3abc200147c71d56ee6d6f46c36e820947babe
Posted text read with `gh pr view 693 -R gsemet/chantier --json body` at head fd3abc2 (headRefOid matches).
- Renders: sections, fold, six images resolve (HTTP 200); sha256 of each downloaded image equals the evidence file opened in the full pass (gantt-1400x860-dfcd170/fd3abc2, gantt-1400x600-scrolled-120-dfcd170/fd3abc2, timeline-fullpage-1400x860/375x812-fd3abc2): captions, before dfcd170 and after fd3abc2, match; look passed then (no username or home folder).
- Against the diff (26 files): full page, browser full screen, z=, arrow origins, four labels plus the pill tooltip in en and fr (en-batch.js, fr-batch.js: 5 keys), DESIGN.md: all present, none missing.
- Facts: claims 1-6 proven in verify.md at fd3abc2 or carried from f6e2f36 with reason; Review line matches Driver notes (r2 approved at f6e2f36; r3 approved, committed as fd3abc2); Verified at fd3abc2 box matches verdict VERIFIED at that head.
- CI box left unchecked: forge checks at read: ubuntu check, scenario, eval-dry-run ubuntu and Windows pass; macOS and Windows check pending. Honest.
- No UNVERIFIED claim left out of the body that blocks (CI and long gate are the Driver's).
Wording: Test plan: "Local gates at `fd3abc2`: `just check-changed origin/main`: pass" -> "Local gates before the commit that became `fd3abc2`: ..." (the Driver's note "r3 coder done, gate pass" carries no SHA)
Wording: Autonomous decisions: "as the specification wrote it" -> "as first planned"
Wording: Known gaps: "as decided" -> "by design"
Wording: Test plan: "CI green at `<sha7>`" -> "CI green at `fd3abc2`" once the checks pass (a placeholder is left)
