# CR-620 verification

Head: 6e9fbcd4046efadbe4d758e2b5e20f3280c4ac58

Judged at 6e9fbcd (PR #713 head). Previous judgment: verify-a194f7b.md. Logs in `work/verifier/evidence/r4/`.

## Passed

1. Earlier claims, re-run at 6e9fbcd (traces: `okfreq trace requirements --json` in a clean worktree at ea868515 and at the head): `scripts/requirements_renumber.py --check base-trace head-trace requirements/id-mapping-2026-12.csv --base-ref ea868515` -> "665 in force at the base, 671 at the head, 6 part(s) of splits; marker lines 9536 / 9556; 1976 files, 13418 occurrences, 52 hand change(s) matched; requirements renumber check: passed".
2. `scripts/check_requirement_wording.py requirements`: rc 0, "671 requirements checked, 683 warnings (advisory)" (as the PR body); no warning on StRS-MDOKFSTUDIO-MDEXT-001 (grep: none). `pytest test/build/test_requirements_renumber.py test/build/test_check_requirement_wording.py`: 24 passed. `just requirements-lint` ran to its last step ("use case diagrams: 102 StRS checked, all parse"); `okfreq validate requirements`: "671 requirements, 0 errors, 41 warnings" (the reworded StRS frontmatter parses).
3. CI: `gh pr checks 713` at 6e9fbcd: checks, static, static-windows, security, embed, viewer-graph, visual 1-4, visual-scope, report pass; heavy jobs skipping by design.
4. Failure B fixed: PR body read with `gh pr view 713 --json body`: "1,337 requirement files (672 retired, 665 in force)" (matches 672 + 665); "ids ... 671 in-force"; MDEXT-001 described as reworded, approved, re-approval before merge, and the GFM-002 split parts named. Fits the diff (6 requirements files in 6e9fbcd).
5. StRS-MDEXT-001 text (title "The Studio's own Markdown additions render safely", legacy bold marker + coloured span), its index line, the link titles in SwRS-MDEXT-001 and -004 (derived ones, which cover exactly those two), the mapping open point and the log.md entry agree with each other and with the scopes table of project.guidelines.md line 191. No file still quotes the old title "GitHub extensions render as on GitHub, safely" (grep over requirements, .agents, docs, test/site: none).

## Failed

A (not fully fixed). The old scope wording survives in `test/site/requirementsViewer/scopes.ts` line 19: `{ id: "markdown-extensions", ... holds: "GitHub extensions to the GFM specification: alerts, footnotes, the raw HTML subset and task markers outside list items." }`. Its own comment says it is "the 'holds' sentence of the guideline table"; the guideline table (project.guidelines.md line 191) says "The Studio's own Markdown syntax inventions (radio lists, colour spans, legacy bold alert markers, checkboxes outside list items, ...)", and `gfm` holds alerts and footnotes. The requirements site would show the old, now false, scope description (alerts/footnotes under markdown-extensions). The existing scope test compares ids only, so it did not catch it. Fix: reword that `holds` string to the guideline's sentence (and the glossary or any other copy: grep "alerts, footnotes" found none other).
Minor, same cause: `scripts/requirements_renumber.py` line 635 still generates the old open point text ("StRS-MDEXT-001 still words the whole scope (alerts, footnotes, coloured spans)") which no longer matches the mapping file edited by hand.

## UNVERIFIED

- Long gate / `just check` / `just preflight` at 6e9fbcd: not run by me; the PR body's "Local gates at cbbb791" is the Driver's note and the head moved (requirements-only commit, CI green).
- Known gap, not a failure: log.md line 15 still names the wording of StRS-MDOKFSTUDIO-MDEXT-001 among open points for the owner.

Wording: Test plan: "- [ ] CI green" -> "- [x] CI green" (all jobs pass at 6e9fbcd; still unchecked, third Wording of the previous round not done)
Wording: Summary and Deliverables counts: done (1,337 = 672 + 665); Deliverables `gfm` pure line: done (true once the scopes.ts sentence is fixed)
Wording: 1 open, in verify.md

NOT VERIFIED
