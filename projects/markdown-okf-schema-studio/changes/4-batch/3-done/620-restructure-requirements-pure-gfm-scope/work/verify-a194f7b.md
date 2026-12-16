# CR-620 verification

Head: a194f7b37cdc3183ebc41e577e71a79938c6711d

All claims judged at a194f7b (the PR head, `gh pr view 713` headRefOid; draft). Logs in `work/verifier/evidence/`.

## Passed

1. Evidence 1 and 2, no loss and every citation rewritten, a194f7b. I generated `okfreq trace requirements --json` myself, at a detached worktree of ea868515 (base) and in the head worktree (both byte-identical to the coder's out/reports traces), then ran `.venv/Scripts/python.exe scripts/requirements_renumber.py --check base.json head.json requirements/id-mapping-2026-12.csv --base-ref ea868515`. Output (evidence/renumber-check.txt):
   `requirements: 665 in force at the base, 671 at the head, 6 part(s) of splits` / `marker lines compared: 9536 at the base, 9556 at the head` / `citations: 1976 files, 13418 occurrences compared, 52 hand change(s) matched` / `requirements renumber check: passed`. Note: `--base-ref ea868515` works as well as `HEAD~1`.
   Hand spot-check, 10 markers (fragment-less ones), read in their code: settingsRegistry.ts:226 PREVIEW-015 (line-numbers setting: right); highlight.ts:236-237 PREVIEW-015 + MYST-002 (per-line spans for numbers and directive lines: right); highlight.ts:148 MYST-002 (code directive options: right); codeBlockStyles.ts:37 MYST-002 (directive options styles) and :42 PREVIEW-015 (line numbers): right; admonition.ts:44-45 GFM-015 + MDEXT-001 (GitHub alert and legacy bold alert): right; sourceEdits.ts:57-58 EDIT-001 + MDEXT-003 (checkbox toggle): right; pageToHost.ts:294 EDIT-001 (previewCheckboxToggle): right; checkboxMarkers.ts:80-81 GFM-016 + MDEXT-002 (task markers in lists and outside): right; tests alertInsideColonContainer / alertLazyContinuation cite GFM-015#S10, #S9, #S7, #S1: right.
2. Evidence 2/4: `just requirements-lint` ran to its last step (use case diagrams, 102 StRS parse); `okfreq validate --check-links` shows only W2 broken-link warnings in fixture text of MYST-001 and REVIEW-046 (not errors). `pytest test/build/test_requirements_renumber.py test/build/test_check_requirement_wording.py`: 24 passed. `scripts/check_requirement_wording.py requirements`: rc 0, `671 requirements checked, 683 warnings (advisory)`: description-length 261, one-shall 154, title-length 197, implementation-detail 65, title-imperative 6 (sum 683). Grep of the warnings for the 12 split parts (StRS GFM-001, MYST-001, GFM-003, MDEXT-001; SwRS PREVIEW-015, MYST-002, GFM-015, MDEXT-001, GFM-016, MDEXT-002, EDIT-001, MDEXT-003): none. The guideline examples are StRS-MYST-001 and SwRS-MYST-002: no warning.
3. Evidence 5: `node --test out/test/site/requirementsViewer/scopes.test.js cards.test.js` after `tsc -p .`: "the site scope map, config.yml and the guideline table name the same 13 scopes" passes (8 pass, 0 fail). 
4. Evidence 8: `node --test out/test/site/requirementsViewer/*.test.js`: 80 tests, 79 pass, 0 fail, 1 skipped; "home lists the 12 product areas and shows delivery apart" passes; EXAMPLE_SWRS_ID = SwRS-MDOKFSTUDIO-EDIT-001 (the editing part of SwRS-GFM-021's split, mapping line 91). `gh pr checks 713`: run 49752501050 (headSha a194f7b, success): viewer-graph pass, static, static-windows, security, embed, visual 1-4, report pass; heavy jobs skipping by design.
5. Evidence 6, approvals: 17 StRS (16 old ids, GFM-002 split in two) with `req_lifecycle: approved` and `approved_at: '2026-12-16T12:00:00+01:00'`; the PR table maps 16 old ids to exactly these. Constitution exception (dated 2026-12-16, no CR number, 672 files, mapping link) agrees with log.md (672 files, 665 -> 671) and with project.guidelines.md "Identifiers" (line 235).
6. Evidence 7, the eight `relates_to` entries: GFM-016, EDIT-001, MDEXT-003 each list the two others (6) plus PREVIEW-015 <-> MYST-002 (2) = 8, read in the files.

## Failed

A. Evidence 4/6 (the split of StRS-GFM-002 and "gfm is pure / markdown-extensions holds the Studio's own syntax"): `requirements/tiers/strs/markdown-extensions/StRS-MDOKFSTUDIO-MDEXT-001.md` (approved) is titled "GitHub extensions render as on GitHub, safely" and its statement, user need, rationale and diagram cover GitHub alerts, footnotes, details, kbd, HTML tables ("as GitHub would") plus coloured spans, and say "These constructs are GitHub extensions to the GFM specification, which is why they live in the markdown-extensions scope". That contradicts the specification (section "What changes": the `markdown-extensions` part of StRS-GFM-002 is "the Studio's additions: coloured spans, legacy bold alert markers, checkboxes outside list items"), the Scopes table of project.guidelines.md (alerts and footnotes are `gfm`; `markdown-extensions` holds Studio inventions) and the PR body. Its derived SwRS are only MDEXT-001 (legacy bold) and MDEXT-004 (colour spans), while SwRS-GFM-015 (alerts) and GFM-014 (footnotes) derive from StRS-GFM-003, whose own statement names only bare URLs, strikethrough and pipe tables. The coder noted it as an open point (r2.md), it was not fixed. This is an approved StRS the owner is asked to re-approve with a wrong meaning.
B. PR body vs the head: "`markdown-extensions`: StRS-MDEXT-001 (legacy bold markers as admonitions, checkboxes outside list items)" is false (see A: the file covers GitHub alerts, footnotes, raw HTML, coloured spans). Also "1,336 requirement files (672 retired)": the base has 1,337 (`ls tiers/{strs,swrs}/*/*-MDOKFSTUDIO-*.md` at ea868515 = 1337, 672 superseded/deprecated, 665 in force).
C. Lesser, for the owner (not blocking alone): requirements in `gfm` that specify Studio display behaviour beyond the two declared exceptions (SwRS-GFM-001 preview font, zoomed size and VS Code line height; SwRS-GFM-003 `dir="auto"`; SwRS-GFM-008 one font scale and box), listed in the PR with "Deviation: none".

## UNVERIFIED

- Long gate / `just preflight` and `just check` at a194f7b: not run by me; the PR's "Local gates at cbbb791 (carried from 8df179f)" is the Driver's note, and head a194f7b moved after cbbb791 (a one-file rename in requirements_renumber.py), CI is green at a194f7b.
- `just requirements-ids-check`, `check-no-merge-commits`: not run by me (Driver's pre-push note at 8df179f).
- `just ci-viewer-graph` run locally: judged from the forge (viewer-graph pass at a194f7b).
- Test-plan boxes: all unchecked in the body although CI is green and local proofs are recorded (wording, below).

Wording: Summary: "carried 672 retired requirement files" and Deliverables: "1,336 requirement files (672 retired)" -> "1,337 requirement files (672 retired)"
Wording: Deliverables: "`gfm` pure; radio lists, colour spans, legacy bold alert markers and checkboxes outside list items are in `markdown-extensions`" -> true only once StRS-MDEXT-001 is rewritten (see A)
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green" (all jobs pass at a194f7b)
Wording: 3 listed, in verify.md

NOT VERIFIED
