# Verify CR-612 at the pushed head

Head: 8e9ea3344291d7e73866489191ca70b06264d40e

PR #711 (draft). The posted body is still the old one; judged here: `work/pr-body.md`, the body to post (as the brief says).

## Round 6 fix: the licence notice (judged at 8e9ea334)

- `git diff e2a7c28..HEAD --stat`: 2 files, `THIRD-PARTY-NOTICES.md` and `src/core/frontmatter/jsonSchema/metaSchema2020.ts`; the diff is the notice text and the header comment only (no code line).
- Upstream text: `gh api repos/json-schema-org/json-schema-spec/contents/LICENSE?ref=51326f80900357fe3069beb4f5f575db24c1b9a7`, saved in `work/scratch/up/LICENSE`; the BSD half is lines 1 to the `---` line (28 lines), the rest is the Academic Free License 3.0.
- The BSD block of `THIRD-PARTY-NOTICES.md` (from `Copyright (c) 2022 JSON Schema` to the closing fence) against the upstream BSD half: `diff` empty, IDENTICAL (28 lines each; evidence/r7-bsd-up.n, r7-bsd-notice.n).
- The BSD block of the comment in `metaSchema2020.ts` (the ` * ` prefix stripped) against the same: `diff` empty, IDENTICAL (evidence/r7-bsd-ts.n).
- Both intros now say "the BSD-3-Clause half of the dual licence" / "is dual (AFL or BSD-3-Clause); its BSD-3-Clause half is"; no "BSD 3-Clause License" title and no "All rights reserved." remain (the diff removes both). Earlier finding closed.

## Proven (judged at 8e9ea334 unless a SHA is shown)

- CI at the head: `gh pr checks 711` (run 49723536314): static, static-windows, security, embed, report, visual, visual-2, visual-3, visual-4, viewer-graph, visual-scope, checks all `pass`; integration, acceptance, perf, stress, release jobs `skipping` (heavy jobs do not run on the PR run).
- Heavy run 49710215476 at e2a7c28a (carried from e2a7c28: the only change since is the comment and notice text, see the diff above): embed scenario 3 "the properties are validated against the schema under the CSP" passes, not skipped (`pass 19 / fail 0 / skipped 0 / todo 0`, work/scratch/embed-49710215476.log); perf `all 2 KPIs within their maximums` (work/scratch/perf-49710215476.log); integration, acceptance, stress green.
- Local at 8e9ea334: `npm run compile` ok; `node scripts/node-test.mjs v "out/test/core/frontmatter/*.test.js" "out/test/build/*.test.js"`: tests 542, pass 542, fail 0 (parity, eval-free, embedPackageChecks, noAjvInBundles, holes, registry, patternGuard, okfFrontmatter, propertiesTable, fileLinks).
- `just requirements-lint`: exit 0 at 8e9ea334 (100 StRS diagrams parse); `requirements/tiers/log.md` has the 2026-12-16 CR-612 entry.
- Carried from e2a7c28 (diff since is notice text only): security tests tests 147 pass 147; cfworker MIT text equals upstream `LICENSE.md` word for word; `scripts/package-content-allowlist.txt` gains `extension/THIRD-PARTY-NOTICES.md`; `embed-package.mjs` reads the file and fails when missing; the eval allowlist has 5 entries (`node_modules/markdown-it/lib/ruler.mjs`, four `@shikijs/langs` grammars), none on the validation path; `ajv` is in `devDependencies` (package.json diff); `ALLOWED_PREFIXES` keeps only `./lazy/` (networkScan.ts diff); largest file of `jsonSchema/` is 495 lines (limit 800); CHANGELOG has a line naming PR #711.
- Parity fuzz at 5000 for 10 seeds: work/coder/r2.md (3, 4, 11, 15) and r3.md (5, 6, 8, 9, 13, 16 plus 3, 4, 11, 15, all pass); work/scratch/fuzz.log shows pass for the last seeds.
- Review box (`chantier log CR-612`): `r6 approved at e2a7c28a (uncommitted diff on top)`, `committed as 8e9ea334`; `r5 approved at 8e37e18c, committed as e2a7c28a`; `r3 approved at abe058dd`; `inspector approved at eab630ff; committed as 8e37e18c`. Matches the body's Review line.
- Pre-push notes: `before push at 8e9ea334: just check: pass (coder, same tree); just security-scan: pass`.
- Unit step of that `just check` (coder's run, same tree as 8e9ea334, written 05:59 local = 04:59Z, before the commit at 05:01Z): `out/reports/check/unit.log` ends `tests 6998, pass 6981, fail 0, skipped 17`.
- Long gate: none configured and none passed at this head (`chantier log`: `off=['no long gate passed at 8e9ea33']`); not run by me.

## The body to post (work/pr-body.md), judged against the diff at 8e9ea334

- Renders: sections, a mermaid flowchart, a `<details>` fold; no image. No `UNVERIFIED` and no `STALE` mark left. The three old UNVERIFIED claims are now either proved (embed under the policy and perf, by the heavy run at e2a7c28) or listed in Known gaps (sizes, screenshots, "fails on the previous code", corpus size).
- The Summary and Human decisions now say the interpreter derives from Ajv's MIT code and one helper from cfworker, as the diff shows (Ajv headers and notices); CoS decision A-6 in the log set it.
- Known gaps (no before/after screenshots, no sizes, no "message deliberately wrong" run, "fails on the previous code" not shown): each is declared in the body; the round 6 order (O-60) asked only for the notice fix and posting the body, no extra evidence. Not a gap left out.
- Decisions: own interpreter with parity to Ajv, `multipleOf` float division, own `THIRD-PARTY-NOTICES.md` in the VSIX, the one accepted difference (the console warning), the reference-resolution port with Ajv and json-schema-traverse notices: all in the body, none invented. Autonomous decisions (ALLOWED_PREFIXES, scan scope) match the diff.
- The body's file and behaviour claims match the diff (`ajv` to devDependencies, `ALLOWED_PREFIXES`, allowlist of 5, rendering test turned on, SwRS-FMSCHEMA/LIFE-215 changes, docs/embed/README).
- Internal references: CR, batch only in the Internal references section (grep: one hit, line 79).
- Issue line: the CR has no `issue:`; none expected.

## Wording

Wording: Test plan: "- [x] Local gates: `just check` passes at `8e9ea33`; `just security-scan` passes at `e2a7c28`; at `8e37e18`: `just check` (all steps pass; the unit step hung once under machine load and passed alone: 6981 pass, 0 fail); parity fuzz at 5000 for 10 seeds" -> "- [x] Local gates: `just check` and `just security-scan` pass at `8e9ea33` (unit step: 6981 pass, 0 fail, 17 skipped); at `8e37e18` the unit step hung once under machine load and passed alone; parity fuzz at 5000 for 10 seeds" (the 6981 figure is the log of the 8e9ea33 tree, not of 8e37e18)
Wording: Test plan: "- [ ] Verified at `<sha7>`" -> "- [x] Verified at `8e9ea33`" (after this verdict is VERIFIED)
Wording: Test plan: "- [ ] CI green at `<sha7>`" -> "- [x] CI green at `8e9ea33` (light jobs; heavy run 49710215476 green at `e2a7c28`, only notice text changed since)"
Wording: Summary: "Ajv builds each validator with `new Function`." -> "Ajv, the JSON Schema library the Studio used until now, builds each validator with `new Function`."
Wording: Impacts: "proved by the CI log of the embed rendering test, not by screenshots." -> "shown by the CI log of the embed rendering test, not by screenshots."

## Description pass on the posted body (judged at 8e9ea334, `gh pr view 711 --json body`)

- Head of the PR on the forge: 8e9ea3344291d7e73866489191ca70b06264d40e = worktree HEAD; light checks all SUCCESS (run 49723536314), heavy jobs SKIPPED (carried from e2a7c28, see above).
- The five earlier Wording lines are applied in the posted body (Summary Ajv sentence, Local gates, Verified, CI green boxes, Impacts "shown by"). Every claim and checked box has its proof above; no UNVERIFIED or STALE mark; Review box matches the log; Known gaps declared; renders (sections, mermaid, details fold, no image).
- Wording: Impacts: "before, the properties table showed the red row. shown by the CI log of the embed rendering test, not by screenshots." -> "before, the properties table showed the red row; shown by the CI log of the embed rendering test, not by screenshots." (a lowercase fragment after a full stop; same fault in work/pr-body.md line 33)

VERIFIED
