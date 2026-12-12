# Verification of CR-613

Head: a80a694e640a8c466d348d1b9ad25d31dd34dff8

PR https://github.com/gsemet/chantier/pull/637, base `chantier/batch-35/cr-616-the-cr-driver-s-path-in-one-page` at `1ee02132f6b0f56f7221fb0eba261fa1db677ba7`. "Before" is that base.

All commands ran with the real CLI on a made-up external planning surface (`C:/demo`), a `gh` stand-in and a made-up repository `acme/demo`. No real issue, repository or surface was written. Full outputs are in `verifier/evidence/`; every claim below is judged at `a80a694` (a80a694e640a8c466d348d1b9ad25d31dd34dff8).

## Claims

### 1. `issues on`: labels, `--create-label`, cost line, allow rules - holds (a80a694)

- Command: `chantier issues on` (labels `chantier P1 P3` only). Evidence: `evidence/a-issues-on.txt`.
- Base: reads `["api","repos/acme/demo/labels/chantier"]`, no labels line, "3 of 3 commands ... not allowed".
- Head: `["api","--paginate","repos/acme/demo/labels?per_page=100"]`, `issues: labels missing: P2, P4; on the user's yes: chantier issues on --create-label`, "6 of 6" (adds `gh api .../issues/7/comments --paginate`, `gh issue edit`, `gh api -X PATCH`).
- `--create-label`: creates only the missing labels (P2 `d93f0b`, P4 `c2e0c6`); with all five missing: `chantier` `5319e7`, P1 `b60205`, P2 `d93f0b`, P3 `fbca04`, P4 `c2e0c6`.
- No `chantier` label: `error: issues on: acme/demo has no label chantier; on the user's yes: chantier issues on --create-label`, exit 2, `issues.json exists: False`.
- Creation refused: `error: HTTP 403: must have admin rights to Repository`, exit 4, nothing written.
- Cost line, T3 Code: "spends up to $5 before your yes; with no comment it is woken up to 48 times in 24 h (about $2.10 a day, counted in that budget), then ends"; configured 2: "$2". Claude Code and Copilot: "on <host> chantier only acknowledges (no issue Griller here)".
- Invalid budget "plenty": the line says "$5"; `playbook` exits 2 with `"budget" is a number of USD above 0, found "plenty"`.

### 2. `issues assign|claim|release`, `issues` listing - holds (a80a694)

- Evidence: `evidence/b-claims.txt`.
- Base: `issues assign` is `invalid choice: 'assign' (choose from 'on', 'off')`, exit 2.
- Refusals, exit 2: `1-inbox/plain has no issue: line naming #42 of acme/demo`; `#42 has no assignment`; `#42 has no claim`; `#42 has no entry: no Griller was assigned to it`; `the listening is off (help issues)` (assign, sync); `a Griller is starting for #42 since ...` (under 15 min); `this session has no id, so it cannot hold an issue`; `#42 is held by session mcpthread-g1 (...); only the Chief of Staff takes it over, with assign --over`; release by another session refused.
- `assign` prints `next: chantier brief issue-griller 1-inbox/issue-42-title, then start it as chantier host start-issue-griller says`.
- `assign --over` clears the claim and keeps the past sessions; 25 h later the claim has expired and `assign` and a new `claim` succeed; `release` leaves `griller none`.

### 3. `issues budget`, `budget --raise`, shipped 5 and configured 2 - holds (a80a694)

- Evidence: `evidence/c-budget.txt`, `evidence/d-budget-hosts.txt`.
- Unread spend: `#42 spend not read: ... T3 Code's store is not found` and the stop `next:` line (`spend-unread`); `--raise` gives `limit raised to $10`; a second `--raise` gives `#42 is not blocked (...): nothing recorded`; a later session with unread spend asks again.
- T3 Code store: `spent $1.01 of $5`; at $4.21 the `budget-80` line once per limit; at $5.42 the stop (`budget-limit`).
- `--raise` by the claiming session: "send the Chief of Staff ... #42 raised"; by the Chief of Staff: "send the issue Griller ... #42 go on"; a second yes records nothing.
- Two Griller sessions are summed (`$11.43 of $10`).
- Claude Code: `$2.01 of $5` from transcript and subagent; transcript gone: `spend not read ... its Claude transcript is gone`. Copilot: `$4.50 of $5` from usage records.
- Configured 2, two yeses: `of $6`. Invalid `-3`: the limit line keeps the shipped 5 (`of $15` with two yeses).

### 4. Routing of a comment and the Griller's watcher - holds (a80a694)

- Evidence: `evidence/i-routing.txt`, `evidence/watch-wake.txt`, `evidence/watch-mcpthread-g1.txt`.
- Command: `chantier watch` from the claiming session. With no board: `watch: issue #42: no board running; the Chief of Staff's watcher starts it: run this watcher again in 5 minutes`, exit 1, no `server.json` created.
- Seat moved twice while it ran: its lock stays held more than 20 s later (`held watcher locks: ['mcpthread-g1']`).
- Journal: comment 101 (live claim, watcher held) `"audience":["session:mcpthread-g1"]`; comment 102 (live claim, no watcher) `"audience":["project"]`.
- Wake: the comment's line "for the issue's Griller", then `watch: issue #42 still listened to: for the issue Griller, start again in the background now: ... watch --after 2`.
- On release: `watch: issue #42: not your claim any more: end`. Claim older than 24 h: `watch: issue #42: no /chantier comment for 24 h: chantier issues release 42, then end`.
- `seat get` and `issues` from the Griller's session print no `watch: not running` line.
- Stale claim to project, and the streaming (Monitor) watcher: `uv run --locked --project . python -m pytest "skills/chantier/scripts/cli/tests/test_issues_griller.py::test_a_comment_s_line_goes_to_the_griller_that_holds_and_watches_the_issue" -v -p no:cacheprovider` gives `4 passed`.

### 5. `issues sync`, `--posted`, state comment, P label - holds (a80a694)

- Evidence: `evidence/e-sync.txt`, `evidence/f-batch.txt`.
- First sync: `gh issue comment 42 --repo acme/demo --body-file .../work/issue-state.md`; `--posted` with no URL, another issue's URL or a non-comment URL is refused, exit 2; the right URL records `state_comment` and `synced`.
- File: `<!-- chantier -->`, `<!-- chantier state -->`, `State: ...`, the signature line; no BOM.
- Moves: backlog P2 gives `--add-label P2` and the `gh api -X PATCH repos/acme/demo/issues/comments/9001`; P3 gives `--add-label P3 --remove-label P2`; 3-ready "waiting for the next batch", label kept; 4-batch "in a batch"; archive "delivered"; trash "dropped" with `--remove-label P3`.
- PR link: from `delivery.md` (`- PR:`) and, after `ship`, from the batch record: `State: in a batch. Pull request: https://github.com/acme/demo/pull/7`.
- No `issue:` line: `error: issues sync: 1-inbox/plain has no issue: line naming an issue of acme/demo`.

### 6. Reminder line in `next` and `status` - holds (a80a694)

- Evidence: `evidence/e-sync.txt` (no batch: `next`), `evidence/f-batch.txt` (batch open: `status`, `next`).
- `issue: #42 (2-backlog/P2/issue-42-title) shows inbox, now backlog, P2: chantier issues sync 2-backlog/P2/issue-42-title`; gone after `--posted`.
- One bad entry does not hide others: `issue: #1 reminder not read: path must be inside the planning folder: ...` followed by the `#42` line.
- With no batch, `status` refuses `no running batch` (as before this CR).
- The Foreman gets none: diff `commands/batch_status.py` `_issue_reminders` returns `[]` when `records_foreman(d)`.

### 7. Brief, start block, `host start-issue-griller`, `models`, help - holds (a80a694)

- Evidence: `evidence/g-brief.txt`, `evidence/h-hosts.txt`.
- Base: `error: brief: unknown role 'issue-griller'; ...` and `error: unknown capability `start-issue-griller` on claude: ...`, exit 2.
- Head: `brief issue-griller <folder>` writes the card, floor and facts (folder, issue #42 link, repository `acme/demo`, owner, title `[Battle] ... Demo · Issue #42`) with the host rows, with and without a batch (`briefs/demo/none/...`). Start block on T3 Code: `model: claude-opus-5-5 next=gemini-4-neon, gpt-6.2-astra`.
- A folder with no matching `issue:` line: `error: brief: <folder> has no issue: line naming an issue of the repository `origin` names on GitHub`, exit 2.
- `models`: `issue-griller: ... (board-griller's list)`; `models set issue-griller` refuses `issue-griller uses board-griller's list: set that role`; setting `board-griller` moves both.
- `host start-issue-griller`: T3 Code a start means marked untested; Claude Code (proved) and Copilot (untested) "Not done on this host: ... start no session."
- `help --for issue-griller`, `help titles` (the issue Griller line) and `help issues` (the Chief of Staff's steps) print.

### 8. Docs and cards say what the code does - holds (a80a694)

- Command: `git diff 1ee02132..HEAD` (68 files; none under `hooks/` or `types/`, so `just mod` is not owed).
- Read: `chief-of-staff.md`, `issue-griller.md`, `concepts.md`, `protective-rules.md`, `planning-folder.md`, `configuring-a-project.md`, `forge-connectors.md`, `roles.yaml`, `topics.json`, `AGENTS.md`: they match the specification. One wording fault below.
- Only `hub/issues_file.py` and the `core/files.py` gitignore entry name `issues.json`.
- The Copilot `start-issue-griller` row is marked untested where the specification said proved: the repository's own test `test_every_copilot_row_is_untested` forces it; disclosed in Known gaps.

### 9. The PR description - holds (a80a694)

- Command: `gh pr view 637 --repo gsemet/chantier --json headRefOid,baseRefName,state,body`: head `a80a694e...`, base CR-616's branch, OPEN; the body equals `work/pr-body.md` but for a trailing newline.
- Blast radius "a revert's older code rewrites `issues.json` without the entries": `evidence/j-revert-playbook.txt`, the base build's `issues off` leaves `{schema, listening, on_at, read_at}`.
- Review box "approved at `a80a694`": `chantier log CR-613` has `2026-12-10T20:35:41Z move 6ccad22..a80a694 (conflict) inspector approved at a80a694e640a8c466d348d1b9ad25d31dd34dff8`.
- Known gaps checked: wrong-typed `synced` makes `status` and `next` end in `AttributeError: 'str' object has no attribute 'get'` (`evidence/f-batch.txt`), as disclosed.
- The other Test plan boxes are unchecked with `<sha7>` placeholders, for the Driver to fill from this verification.
- No image; this CR has no `issue:` ticket.

### 10. CI at the head - holds (a80a694)

- Command: `gh pr checks 637 --repo gsemet/chantier` (run 48641780607): `just check` ubuntu, windows 1/2 and 2/2, macos 1/2 and 2/2, `just eval-dry-run` ubuntu and windows, `just scenario (ubuntu-latest)` 9m55s: all pass.
- No local Windows long gate here: CR-613 is not the top of the stack.

## UNVERIFIED (as the PR's Known gaps say)

- A live issue Griller on T3 Code (start, re-arm, answer, 24 h end, blocked comment, raise in each chat); the new T3 Code rows.
- The price of an idle wake: `$2.10 a day` is modelled, not measured.

## Observations (no claim fails on them)

- An invalid `issues.budget` keeps the shipped 5 as the limit, but any invalid `chantier.yaml` stops pricing (an existing rule), so `issues budget` then says the spend is not read and the Griller stops until a yes (`evidence/d-budget-hosts.txt`). The PR does not say it.
- A `issues.json` that is not JSON gives no reminder line and no message in `next`.

## 11. Description pass on the re-posted body - holds (a80a694)

- Command: `gh pr view 637 --repo gsemet/chantier --json body,title,headRefOid,baseRefName`: head `a80a694e640a8c466d348d1b9ad25d31dd34dff8`, base CR-616's branch. This supersedes claim 9's note on unchecked placeholder boxes.
- The first wording line of the previous pass is applied: "ends 24 h after its last answer with no new comment".
- `docs/forge-connectors.md` line 37 still says "the one write chantier's CLI makes" (`git grep -n "one write" -- docs/forge-connectors.md`); the body lists it in Known gaps.
- Checked boxes: Evidence (before `1ee0213`, claims above; after `a80a694`), Review (`chantier log CR-613`: `move 6ccad22..a80a694 (conflict) inspector approved at a80a694e...`), Verified (`verdict result=VERIFIED head=a80a694e...`), CI green (`gh pr checks 637`: all 8 checks pass, macos included). No `STALE` mark, no image.
- The two unchecked boxes state why on their line.

VERIFIED
