# CR-624 verify (normal pass)

Head: d6d48aaefaa0bcf4729543adc232d3d73342cd73

Base: 8840e0af (detached worktree of my own, removed after). Raw outputs in `verifier/evidence/`
(w_base.txt, w_head.txt, trace_base.json, trace_head.json, gates.txt, pytest_*.txt, pr_body.md).
CI: green at 619ece4 per facts (not re-judged).

## Evidence 1 (619ece4, carried from 619ece4: not touched by the delta): PASS
- `check_requirement_wording.py requirements` (default) at head: exit 0, last line
  `requirement wording: 720 requirements checked, 2 warnings (advisory), 0 exceptions applied`;
  lines under tiers/{strs,swrs}/{workspace,embed,delivery}: 0 (`grep -c` = 0). The 2 left are
  title-length in editing (EDIT-139, EDIT-140).
- Base (same script run on 8840e0af): `709 requirements checked, 149 warnings (advisory)`:
  one-shall 59, description-length 38, implementation-detail 7, title-imperative 1, title-length 44.
  Head: title-length 2, others 0. Matches the PR table. Base blocking failures outside the 3 scopes: EDIT-020, EDIT-138 only (matches PR).

## Evidence 2 (judged again at 5a9c030): FAIL (one literal search)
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

## Evidence 3 (619ece4, carried from 619ece4: not touched by the delta): PASS, one note
- `okfreq trace requirements --json` base vs head (base run with the head's okfreq on the base tree): duplicates/non_leaf/missing_ids/warnings 0 both;
  accepted unchanged (22 = 22, no diff). Every difference is a split: WORK-004/009/010/021/026/029 -> WORK-057/058/059/060/061/062,
  WORK-001 -> WORK-056, EMBED-020 -> EMBED-025, DELIV-005 -> DELIV-035, DELIV-007 -> DELIV-036; each removed `tests` marker (verb, fragment, file)
  reappears on the new id with the renumbered fragment, same file count; each implementing file removed from the original appears on the new part;
  added: DELIV-037 markers (check_requirement_wording.py, test file S1..S7). No marker lost.
- Note: DELIV-030 base had one unfragmented `tests` marker (test/security/package-contract.test.ts); head has `#S1` and `#S2` there (new scenarios); not a listed split; S3, S4 listed as uncovered by the PR.
- `just check-markers`: `check-markers: 15 companion file(s), 613 in-force SwRS marked, 12 files on the marker baseline`, exit 0 (baseline file not in the diff).
- `okfreq validate --check-links --project-root .`: exit 0 (W2 broken-link warnings only, in other scopes' files, not in the diff).

## Evidence 4 (619ece4, carried from 619ece4: not touched by the delta): PASS
- `git diff --name-only 8840e0af...HEAD` outside requirements/tiers/{strs,swrs}: docs/how-we-test.md, justfile, project.guidelines.md, log.md,
  scripts/check_requirement_wording.py, requirement-wording-exceptions.txt, test_check_requirement_wording.py (sections 6 and 7), and src/scripts/test files
  whose `git diff -U0` lines, once marker lines (`@implements_req|@tests_req|@accepts_req`) are removed, leave nothing (no output).
  `src/`: 6 files, marker lines only.
- Requirement files outside the 3 scopes: Links-block lines only (13 files), plus EDIT-020/EDIT-138 (listed in the PR). No approved StRS body changed
  (StRS-PREVIEW-005, the only approved StRS touched, changes one generated link title line).

## Evidence 5 (619ece4, carried from 619ece4: not touched by the delta): PASS
- `just requirements-lint` exit 0; echoed `... python scripts/check_requirement_wording.py --strict requirements`, then
  `requirement wording: 720 requirements checked, 2 warnings (one-shall and description-length block, the other rules warn), 0 exceptions applied`.
  Standalone `--strict` exit 0.
- `scripts/requirement-wording-exceptions.txt`: only `#` comment lines, no entry.
- `pytest test/build/test_check_requirement_wording.py`: `21 passed`.
- Base: head's test file copied into a detached 8840e0af tree, `-k requirements_lint_recipe`: `1 failed` (assert `--strict` in
  `uv run --no-sync --group requirements python scripts/check_requirement_wording.py requirements`). Fails on base, passes at head.

## Evidence 6 (619ece4, carried from 619ece4: not touched by the delta): PASS
- Splits: 10 listed, 10 new ids in tree (WORK-056..062, EMBED-025, DELIV-035, DELIV-036); DELIV-037 new (parent DELIV-002 per PR; the tree's
  derives_from was not re-read here).
- Uncovered scenarios: my computation (new scenario or new file, no `tests` fragment marker) = DELIV-030 S3, S4, WORK-056 S2, WORK-058 S2: same as the PR.
- Reworded outside the 3 scopes: EDIT-020, EDIT-138: same as the tree.
- Wrong-scope list not re-derived (judgment list).

## Evidence 7 (619ece4, carried from 619ece4: not touched by the delta): PASS
- No approved StRS in the 3 scopes (`grep -rl 'lifecycle: approved'` on the three strs folders: none). Exceptions: none.

## Evidence 8 (619ece4, carried from 619ece4: not touched by the delta): PARTIAL
- `just requirements-ids-check`: `check-requirement-ids: passed (11 ids added, 76 refs compared)`, exit 0.
- `just check` / `just preflight`: not run by me (owed to CI/Driver); forge check list green per facts.

## PR body
Not judged (full pass: the later description pass).


## Second pass at 5a9c030 (interdiff 619ece46..5a9c0306: 5 files under embed)

- Failed item 1, SwRS-EMBED-008/023/024 subject: FIXED. Descriptions now read "When the Studio runs, the host SHALL ...",
  "When a file is read, listed, found or addressed, the host SHALL ask ...", "When the page is loaded, the host SHALL load ...".
  My search (verifier/ev2.py, output verifier/evidence/ev2_5a9c030.txt) over the 138 in-force files of the six folders: every SwRS
  description holds "Markdown OKF Studio SHALL", "the page SHALL" or "the host SHALL"; none holds the old subjects.
- Failed item 2, StRS-EMBED-001 actor: FIXED, user_need and Preserved stakeholder intent begin "A host application developer needs ..."
  (all 13 StRS pass the actor/needs/so that/no first person search).
- Evidence 2, other searches at 5a9c030: title == `## ` heading, description == Normative behavior, scenario kinds, no Use case diagram /
  Rationale, section order: all PASS.
- Evidence 2, API names in title/description: FAIL. `requirements/tiers/swrs/embed/SwRS-MDOKFSTUDIO-EMBED-017.md` description:
  "...SHALL load only the thin entry file until createStudio is first called, creating no frame..." (`grep -n createStudio` line 7).
  The spec's bullet bans `createStudio` in a title or description; the name belongs in the Verification notes. Unchanged by the delta
  (same text at 619ece46: `git show 619ece46:<file> | grep -c createStudio` = 6 in the file; description line identical), so the first pass missed it.
  Other hits of my regex were false (title+description concatenation "previewWhile", English verb "dispose" in WORK-023): not faults.
- Evidence 1 (5a9c030): default wording run exit 0, `requirement wording: 720 requirements checked, 2 warnings (advisory), 0 exceptions applied`;
  lines under the three scopes: 0 (`grep -c` = 0). `--strict` exit 0, same 720 / 2 / 0.
- Evidence 5 (5a9c030): pytest test/build/test_check_requirement_wording.py: `21 passed`; exceptions file unchanged (no entry, not in the delta).
- Evidence 7 (5a9c030): `grep -rl 'lifecycle: approved'` over strs/{workspace,embed,delivery}: none; the delta touches only embed files.
- Evidence 3, 4, 6, 8: carried from 619ece4: delta changes only description/user_need wording and the index of embed, no marker or code line.
- Evidence 6, wrong-scope list of the PR body draft (pr-body.md lines 210-213), checked against the files: all 24 ids exist in workspace.
  WORK-029, 062 derive from StRS EDIT-002; 027, 028 from WORK-006 and EDIT-002; 030 from EDIT-005; 033..042, 044, 047..049 from WORK-009 (line marker);
  017 from PREVIEW-001 and WORK-003; 013 from WORK-003/004; 043, 045 from WORK-009 with table / front matter row titles; 031 (feature
  introduction) from WORK-009, listed as no better scope. Scope claims plausible. Not listed but same family: none found among WORK-046 (not
  checked as a claim).


## Third pass at d6d48aa (interdiff 5a9c030..d6d48aa: EMBED-017.md and embed/index.md only)

- Failed item, EMBED-017 description names createStudio: FIXED at d6d48aa. `git diff 5a9c030 d6d48aa`: description and Normative behavior now
  "...until the web application first creates a Studio, creating no frame, no worker and no listener at import time."; embed/index.md line identical
  to the description; `grep -n createStudio` on the file: only scenario titles/steps (lines 23, 42, 46, 49) and `- Entry point: createStudio is the call that
  first creates the Studio.` in Verification notes (line 55). No identifier in description, Normative behavior, or index line.
- Evidence 1/5 (d6d48aa): `uv run --no-sync --group requirements python scripts/check_requirement_wording.py --strict requirements`: exit 0,
  `requirement wording: 720 requirements checked, 2 warnings (...), 0 exceptions applied` (the 2: EDIT-139, EDIT-140 title-length, outside the scopes).
- Evidence 2 to 4, 6, 7, 8: carried from 5a9c030: the delta changes one description wording, one Verification notes bullet and one index line; no marker, code, scope or lifecycle change.
- CI: `gh pr checks 727` at d6d48aa: all run jobs pass (checks, embed, report, security, static, static-windows, viewer-graph, visual 1-4, visual-scope); others skipping. Driver note: `before first push at d6d48aa: just check: pass`.

## Verdict
VERIFIED
