# CR-621 verify

Head: 4e207067c7fa3271a5b4bf99f30d158740fc8156

Base: 230f888f (merge-base with origin/main, the CR-620 content). Head worktree = the CR worktree; base = a detached worktree (removed after).
All judged at 4e207067.

## Evidence 1: wording script (judged 4e207067)
Command: `uv run --no-sync --group requirements python scripts/check_requirement_wording.py requirements` (head), same script on the base tree.
- Head: exit 0, 598 warnings, 0 lines under requirements/tiers/{strs,swrs}/{gfm,markdown-extensions,myst,diagrams}/.
- Base: 683 warnings, 85 in the four scopes (29 description-length, 20 implementation-detail, 15 one-shall, 21 title-length).
- Lines outside the four scopes: `diff` of the two outputs differs only in the summary line (671 -> 682 requirements checked): identical. PASS.
- `just requirements-lint` at head: passes (use case diagrams: 102 StRS parse).

## Evidence 2: own searches (judged 4e207067)
Inline Python (ruamel, no file kept) over the 127 files of the eight folders (23 StRS, 104 SwRS):
- description has "Markdown OKF Studio SHALL" or "the page/host SHALL", exactly one SHALL; none of "the Studio|the extension|the preview SHALL"; page/host subject only in SwRS (MYST-012, DIAG-011): 0 violations.
- StRS user_need matches "A <glossary actor> needs ... so that ...", no I/me/my/we/our in user_need or Preserved stakeholder intent: 0 violations.
- 485 scenario headings, all `### Scenario S<n> (<kind>):`; scenarios: declared == body ids; no `### Use case diagram`/`### Rationale` in a SwRS: 0 violations.
- section order (VN before Known issues / Related requirements; scenarios before VN; StRS order): 0 violations.
- title == `## ` heading and description == Normative text: 0 violations. PASS.

## Evidence 3: trace and markers (judged 4e207067)
`okfreq trace <tree> --json` on base and head.
- validation_tests and accepted: identical. 4701 scenario markers both sides.
- implemented/tested differ for 14 ids each, all in the 8 split originals (GFM-011, 014; MYST-004, 018, 020; DIAG-001, 003/016 via 047/048) and the 11 new ids (GFM-018..020, MYST-027..030, DIAG-045..048). Every other requirement of every scope: file sets equal and scenario markers equal. PASS.
- Scenario markers: 37 only-base, 37 only-head, all on the split ids, followed to the new ids (e.g. DIAG-001 S8/S9 -> DIAG-045 S1/S2; GFM-011 S8..S11 -> GFM-018 S1..S4).
- `git diff -U0` marker lines: stale markers were dropped or retargeted (MYST-004 S4 sd1 removed; MYST-020 S5 lines removed or set to S1/S3; MYST-004 S4->S2). The PR names these as "never guessed" decisions; a stricter "no marker lost" reading sees these as the only non-mechanical changes. Disclosed, accepted.
- `just check-markers`: "15 companion file(s), 576 in-force SwRS marked, 12 files on the marker baseline"; scripts/marker-baseline.json unchanged (no diff). PASS.
- `okfreq validate requirements --check-links --project-root .`: exit 0, 0 errors, 41 W2 warnings, identical count at base. PASS.
- `just requirements-ids-check`: "passed (11 ids added, 68 refs compared)". PASS.
- Split spot-check: GFM-018 (host refuses invalid copy request) against src/core/protocol/pageToHost.ts, hostRequests.ts: consistent (`previewCopyText`, userGesture, size limit). MYST-029 against mystUnclosedFences.ts: consistent (unclosed fence swallowing a heading -> opening line as code block + warning). PASS.

## Evidence 4: no behaviour change (judged 4e207067)
`git diff -U0 230f888f...HEAD -- src test docs scripts skills .agents package.json justfile`, lines filtered of `@implements_req|@tests_req` comment lines: 7 left, all comment/doc lines (docs/security-evidence.md citation DIAG-016 -> DIAG-048; JSDoc "(SwRS DIAG-001 S8)" -> "DIAG-045 S1" in three src files and one test header). No code, assertion or test title changed. scripts untouched. Non-requirement files outside requirements/src/test: docs/security-evidence.md only. PASS.

## Evidence 5: splits, decisions (judged 4e207067)
Eight splits, 11 new SwRS (req_lifecycle proposed, A in diff), relates_to pairs present (GFM-018 -> GFM-011 checked). Log entry in requirements/tiers/log.md lists each split with scenario movement. PR body lists the 8 splits with reasons, and the Meaning corrected / Uncovered / Wrong scope lists. PASS on substance.

## Evidence 6: approved StRS (judged 4e207067)
GFM-003, MDEXT-001, DIAG-001, DIAG-002 (the 4 approved at base too): approved_by gaetan@xeberon.net, approved_at set 2026-12-16 (+01:00); validate passes. Descriptions/user needs read: meaning preserved. DIAG-001/002 Main paths unchanged.
Problem: StRS-GFM-003 Main paths changed beyond the PR's account (see Failed 3).
`gh pr view 715 --json reviewRequests` -> `[]`: no reviewer requested on the forge; the PR is draft and its body states the review is requested before the merge. Note for the Driver, not a fail.

## Evidence 7: gate / CI
No long gate configured (facts: none in chantier.yaml / rules). `gh pr checks 715`: all executed jobs pass at 4e20706 (heavy jobs skipping). Driver note: just check passed at 0428c49; at 4e20706 check-markers and requirements-lint (which I reran: pass).

## PR body claims
- Counts 0 vs 85 warnings, 598 lines: PROVEN (Evidence 1).
- "18 StRS, 97 SwRS read": NOT PROVEN, contradicted: the four scopes hold 23 StRS and 93 SwRS at the base (104 at head, with the 11 new); the PR's own table sums to 23 and 93. No file in the work folder produces 18 or 97.
- Table of scopes/splits/new ids: PROVEN.
- "Form only: no step added or removed" for StRS-GFM-003 Main path: FALSE as a reading of the diff: GFM-003 path S2 became four states (states 4 and 5 added: footnote, pipe table, each citing GFM-019 / GFM-020), the path title "Unsafe content never renders" became "Alerts and raw HTML tables", and the generated SwRS list gained GFM-019, GFM-020. The split of GFM-014 requires citing the new parts (spec section 3), but the PR section "Approved requirements changed", which the owner reviews, does not list these path changes.
- Citations list (EDIT-008, WORK-011, security-evidence.md, PREVIEW-007/012, StRS-PREVIEW-001): PROVEN by the diff file list.
- Review box `[x] approved at 4e20706 (carried from 0428c49 ...)`: `chantier log CR-621` has only "r2 inspector approved at 0428c4994e..."; no note of an approved pass or a carry at 4e20706. NOT PROVEN.
- Spec Evidence 2/3/4 content (per-rule search results, per-split trace table, diff check) is not quoted in the PR as the spec asks; only the log entry and work folder hold them.

## Failed
1. Review box checked at 4e20706 with no Driver note of an approved pass or carry at that SHA.
2. "18 StRS, 97 SwRS read" has no proof and contradicts the table (23 StRS, 93 SwRS before the split).
3. StRS-GFM-003: Main-path states added and path title changed, not listed under "Approved requirements changed"; "no step added or removed" misleads.

## Wording
Wording: Summary/Deliverables: "The four scopes (18 StRS, 97 SwRS read)" -> "The four scopes (23 StRS, 93 SwRS read, 104 SwRS after the splits)"
Wording: Approved requirements changed: "(form only: no step added or removed)" -> "(form only; the Main path now has states 4 and 5 citing SwRS-GFM-019 and GFM-020, because SwRS-GFM-014 was split)"
Wording: Test plan: "- [x] Review: approved at `4e20706` (carried from `0428c49`, plus the review of the one-line change)" -> "- [ ] Review: approved at `0428c49`" until the Driver records a pass at 4e20706
Wording: Deliverables: "" -> add per-split scenario table (old scenarios -> new id and fragment) and the per-rule search results of the spec's Evidence 2 to 4, in the Details fold

NOT VERIFIED
