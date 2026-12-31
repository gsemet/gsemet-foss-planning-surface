# CR-754 description check: VERIFIED
Head: 2dd36a9c4a3dec2a001f70031e64c4fe413f94da
PR 919, title and body as posted on the forge. No build or test run.
open: none (3 wording items below)

## Posted text (judged at 2dd36a9)

Read with `gh pr view 919 --json title,body,headRefOid,isDraft`: head 2dd36a9, draft, base main. The body matches `work/pr-body.md` (copy: `work/scratch/pr-body.checked-1.md`, `diff`: same).

- Renders: headings, lists, check boxes; no fold, no image.
- Against the diff (`git diff origin/main...HEAD`, origin/main 9108e58b3): `package-lock.json` (the `node_modules/js-yaml` entry, 4.3.2 to 4.3.3) and one `CHANGELOG.md` line. Both are claimed, nothing else is delivered. `grep js-yaml package.json examples/embed-vite/package.json`: no line, so the dependency is transitive.
- Advisory (`gh api advisories/GHSA-2xrw-5p2q-h55j`): severity high, "js-yaml: Uncontrolled Resource Consumption".
- Audit failed before and passes now: `verify.md` section C1 (base root exit 1, head root and `examples/embed-vite` 0 vulnerabilities; `justfile` `audit` runs those two `npm audit`).
- Only the Copilot canvas plugin carries `js-yaml`, among the three shipped lists of `scripts/audit-shipped.mjs` (vsix, embed, canvas): `verify.md` section "Scope and claims" (earlier builds and bundle aliases; canvas not rebuilt).
- `just check` passed: `chantier log CR-754` `before first push at 2dd36a9: just check: pass`; `work/just-check.log` ends `check: passed`.
- Review box: log `r1 inspector approved at 9108e58b3` (diff uncommitted), then `phase=rebase head=2dd36a9`. `work/scratch/inspector-diff-1.patch` holds the same two hunks as the commit, same blob ids.
- CI green: `gh pr checks 919` read in this pass, at head 2dd36a9. Pass: `checks`, `embed`, `equality (1)` to `(4)`, `report`, `security`, `static`, `static-unit`, `static-windows`, `static-windows-unit`, `viewer-graph`, `visual` to `visual-4`, `visual-scope`. Skipped: `acceptance`, `gallery`, `integration`, `pages`, `perf`, `release`, `release-check`, `stress`, `tag-release`, `toc-loop`. This closes the "CI green" part that `verify.md` left UNVERIFIED while the jobs ran.
- Gaps, decisions, ticket: no `before-after.md`, no accepted failed claim, no agent decision to list beyond the specification, no `issue:` line.
- No `STALE` mark, no internal reference, no username or home folder in the text. Title is a Conventional Commit subject matching the diff.
- "Deliverables: None" is allowed by `.github/PULL_REQUEST_TEMPLATE.md` for a one-line fix: not flagged.

## Wording

Wording: Impacts: "No visual change." -> "No visual change: a lock-file update only."
Wording: Test plan: "- [ ] New or changed tests: none, a lock-file update; the existing audit step is the check that failed before" -> "- [x] New or changed tests: none, a lock-file update; the existing audit step is the check that failed before"
Wording: Test plan: "- [x] Local gates: `just check` passed; both `npm audit` runs report 0 vulnerabilities" -> "- [x] Local gates: `just check` passed and both `npm audit` runs report 0 vulnerabilities, at 2dd36a9"
