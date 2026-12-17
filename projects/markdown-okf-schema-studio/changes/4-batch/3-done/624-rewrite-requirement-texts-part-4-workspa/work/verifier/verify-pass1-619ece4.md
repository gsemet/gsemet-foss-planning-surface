# CR-624 verify (normal pass)

Head: 619ece461a77faa015f9d742f96d608a6aa511ba

Base: 8840e0af (detached worktree of my own, removed after). Raw outputs in `verifier/evidence/`
(w_base.txt, w_head.txt, trace_base.json, trace_head.json, gates.txt, pytest_*.txt, pr_body.md).
CI: green at 619ece4 per facts (not re-judged).

## Evidence 1 (619ece4): PASS
- `check_requirement_wording.py requirements` (default) at head: exit 0, last line
  `requirement wording: 720 requirements checked, 2 warnings (advisory), 0 exceptions applied`;
  lines under tiers/{strs,swrs}/{workspace,embed,delivery}: 0 (`grep -c` = 0). The 2 left are
  title-length in editing (EDIT-139, EDIT-140).
- Base (same script run on 8840e0af): `709 requirements checked, 149 warnings (advisory)`:
  one-shall 59, description-length 38, implementation-detail 7, title-imperative 1, title-length 44.
  Head: title-length 2, others 0. Matches the PR table. Base blocking failures outside the 3 scopes: EDIT-020, EDIT-138 only (matches PR).

## Evidence 2 (619ece4): FAIL on two literal searches
My yaml-based search of the 138 in-force files (index.md skipped):
- OK: no old subject ("the Studio/extension/preview/session/package/site SHALL"); title == `## ` heading;
  description == Normative behavior; every scenario heading has a kind; no Use case diagram / Rationale in a SwRS;
  section order (Verification notes before Known issues / Related requirements; StRS order); scenarios: entries match headings;
  every StRS user_need starts "A <actor> needs ... so that", no first-person word, Preserved stakeholder intent == user_need.
  No `createStudio|setText` in any title/description (matches of "refresh", "dispose" are the English words: "refreshes", "disposed").
- FAIL subject: SwRS-EMBED-008 ("When the host runs, it SHALL ..."), EMBED-023 ("When the host reads, ..., it SHALL ask"),
  EMBED-024 ("When the host loads the page, it SHALL load ...") have none of "Markdown OKF Studio SHALL", "the page SHALL", "the host SHALL"
  (spec Evidence 2, first bullet; project.guidelines "Statement": subject is "the host").
- FAIL actor: StRS-EMBED-001 user_need = "A web application developer needs ..."; the glossary's closed list
  (`.agents/glossary/common.md` line 9) and spec section 1 name "host application developer".

## Evidence 3 (619ece4): PASS, one note
- `okfreq trace requirements --json` base vs head (base run with the head's okfreq on the base tree): duplicates/non_leaf/missing_ids/warnings 0 both;
  accepted unchanged (22 = 22, no diff). Every difference is a split: WORK-004/009/010/021/026/029 -> WORK-057/058/059/060/061/062,
  WORK-001 -> WORK-056, EMBED-020 -> EMBED-025, DELIV-005 -> DELIV-035, DELIV-007 -> DELIV-036; each removed `tests` marker (verb, fragment, file)
  reappears on the new id with the renumbered fragment, same file count; each implementing file removed from the original appears on the new part;
  added: DELIV-037 markers (check_requirement_wording.py, test file S1..S7). No marker lost.
- Note: DELIV-030 base had one unfragmented `tests` marker (test/security/package-contract.test.ts); head has `#S1` and `#S2` there (new scenarios); not a listed split; S3, S4 listed as uncovered by the PR.
- `just check-markers`: `check-markers: 15 companion file(s), 613 in-force SwRS marked, 12 files on the marker baseline`, exit 0 (baseline file not in the diff).
- `okfreq validate --check-links --project-root .`: exit 0 (W2 broken-link warnings only, in other scopes' files, not in the diff).

## Evidence 4 (619ece4): PASS
- `git diff --name-only 8840e0af...HEAD` outside requirements/tiers/{strs,swrs}: docs/how-we-test.md, justfile, project.guidelines.md, log.md,
  scripts/check_requirement_wording.py, requirement-wording-exceptions.txt, test_check_requirement_wording.py (sections 6 and 7), and src/scripts/test files
  whose `git diff -U0` lines, once marker lines (`@implements_req|@tests_req|@accepts_req`) are removed, leave nothing (no output).
  `src/`: 6 files, marker lines only.
- Requirement files outside the 3 scopes: Links-block lines only (13 files), plus EDIT-020/EDIT-138 (listed in the PR). No approved StRS body changed
  (StRS-PREVIEW-005, the only approved StRS touched, changes one generated link title line).

## Evidence 5 (619ece4): PASS
- `just requirements-lint` exit 0; echoed `... python scripts/check_requirement_wording.py --strict requirements`, then
  `requirement wording: 720 requirements checked, 2 warnings (one-shall and description-length block, the other rules warn), 0 exceptions applied`.
  Standalone `--strict` exit 0.
- `scripts/requirement-wording-exceptions.txt`: only `#` comment lines, no entry.
- `pytest test/build/test_check_requirement_wording.py`: `21 passed`.
- Base: head's test file copied into a detached 8840e0af tree, `-k requirements_lint_recipe`: `1 failed` (assert `--strict` in
  `uv run --no-sync --group requirements python scripts/check_requirement_wording.py requirements`). Fails on base, passes at head.

## Evidence 6 (619ece4): PASS
- Splits: 10 listed, 10 new ids in tree (WORK-056..062, EMBED-025, DELIV-035, DELIV-036); DELIV-037 new (parent DELIV-002 per PR; the tree's
  derives_from was not re-read here).
- Uncovered scenarios: my computation (new scenario or new file, no `tests` fragment marker) = DELIV-030 S3, S4, WORK-056 S2, WORK-058 S2: same as the PR.
- Reworded outside the 3 scopes: EDIT-020, EDIT-138: same as the tree.
- Wrong-scope list not re-derived (judgment list).

## Evidence 7 (619ece4): PASS
- No approved StRS in the 3 scopes (`grep -rl 'lifecycle: approved'` on the three strs folders: none). Exceptions: none.

## Evidence 8 (619ece4): PARTIAL
- `just requirements-ids-check`: `check-requirement-ids: passed (11 ids added, 76 refs compared)`, exit 0.
- `just check` / `just preflight`: not run by me (owed to CI/Driver); forge check list green per facts.

## PR body
Not judged (full pass: the later description pass).

## Verdict
NOT VERIFIED: Evidence 2 literal searches fail (EMBED-008, 023, 024 subject; StRS-EMBED-001 actor).
