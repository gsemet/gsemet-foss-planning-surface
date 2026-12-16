# Verify CR-612 at the pushed head

Head: e2a7c28a42ac9f410a4123c53838ebf3c2947ba5

## Proven (judged at e2a7c28a)

- CI at the head: `gh pr checks 711` shows static, static-windows, security, embed, visual x4, viewer-graph, visual-scope, checks, report all `pass` (run 49710200638); integration, acceptance, perf and stress skip on the PR run itself.
- Heavy run 49710215476, `headSha e2a7c28a42ac...`, conclusion success: integration (1-3), acceptance (trust-security), perf, stress (1-2), embed, visual x4, security, static, static-windows all success.
- Embed job log (`work/scratch/embed-49710215476.log`): line 1418 `embed-package: 933 inputs of the host bundle and 772 of the render worker scanned ... (5 listed in scripts/embed-eval-allowlist.json)`; `✔ scenario 3: the properties are validated against the schema under the CSP (4332ms)`, `✔ scenario 3: every engine draws once...`, `✔ scenario 13: with no CSP ... renders the same`; `pass 19 / fail 0 / skipped 0 / todo 0`. Scenario 3 executed and passed, not skipped.
- Perf job (`work/scratch/perf-49710215476.log` l.1702-1703): `perf KPI: all 2 KPIs within their maximums`, `ci-perf: passed`.
- Local unit run in the worktree at the head: `npm run compile` ok; `node scripts/node-test.mjs v "out/test/core/frontmatter/*.test.js" "out/test/build/*.test.js"`: tests 542, pass 542, fail 0 (includes schemaValidatorParity: corpus, repository schemas, seeded random; schemaInterpreterEvalFree; embedPackageChecks; noAjvInBundles; schemaValidator.holes; schemaRegistry; patternGuard; okfFrontmatter; propertiesTable; fileLinks).
- Security tests (`out/test/security/*.test.js`, includes builtPackage and networkScan): tests 147, pass 147, fail 0.
- `just requirements-lint`: exit 0 (main paths: 696 SwRS citations valid; 100 StRS diagrams parse). `requirements/tiers/log.md` has a 2026-12-16 CR-612 entry.
- Notices: root `THIRD-PARTY-NOTICES.md` exists; `scripts/package-content-allowlist.txt` gains `extension/THIRD-PARTY-NOTICES.md`; `embed-package.mjs` reads it and fails when missing (l.230). The cfworker MIT text equals `LICENSE.md` of cfworker/cfworker word for word (evidence/cf-up.txt vs cf-our.txt, diff = only the heading "MIT License"). The BSD text: see Wording/finding below.
- CHANGELOG line under Unreleased names PR #711.
- Review box: log has `r5 approved at 8e37e18c, committed as e2a7c28a`.
- Long gate: `chantier log` shows `ship ... off=['no long gate passed at e2a7c28']`; none passed at this head, not run by me (no gate configured per facts).

## Not proven / failed

1. The posted PR body is stale at the head. It still carries three `**UNVERIFIED:**` marks (embed before/after screenshots and the ci-embed run; sizes; ci-perf enforce on heavy CI) although the embed and perf runs are green; the Test plan has unchecked boxes ("New or changed tests", "Changelog ... PR number to add", "Local gates", "Verified at <sha7>", "CI green at <sha7>") and a placeholder `<sha7>`. Rule: UNVERIFIED claim left and stale statements => NOT VERIFIED.
2. Spec Evidence 7 (before/after properties table under the CSP in the PR) is absent: no screenshot captured by anyone (no before-after.md).
3. Spec Evidence 8 (sizes of the extension bundle and embed chunks before and after in the PR body): not measured; PR lists it as UNVERIFIED.
4. Spec "PR body shows one run where a message is deliberately wrong and the test fails": not in the PR body.
5. Spec Evidence 2/4 "on the previous code it fails": not shown by anyone; I did not run it (UNVERIFIED).
6. The PR body claim "a corpus of 957 schemas": I did not count it (UNVERIFIED).
7. Deviation from the spec text "No code is copied from Ajv": the interpreter is derived from Ajv 8.20.0 in 15 files (headers + notices present) and from cfworker only in `helpers.ts` (ucs2Length). The coder's r3 note says the spec line is wrong and the spec was not edited; the PR body Human decisions mentions only the reference resolution port, not the keyword code derived from Ajv. The PR "Changes"/Summary should state that the interpreter derives from Ajv's MIT code, not cfworker.

## Findings on the licence text (not a verdict reason by itself)

The BSD notice in `THIRD-PARTY-NOTICES.md` and in `metaSchema2020.ts` is called "the `LICENSE` file ... at commit 51326f8". The upstream file (fetched with `gh api`) has no "BSD 3-Clause License" title and no "All rights reserved." line, and also holds the Academic Free License 3.0 after a `---` (dual licence). Our text adds the title and "All rights reserved." and omits the AFL half. Otherwise the BSD body is identical (evidence/bsd-up-bsd.txt vs bsd-our-b.txt differ only by "All rights reserved."). Suggest saying "BSD-3-Clause half of the dual licence" and dropping the two added items.

## Wording

Wording: Test plan: "Verified at `<sha7>`" -> "Verified at `e2a7c28`" (after this verdict)
Wording: Test plan: "CI green at `<sha7>`" -> "CI green at `e2a7c28`"
Wording: Test plan: "- [ ] Changelog: one line under `## Unreleased`, PR number to add" -> "- [x] Changelog: one line under `## Unreleased`, naming PR #711"
Wording: Deliverables: "**UNVERIFIED:** before/after screenshots and the `just ci-embed` run are not yet attached." -> "the `just ci-embed` run passes at e2a7c28 (scenario 3 under the policy)", plus screenshots or the line removed
Wording: Known gaps: "**UNVERIFIED:** `just ci-perf enforce` ..." -> "`just ci-perf` passes on the heavy run 49710215476 at e2a7c28"
Wording: Internal references: "CR-612, batch 15 (stacked after ...)" -> keep; but "CR-613 ..." none. Title is fine.
Wording: Summary: "The frontmatter is now validated by the project's own interpreter" -> add "derived from the MIT code of Ajv and `@cfworker/json-schema`"

NOT VERIFIED
