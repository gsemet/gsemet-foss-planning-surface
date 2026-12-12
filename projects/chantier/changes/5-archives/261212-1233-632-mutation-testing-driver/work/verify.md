Head: 04d3e104ace95e5c01ef005c23ac90846c4ad5b1

All claims judged at 04d3e10 (worktree clean, `git rev-parse HEAD` above). Scratch project: `<work>/scratch/sb` (own git repo, chantier run with its cwd, `--project` of uv only to the worktree's code); removed at the end.

## 1. brief for a pruning CR (spec: `kind: pruning` under title) -- 04d3e10
Scratch: `file`, spec `# Prune the suite / kind: pruning`, `open ... --default-branch main`, `foreman set`, `take CR-101`, then
`brief pruning-driver CR-101 --lease 1` printed:
- `chantier pruning-driver for CR-101 "Prune the suite" of batch batch-01, in the project <scratch>.` / `writes:` / `worktree:` / `Read <...>/CR-101-pruning-driver.md whole, first.`
- `=== start (not part of the prompt)` / `agent: chantier:pruning-driver` / `model: sonnet (claude-sonnet-5-5, Claude Sonnet 5.5)` / `effort: medium`.
Brief file (12193 bytes) sections: `# Pruning Driver` (the card), `=== floor`, `=== facts`, `=== host rows: ...`.
Hosts: this session's host reads as t3code for `models` (CHANTIER_HOST was not honoured by the CLI), which printed `pruning-driver: claude-sonnet-5-5, gemini-4-carbon, gpt-6.1-terra (defaults)`, equal to `cr-driver:` on that host. The other two hosts, from `git diff origin/main...HEAD -- config/chantier.defaults.yml`: `pruning-driver: effort: medium, model: claude-sonnet-5-5` (Claude Code, equal to cr-driver lines 47-49), `pruning-driver: model: claude-sonnet-5.5` (Copilot, equal to cr-driver line 103-104), t3code `[claude-sonnet-5-5, gemini-4-carbon, gpt-6.1-terra]` + `effort: medium` (cr-driver 150-152). PASS. (A `=== start` printed for the two other hosts by a real run was not captured: the host override did not take; `test_model_lists.py` below reads all three.)

## 2. open / take / no-PR hand-back / judge -- 04d3e10
- `open` -> `grep '"kind"' batch.json` -> `"kind": "pruning"`.
- `take CR-101 --epoch 1` -> `CR-101 "Prune the suite" (pruning) working ...`; brief line names `pruning-driver`.
- `handback CR-101 ready 04-pruning-report.md --no-pr --lease 1` -> `CR-101 findings ready, no verdict: it opens no PR; the user's order accept CR-101 ends it done` (warnings only about the scratch having no worktree).
- `judge CR-101 --epoch 1` -> `ask: findings-ready CR-101 prune-the-suite (no verdict) findings: 04-pruning-report.md a pruning campaign; its report: <CR folder>/04-pruning-report.md; verdict: no verdict; ...`.
- The merge ask and `order add` kind: `test_pruning.py::test_a_pruning_cr_joins_as_pruning...` (order add -> kind pruning; `--release` refused) and `test_judge_names_the_pruning_report...` pass (below). PASS.

## 3. Stack chain and base -- 04d3e10
`pytest tests/test_pruning.py` (parametrized working/ready/merged): chain excludes the pruning CR, `_open_after` and board `_open_after` agree, `base_of`/`stack_base`/`start_base` = `main`. 4 tests of the file pass inside the 120 passed run below. Code: `git diff` shows `stacks.py`, `rails.py`, `board/crs.py`, `lifecycle/stages.py` moving from `is_study` to `in_no_chain`. PASS.

## 4. validate -- 04d3e10
Scratch `validate` output:
- `gap 1-inbox/both/03-change-spec.md: \`kind: pruning\` and \`kind: study\` on one specification`
- `gap 1-inbox/stray/03-change-spec.md: \`pr: yes\` has no effect with a \`kind: pruning\` line (a pruning CR opens its PR without it)`
(plus "no summary" gaps of the bare scratch CRs, not the CR's). PASS.

## 5. Tests -- 04d3e10
- `pytest tests/test_pruning.py tests/test_roles_data.py tests/test_plugin_files.py tests/test_model_lists.py` -> `120 passed in 31.87s`.
- `pytest tests/test_brief.py test_study_stack.py test_validate.py test_help_topics.py test_brief_bytes.py test_context_limits.py test_driver_prompt.py` -> `201 passed in 263.70s`.
- `just roles` -> `roles: 22 roles, 18 wrappers on 2 hosts agree`.
- Wrapper bodies of `agents/pruning-driver.md` and `com.github.copilot/agents/chantier-pruning-driver.agent.md` diffed after the front matter: no difference. PASS.
- CI: `gh pr checks 659 at 04d3e10: all 8 jobs pass` (Driver's note in `handoff`/`log`, head 04d3e10). Not re-run by me.

## 6. The cards, read at 04d3e10 (files in the worktree) -- PASS
`skills/chantier/references/pruning-driver.md`: 1-point default (line 24); 80 % floor bounding the user's target and no fall below it for a scope starting under (25); coverage question (26); plan yes before the long run (18, Never 53); runs fitting one hold, 90 min, cut by scope (16); one round per lot (42); Verifier at each lot's exit after CI (44); five removal rules (30-34); holes and findings (38); recommendations before the campaign (11); `grep -i "studio|stryker|mdokf|requirements-update"` over the card and both wrappers: no match (names no project).
`verifier.md`: `git diff` adds "For a pruning CR, between lots the threshold is read from the mutation tool's raw report the Pruning Driver's run wrote (an exception to "their notes are not proof"), citing the report's path and the head it ran at; at the final head you run the scope's measure yourself." PASS.
Note: the spec's Section 2 says `routing.md` gains the rows; in this repo the Drivers' first-line row and Drivers' table are in `concepts.md` (rows lines 119 and 139, changed), `routing.md` has no study-driver rows and is untouched. Not a fault.
Also present: `spec-writer-extras.md` bullet, `no-pr-accept.md` line, `concepts.md` pruning sentence (line 64).

## 7. Studio table (note: `markdown-okf-schema-studio/.../261121-1528-450-mutation-testing/evidence/mutation-campaign-note.md`)
The 70.0 % overall score was read on a 51-file sample (51 of 2,629 files, 6,007 mutants) of `src/core`, not a whole-scope measure: no threshold is drawn from it; the card's threshold is 1 point and an 80 % floor, from the user's answer Q1.

| Studio rule or lesson | Card line (pruning-driver.md) or Studio's own rule the card makes the Driver keep |
| --- | --- |
| Proposed 1: candidate = judged zero-kill (not load-time) or redundant; not-judged never | Studio's own report reader/rules (line 9: read the project's rules first, its test and coverage commands); line 11 (recommend rules for tests that reach only load-time code); line 33 (full run needed) |
| Proposed 2: `@tests_req` marker moves with the test, `just requirements-update` shows no loss | line 30 (marker never loses its last carrier), line 9 (marker rules, check), line 44 (Verifier runs the marker check between lots); `just requirements-update` is Studio's own command |
| Proposed 3: merge keeps every assertion's intent | line 34 |
| Proposed 4: regression and boundary tests kept | line 32 |
| Proposed 5: no removal from a sample, whole sub-folder run | line 33, Never line 53; line 16 (a sample only for timing, decides no removal) |
| Proposed 6: re-run the sub-folder after each removal batch, score must not fall | line 24 (threshold), 43 (same scope, same command for before/after), 44 (each lot proved at exit from the run's raw report) |
| Differently 1: name the sample, prefer full run per sub-folder | lines 16 (runs by scope or part), 33, 43 |
| Differently 2: never edit test/ or src/ during a run | line 43 |
| Differently 3: background run, polled | line 43 (host background tasks, polled, lease held), line 16 (90-minute hold) |
| Differently 4: load-time warning before acting on zero-kill | line 11, Studio's reader rule (line 9) |
| Differently 5: work on clusters of holes | line 3 (grouping is the Driver's choice), 38, 42 |
| Differently 6: re-run only touched sub-folders, same files | lines 16, 43 |
| Final 1: load-time zero-kill rule in `scripts/mutation/report-pure.mjs` | Studio's own tooling, kept via line 9 and line 11 |
| Final 2: `isJudgeable` rule for a sample | Studio's own tooling, kept via line 9; line 33 |
| Final 3: new hole tests in `<module>.holes.test.ts` with `@tests_req`, fail with the mutant, pass on the code | line 38 ("kills the mutant ... passes on the code, as the project's rules say"), line 30; file naming is Studio's own rule |
| Final 4: removal rules stay not applied without a whole-sub-folder run | line 33, line 18 (long run only after the yes) |
None left uncovered. PASS.

## 8. PR description as posted on #659 (gh pr view) -- 04d3e10
Renders (sections, bullets, `<details>` closed, no images). Matches the diff: kind, role, wrappers, defaults, card, Verifier card, validate, judge; blast radius and the two known gaps are true (spec Out of scope). Not stated in the body but in the diff: the hosts' `references/hosts/*.json` rows, `in_no_chain` in `rails.py`/`board/crs.py`/`lifecycle/stages.py`, `topics.json`; "Changes" lists the main files and says "role data": no fault. Review box: unchecked, no approved claim. No `STALE` mark, no `**UNVERIFIED:**`.
Wording: Test plan: "- [ ] Local gates at `<sha7>`: " -> "- [x] Local gates at 04d3e10: <the gate log's first line>"
Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code)" -> "- [x] New or changed tests (they fail on the previous code)"
Wording: Test plan: "- [ ] Evidence: after at `<sha7>`" -> "- [x] Evidence: after at 04d3e10"
Wording: Test plan: "- [ ] Review: approved at `<sha7>`" -> "- [x] Review: approved at 61c21db, committed as 04d3e10"
Wording: Test plan: "- [ ] Verified at `<sha7>`" -> "- [x] Verified at 04d3e10"
Wording: Test plan: "- [ ] CI green at `<sha7>`" -> "- [x] CI green at 04d3e10"

## 9. Long gate
`gate CR-632 scenario --lease 1` run by me on this Windows machine (no pass existed at the head): `pass just scenario at 04d3e10`, log `work/gates/20261212-124927.log` (exit 0). The log's first line gives the full SHA. PASS (local Windows long gate; ubuntu long gate is the pipeline's job, CI all 8 jobs pass at 04d3e10).

## Cleanup
Scratch project `work/scratch/sb` removed at the end; no board, probe or background task of mine left (the gate task and the wait tasks ended, exit 0).

## 10. Description pass at 04d3e10 (PR #659 body as posted, gh pr view 659)
Head: 04d3e104ace95e5c01ef005c23ac90846c4ad5b1
Renders; matches the diff and sections 1-9 (kind, role, wrappers, card, Verifier card, validate, judge, blast radius, gaps); Review box matches log notes `r2 approved at 61c21db, committed as 04d3e10`; CI note and `gate result=pass head=04d3e10` in log; roles 22/18 in section 5.
FAIL: Test plan "`just check-changed origin/main` passed (1245 tests), the full CLI suite passed (4450)" stated "at 04d3e10": the only record is the Coder's `work/coder/r2.md` lines 11-12 (a Coder note, taken on the uncommitted tree before the commit), not proof; no `before first push at <sha7>: <command>: pass` note in `chantier log CR-632`, and my section 5 ran 120 + 201 tests, not these counts.
Wording: Test plan: "Local gates at `04d3e10`: `just check-changed origin/main` passed (1245 tests), the full CLI suite passed (4450), `just roles` passed, and the long gate `scenario` passed on Windows" -> "Local gates at `04d3e10`: `just roles` passed and the long gate `scenario` passed on Windows (CI's `check` jobs at `04d3e10` cover the rest)"

NOT VERIFIED (description only)

## 10. Description pass, second (PR 659 body as posted, head 04d3e104ace95e5c01ef005c23ac90846c4ad5b1)
Read with `gh pr view 659`; headRefOid = 04d3e10. Renders (sections, details fold). Diff of 35 files matches Summary, Deliverables and Changes (kind, role and wrappers, card, Verifier card, validate, judge, stack-chain files).
Test plan: the Local gates line now says only the recorded long gate `scenario` on Windows, otherwise CI: `chantier log CR-632` has `gate result=pass head=04d3e10 name=scenario`; the earlier unsupported counts (1245, 4450) and `just roles` are gone. Review: log `r2 approved at 61c21db, committed as 04d3e10`. Verified: log `verdict VERIFIED head=04d3e10`. CI: log `all 8 jobs pass`. Evidence: sections 1-4 above. No STALE, no UNVERIFIED, no issue line. Impacts claim covered by test_brief_bytes in section 5.
Wording: none.

VERIFIED (description only)
