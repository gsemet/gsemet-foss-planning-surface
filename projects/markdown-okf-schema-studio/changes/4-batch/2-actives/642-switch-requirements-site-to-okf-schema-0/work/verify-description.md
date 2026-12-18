# Description pass CR-642 (PR 747)

Result: NOT VERIFIED (one gap left out of the description)
Head: 651829ea02989d22dda69acbd8729d8075b498ad
Judged: the body read with `gh pr view 747 -R gsemet/markdown-okf-schema-studio --json body,title,headRefOid,isDraft` (headRefOid = the head above, draft), against `.agents/guidelines/pull-request.guidelines.md`, `verify.md` (full pass at the same head), `git diff origin/main...HEAD`, `chantier log CR-642`. Images not opened (earlier pass); the six raw URLs of the body answer `200 image/png` (curl, one per image).

## Failed

F1. Known gaps leaves out scenarios that lost their marker and have no repo test (a gap left out; the stated list disagrees with `verify.md` C7).
- Body: "Some delivery scenarios lost their requirement marker without being declared above, so no test checks them now: DELIV-001 S4, S6 and S7 ... and DELIV-009 S4."
- `verify.md` C7 (head 651829ea): the scenarios that lost their marker and are not among the six declared gaps are 001 S4, S6, S7; 008 S2, S3; 009 S3, S4; 010 S1; 014 S2 ("the new tests do not check them"; the Verifier checked 008 S2, S3, 009 S3, 010 S1 by hand with scripts that are not in the repository).
- Proof at the head: `git grep -n -E "(tests|implements)_req +SwRS-MDOKFSTUDIO-DELIV-(001|008|009|010|014)" HEAD -- test` lists only 001 S1 S3 S5, 008 S1, 009 S1 S5, 010 S2, 014 S1; no marker for 008 S2, 008 S3, 009 S3, 010 S1, 014 S2. The body names four of the nine; five are missing. The Test plan line "the scenarios that lost a marker are in Known gaps" is then also incomplete.
- Fix: add 008 S2 and S3, 009 S3, 010 S1 and 014 S2 to that bullet (with the note that okfreq draws them and the Verifier checked four by hand, if wanted).

## Checked and holding

- Renders: sections, `<details>` with blank lines around Markdown, one table of six images; Internal references is last; no empty or "None" section; no `STALE` mark.
- Facts against the diff at the head: playwright-core `1.66.0` (package.json, lock), three path strings built from pieces (`git show 651829ea`: lines 394, 420, 442), `requirements-chunks` run by `site-assemble`, `ci-gallery`, `ci-viewer-graph` and not by `requirements-report`, `requirements-report-json` removed (only `requirements/tiers/log.md` history names it), `test:viewer-graph` without the deleted map tests, `requires-python >=3.12`, `okf-schema[diagrams]>=0.20.0`, GFM-004 and GFM-012 `superseded_by` one path and `base.schema.yaml`, `requirementSchemas.test.ts` assertion, 13 SwRS markers moved, one log entry, `requirements/config.yml` scopes. Stated figures match `verify.md`: 748 pages each, 36 of 36 browser checks, 0.25 to 9.13 percent, 43 warnings, `okfreq-history`, the manifest message.
- Gaps: the `**UNVERIFIED:**` gallery claim is in; the six declared scenario gaps match `verify.md`; the Verification notes gap is in. Decisions: Human decisions match `02-answers.md` (1, 2, 3, 8); Autonomous decisions cover the migration of two SwRS, the chunks folder, the removed recipe, the diagram check copy, the dropped S4 marker.
- Review box: Driver notes "r4 approved at 00df816, committed as c159a210..12906bb0" and "rebased onto 4d98eed4 (clean): c159a210,12906bb0 -> 751a0c13,651829ea" back "approved at 651829e (carried from 12906bb)". Verified box: `verdict VERIFIED` at 651829ea in the log. CI box: static red once then green after one re-run, in the log. Local gates box: "before first push at 651829ea: just check: pass".
- No `issue:` line, no ticket needed. CHANGELOG: no user-facing change, no `CHANGELOG.md` change.

## Not failing, left to the owner or the Driver

- The spec asks for one line per SwRS (holds with its test, or does not hold) in the PR; the body lists only the gaps. Covered in part by F1's fix; a short "holds" line per SwRS would meet the spec.
- The spec's evidence 1 (`okfreq --version` and the PyPI install output) is not in the body; `verify.md` C2 holds the installed versions.
- Delivered but not mentioned, minor: `scripts/check-use-case-diagrams.mjs` (comment only), `test/site/perfPage.test.ts` (follows `perfPage.ts`), `SITE_FONTS` export of `test/site/siteTheme.ts`.

## Wording

Wording: Known gaps: "DELIV-001 S4, S6 and S7 (figures marked n/a, missing trace file, chain rows) and DELIV-009 S4." -> "DELIV-001 S4, S6 and S7 (figures marked n/a, missing trace file, chain rows), DELIV-008 S2 and S3, DELIV-009 S3 and S4, DELIV-010 S1 and DELIV-014 S2."
Wording: Deliverables: "`delivery` is `apart`" -> "`delivery` is marked `apart` (okfreq lists an apart scope last, outside the product scopes)"
Wording: Changes: "Requirement markers of the delivery SwRS 001, 007-014, 016-018 and 036" -> "Requirement markers of the 13 delivery software requirements (SwRS) 001, 007-014, 016-018 and 036"

Housekeeping: no server or background task started by this pass; no code edited.
