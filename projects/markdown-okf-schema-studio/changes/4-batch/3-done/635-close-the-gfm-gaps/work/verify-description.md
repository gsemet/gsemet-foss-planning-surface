# Description pass CR-635, PR #736: VERIFIED
Head: 8ec8f4e4c79284136573692aeffc4d1506c7d675
open: none

Judged: body read with `gh pr view 736 --json body` at head 8ec8f4e4 (headRefOid matches).

- Renders: sections, fold (Details), checklist; 7 images resolve (GET on each user-attachments URL: 200 image/png; HEAD gives 403, a GitHub artifact). Images: the 7 were opened and passed the look (verify.md C6, same files).
- Diff match: `git diff --stat origin/main HEAD` shows the scanner (bareAddresses.ts), disallowedHtml/htmlTagScan, myst-patches.mjs strikethrough patch, palette files, xmpp in navigation, resource-policy, vscodeHost, linkNavigation, cellInlineMarkdown; `menuOnly` has no match in src; CHANGELOG.md two lines under Unreleased; docs/cfm/0.1/index.md, deviations.json (657 still listed), docs/user, skill; no sanitizer file touched. Nothing claimed is missing, nothing delivered is unmentioned.
- Facts with proof: links, tildes, nine tags, palette, icons: verify.md C1-C4 (carried C1-C4, C6 from b1b1b899, interdiff has no src change). S7 reword: verify.md C5 at 8ec8f4e4 (1 to 9 ms scan, render 0.5 to 2.7 s). Ctrl+E: heavy run 50146179886 integration (2). CI green at 8ec8f4e: verify.md header. Verified box: verdict VERIFIED recorded. Review box: notes "r5 approved at 51495a1c, committed as 8ec8f4e4".
- Gaps: no UNVERIFIED claim, no STALE mark; Known gaps match the real ones (MyST citation rule; task list `<p>`).
- Decisions: the S7 reword and example 657 match the Driver notes (A-35, round 5); no ticket line needed.

Wording: Summary: "Screenshots, taken by the Verifier in the real preview and palette:" -> "Screenshots, taken in the real preview and palette:"
Wording: Test plan: "each changed assertion is explained in the pull request thread" -> keep only if the thread has the explanations (not checked here)
