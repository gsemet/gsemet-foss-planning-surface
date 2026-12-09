# CR-575 verification
Head: df0c08f6cd6516dca303152bdcadf642d25a4511

Evidence is the real-window runs of the heavy CI (workflow_dispatch run 48316804200, headSha df0c08f6; the pull_request run is green too), plus local runs and a read of the diff. Not run by me: the real-window tests (they ran in CI at this head).

1. Split makes the pair (Split right, down, Open With beside / vscode.open beside, Open to the Side; text left/top; text split, split while pair exists, other-doc Studio beside make none). @df0c08f
   `gh run view 48316804200 --json conclusion,headSha`: success, df0c08f6. Jobs integration (1..3), acceptance, perf, stress, visual: success.
   integration (1) log: `STEP start/done: source-studio-pair (39028 ms)`; test/integration/sourceStudioPair.test.ts lines 171-262 and 263-444 cover these cases (read).
   Real input: `PASS source-studio-pair snapshot: 02-after-split ["text:source.md","studio:source.md"]`, `03-scrolled-together`.
2. Following: Studio-pane link, Explorer click (real mouse), Back, navigateBack, vscode.open from either pane, tab kind preview/kept, third-group link, .txt/.json ignored. @df0c08f
   Real input: `04-after-link-click ["text:other.md","studio:other.md"]`, `05-after-explorer-click ["text:third.md","studio:third.md"]`. Integration test cases for kind (l.269-287), third group (l.289), Back/navigateBack (l.306), non-Markdown (l.188). All inside a green step.
3. Anchor off/on, button enabled, setting not flipped, relink, dirty docs kept, Open as Text / Open in Studio, end of pair. @df0c08f
   Test lines 195, 323-383, 385-434 (read); step green in CI. Page tooltips src/page/features/anchorMode.ts:62-66 match spec text.
4. Restore after reload; unlinked and no-pair cases. @df0c08f
   integration (3) log: `01-pair-before-reload`, `02-pair-after-reload ["text:pair-a.md","studio:pair-a.md"]`, `03-following-after-reload`, `04-unlinked-after-reload`, `05-no-pair-after-reload`. Record key `markdownOkfSchemaStudio.sourceStudioPair` (src/core/navigation/sourceStudioPair.ts:14), as in spec section 5.
5. No command, menu or setting added; description updated; settings generated. @df0c08f
   `node --test out/test/core/navigation/sourceStudioPair.test.js out/test/host/sourceStudioPair.test.js out/test/security/package-contract.test.js out/test/page/toolbarReq.runtime.requirements.test.js` after `npm run compile`: tests 38, pass 38, fail 0 (incl. "the source/Studio pair adds no command, no menu and no setting").
   `just generate-settings`: "package.json is up to date (21 settings)"; git status clean after. package.json diff vs base: only the markdownDescription line.
6. Requirements and log. @df0c08f
   `just requirements-lint`: "1265 requirements, 0 errors, 41 warnings", "requirements-log: passed". log.md has the CR-575 entry (l.5) before CR-570 (l.14), CR-573 (l.21), no blank-line/duplicate-heading problem seen.
7. PR body claims (work/pr-body.md). @df0c08f
   Deliverables, Changes (files exist in diff: src/core/navigation/sourceStudioPair.ts, src/host-vscode/sourceStudioPair.ts, studioAsText.ts, studioTabs.ts, anchorMode.ts), release-notes line identical to spec section 9 wording, known gap declared. `gh pr checks 657`: static, static-windows, security, visual 1-4, viewer-graph, report pass; heavy jobs skipped in the pull_request run, success in the heavy run.
   CHANGELOG.md line 12 names `CR-575 source-studio-split, PR #657`.
8. Before first push: `before first push at 4111ede7: just check: pass` (facts note, cited, not re-run).
UNVERIFIED: the declared gap (two openings under ~1 s apart) was not exercised; accepted by the brief. Screenshots not inspected (none captured by me).

## Description pass (PR 657 body, judged at df0c08f6cd6516dca303152bdcadf642d25a4511)
- `gh pr view 657 --json headRefOid,body`: headRefOid df0c08f6cd6516dca303152bdcadf642d25a4511; body has Summary, Deliverables, Changes, Impacts, Blast radius, Test plan, Known gaps; no internal reference outside text, Known gaps carries the ~1 s race.
- Images: both URLs fetched (curl: 200 image/png); sha256 of the posted files equals split-before.png and split-after.png in work/verifier/evidence/ (same bytes). Opened both: before shows two Studio views of deploy-guide.md side by side (matches its caption); after shows raw Markdown left, Studio right, orange link (anchor) button on (matches its caption). No username or home folder visible in either (title bar reads deploy-guide.md - docs-demo).
- Review box: checked "approved at 4111ede7", log shows an approved pass there (carried in earlier pass, code unchanged).
- Wording: none.

VERIFIED
