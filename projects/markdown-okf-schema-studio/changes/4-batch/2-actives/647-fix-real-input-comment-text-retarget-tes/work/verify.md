# verify CR-647: VERIFIED
Head: 951cbe42f6cc329fe24a9aab59492fb82fd8850f
open: none
Known gap (not the CR's): local unit step hangs, CI judges.

## Claims (judged at 951cbe42)
- Diff limited to test/integration/realInput/codeRetarget.ts (10 ins, 3 del): `git diff origin/main --stat`; no @tests_req line in the diff (`git diff origin/main | grep tests_req` empty).
- Fix adds the frame offset (grip page box minus grip frame box) to the range target: read in the diff.
- Heavy run 50442716517 job `integration (2)` (id 155642566340, head_sha 951cbe42) conclusion success; its log: `passed: real-input/comment-text-retarget (1975 ms)` (gh api jobs/155642566340/logs). Other integration jobs success; run still in progress overall (gallery).
- PR checks at head green: checks, embed, security, static, static-windows, viewer-graph, visual-scope (`gh pr checks 753`).
- Coder notes work/coder/r1.md: red timeout "highlight to follow the pointer" then green; requirements-lint exit 0.
