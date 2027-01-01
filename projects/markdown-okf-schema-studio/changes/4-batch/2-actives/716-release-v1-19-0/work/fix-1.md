`just preflight` fails on a clean Windows checkout: out/site-cards/ reaches the VSIX

Steps: at 89db563276be, in a fresh worktree, `just dev`, then `just preflight`.
Expected: exit 0.
Actual: exit 1. `ci-static` passes and leaves out/site-cards/ (2 files; test/site/socialCard.ts writes there).
`ci-security` -> `security-scan` then packages the VSIX and fails:
  package content check: unexpected entry extension/out/site-cards/area-area.html
  package content check: unexpected entry extension/out/site-cards/areas-card.html
  package content check: 2 of 375 entries on no pattern of package-content-allowlist.txt
  FAILURE package: `npm run package` failed (exit status 1)
.vscodeignore excludes out/reports/** and out/site/** but not out/site-cards/. The PR's diff touches
neither .vscodeignore, the allow list nor test/site. CI does not show it: its security job is a separate
checkout. Whether the release workflow's VSIX is affected was not checked.

Logs: scratch/preflight-single-89db563.log, scratch/preflight-fresh-89db563.log, scratch/dev-fresh-89db563.log
