# verify-description CR-647: VERIFIED
Head: 951cbe42f6cc329fe24a9aab59492fb82fd8850f
open: none
Wording: 0

Judged at 951cbe42 on the PR text posted (gh pr view 753).
- Changes: diff is one file, test/integration/realInput/codeRetarget.ts, 10 ins 3 del (`git diff origin/main...HEAD --stat`): grip measured in frame, offset (page box minus frame box) added to the target. Matches.
- No src/ change, markers untouched: same diff.
- Red/green locally: work/coder notes (timeout "highlight to follow the pointer", then passed); requirements-update no change and lint exit 0: coder notes lines 9-10.
- History: `gh run list` on main: 6216f60f success, 7eb5b696 failure (integration (2) failed, run 50323857857), later pushes failed in integration (2) too (531ed6eb run 50396132186); 7fa2f0ca (drag feature) sits in 6216f60f..7eb5b696.
- CI: run 50442716517 head_sha 951cbe42, integration (2) success, all other jobs success except gallery still running, skipped release jobs; log line `passed: real-input/comment-text-retarget` (verify.md).
- Review box: `chantier log CR-647`: "r1 approved at 531ed6eb, committed as 951cbe42"; inspector approved. Matches.
- Known gap (unit hang) stated. Renders: sections and checkboxes fine; no images.
