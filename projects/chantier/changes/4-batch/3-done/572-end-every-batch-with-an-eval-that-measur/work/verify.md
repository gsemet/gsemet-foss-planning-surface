# CR-572 verification

Head: 4f6c355b003ce9b13a2756e651ed04114e40b63c

All claims below were judged at 4f6c355 (`git rev-parse HEAD` in the worktree; `gh pr view 567 --json headRefOid` gives the same).
`S` = `uv run --no-sync --project . python evals/kit/cost_scorecard.py`, run in the worktree after
`uv sync --locked --check --project .` (exit 0). `E` = the eval root `chantier-eval` (read only; `find E -newer <stamp>` after the runs: empty).
Outputs kept in `work/verifier/evidence/`.

## 1. The three baseline files are what the script makes (4f6c355)
Command: the three commands of work/coder/r2.md (`S E/<workspace> --save ... --report ... --audit ... --judge ...`).
Output: exit 0 three times, `saved evals/results/cost-...run8.json`, `...run7.json`, `...run4.json`; files rewritten
(new mtimes), then `git status --porcelain` and `git diff --stat` empty: byte for byte the committed files.
Given numbers against the committed reports (grep of evals/results/*.md): run 8 495 of 497, judge 6 pass; run 7 30 of 33
(3 failed), 6 pass; run 4 464 of 473, 6 pass. They agree with the commands.
Independent read of two Driver transcripts (own script, no scorecard code): first call 51726 / 51724, calls 53 / 94,
effort high, equal to run 8's Drivers' lines.

## 2. Scorecard of run 8 against run 7 (4f6c355)
Command: `S E/real-foreman-2026-12-03-run8 --against evals/results/cost-real-foreman-2026-12-03-run7.json` -> exit 0.
Output (evidence/run8-against-run7-quality-targets.txt): `missed` help-requests 311, usage-errors 50, instruction-chars
1054222 (baseline 308433, with run 7's note "CLI build stale"), driver-commands 138, driver-calls 94, worker-threads 5,
driver-effort `high 5`, driver-first-call 51751 with `; or: the limit written down with its proof in light-start's folder`;
`unknown` first-call-tokens and audit-judge ("the baseline real-foreman run 8 is not given").
With run 7, run 8 and run 4 files (evidence/run8-against-three-baselines-targets.txt): exit 0, first-call-tokens `met`,
audit-judge `unknown` (nothing given to this run), run 4's header says "Other host: a point, not a line-by-line comparison."

## 3. unknown, exit 2, privacy exit 1 (4f6c355)
Same run: rounds per CR, NOT VERIFIED verdicts, wall-clock minutes read "unknown: `close` removed the batch's
events.jsonl"; audit and judge read "unknown: not given". Differences read "(difference unknown)".
Exit 2, each with its text: no workspace; `nope` ("not a sandbox workspace"); a folder with no run record;
`--against nope.json`; `--bogus`; `--audit 1 1 0` without `--report`; `--projects <empty>` (no steering transcript);
a staged bad batch.json ("cannot be read (JSONDecodeError)"); a staged closed direct-mode record ("steered in direct mode").
`audit.py <ws> --save-cost` without `--sandbox`: exit 2; `audit.py ... --sandbox --against nope.json`: exit 2.
Privacy: `S E/...run8 --save --note "read from $USERPROFILE"` -> exit 1, stdout 0 bytes, "refused, nothing written ...
at: note, markdown line 3", `git status` empty.
Command: `python evals/kit/dry_run.py --case cost-scorecard` (project environment) -> exit 0,
"ok cost-scorecard: claude: 88 calls ... 0 worker thread(s); t3code: 90 calls ... 1 worker thread(s); the audit's block,
`--against`, the targets, the privacy refusal, the closed record", "1 of 1 cases as expected".
The live `audit.py --sandbox` block is proved by this case only: every kept workspace is closed.

## 4. No home path or login name (4f6c355)
Command: own case-insensitive count (home path in slash, backslash and escaped forms, login name, `/c/Users/`,
`C--Users-`, `Users`, `delegated-task`, `%3A`) over the three JSON files, PR comment and PR body.
Output: 0 in all five.

## 5. Spec sections 3, 5, 6 against the diff (4f6c355)
`git diff origin/main...HEAD` read.
- Section 3: audit.py prints the block after the cost lines, sandbox and transcript host only, calls
  `cost_scorecard.collect` in process on the already loaded agents, passes passed/seen/exit and the judge rows; adds
  `--against`, `--save-cost`, `--note`; adds no check; the status is not changed (a scorecard fault is printed, not raised).
- Section 5: AGENTS.md has the one bullet with every element; README has the `## Cost scorecard` report section after
  `## Numbers`, both kit rows, the Campaigns sentence; RUNBOOK's final audit line has `--against ...run8.json`,
  `--save-cost`, the previous closing file and "whatever the run's verdict"; justfile `cost-scorecard *args` is listed.
- Section 6: the case checks every listed item (code read, and run above).
- Diff holds 11 files; none under `skills/` or `hooks/`.

## 6. PR description against the diff and the files (4f6c355)
`gh pr view 567 --json body` equals work/pr-body.md but for a final newline; one comment holds the full comparison.
- Run 8 / run 7 table, missed targets, 528 vs 526 (run 4), CR-105 4.72 vs "at least 4.27", total 30.04, 9 `other`
  topics, run 7's report "cost was not measured" vs 14.45: each matches the JSON files and reports.
- Study table: own script with the study's pattern (chantier-eval/cost-study-2026-12-03/help.py) on run 8's
  transcripts: study 859, script 923, +71 and -7; study help 243 + 54 = 297. As stated.
- "5 commands instead of 61": same transcripts with `unfold` disabled: CR-101 Driver 5 (run 615).
- "at most one usage error per shell call's result": behaviour.py `on_record` read.
- Changes, Deliverables and Blast radius match the diff. Known gaps names the agreed departure (closed record, files
  made by the script not the audit, given audit and judge, the three unknown figures). No image; the diagram is mermaid.
- Quoted dry-run line equals work/prepush-dry.log (35 of 35) and my one-case run.
- No failure. Minor, not judged a failure: under "Cautious defaults" the PR says "model calls per CR agent at most 45";
  the target (`driver-calls`) is the highest CR Driver only. The Test plan's "Verified" and "CI green" boxes are unticked.

## Gates
CI at the head (`gh pr checks 567`): just check ubuntu, macos, windows; just eval-dry-run; just scenario (ubuntu): pass.
Local `just check` (3730 passed, 39 skipped, work/prepush-check.log) and `just eval-dry-run`: cited, not rerun.
Local long gate `scenario`: NOT run by me and no pass is recorded at the head. The change is eval kit, docs, justfile and
AGENTS.md; whether CR-572 owes it as a stack member is the Driver's and the steering session's call.

## 7. Description pass on the posted body (4f6c355)
Commands: `gh pr view 567 --repo gsemet/chantier --json body,headRefOid,files` -> head 4f6c355b003c..., 11 files;
`diff` of the posted body (CR stripped) with work/pr-body.md -> one trailing blank line only; `gh pr checks 567` ->
just check (ubuntu, macos, windows), eval-dry-run, scenario: pass. `help verifier-description` and pr-template.md applied.
- Sections, order and fold follow the template; one mermaid diagram and tables, no image; no STALE or UNVERIFIED mark.
- Files listed in Changes, Deliverables and Blast radius match the 11 files. Figures are carried from 4f6c355: section 6 (same head).
- Test plan: all boxes are now ticked; Verified matches sections 1 and 3, CI green matches the checks above, Review matches
  the note "r2 approved at 181d203..., committed as 4f6c355". Known gaps is not "None" and names the agreed departure.
- Human decisions agree with 02-answers.md.
- Minor, not failures: the Evidence item says "the reviewed tree" instead of the SHA (4f6c355, per the Review item and
  section 1); "the batch's steering session" mentions the batch in Autonomous decisions without naming it.

VERIFIED
