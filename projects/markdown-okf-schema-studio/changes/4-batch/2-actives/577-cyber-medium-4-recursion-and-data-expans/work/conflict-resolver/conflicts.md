# Conflicts, CR-577 rebase on origin/main (dc6771aa)

Commit a08da944 (later commits 3d45b56d, dec000d7 applied clean):
- test/security/trustReq.pageBuild.requirements.test.ts, 2 hunks (the file tail): origin/main added the
  helpers (ParsedNode, findNodes, buildFromMarkdown, buildFromPage, checkPolicyAndScripts) and two tests
  (TRUST-012#S6); this CR added the "20,000-deep svg fence ... context tag block" test. Choice: kept
  both; main's block unchanged, then the CR test after it, self-contained, with its @tests_req markers.
  Imports were not in conflict (main's `parse, serialize` import kept). No BOM.
- CHANGELOG.md, requirements/tiers/log.md: no conflict; checked: one blank line between entries, no
  duplicate heading, 2026-12-09 section holds CR-577, CR-570, CR-576; Unreleased holds the CR-577 line.

Fast gate: `npx tsc -p .` then `node scripts/node-test.mjs unit out/test/security/trustReq.pageBuild.requirements.test.js
out/test/core/render/chartData.test.js out/test/core/render/contextTagDepth.test.js out/test/security/svgSanitizer.test.js`
-> tests 48, pass 48, fail 0. (just check not run.)
