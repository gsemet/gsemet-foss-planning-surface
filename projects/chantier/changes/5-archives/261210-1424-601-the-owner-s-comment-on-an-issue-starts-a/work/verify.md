# CR-601 verification

Head: 6f71e7550a9b582cfd7acaa0f0773e4e8969d0f8

PR https://github.com/gsemet/chantier/pull/616 (draft). `git rev-parse HEAD` gives the head above, `git status --short` is empty, `origin/main` is an ancestor (one commit above it). Every claim below is judged at bed81cb.

## How the real flow was run

A scratch project of its own (git repository, `chantier init`) under `work/scratch/`, removed at the end. Each call was `uv run --locked --project <worktree> chantier <args>` with the scratch project as working folder, no `CHANTIER_ROOT`, its own `CHANTIER_CONFIG_HOME`, and a compiled stand-in `gh.exe` first on PATH that logged every call and answered from prepared files. No real GitHub call was made by chantier and nothing was created or posted on GitHub. Below, `call:` is what the stand-in received.

## C1. `issues` is off by default (bed81cb)

`chantier issues` after `init`, exit 0:

    issues: listening off
    issues: repository none on GitHub (origin git@gitlab.example.com:acme/demo.git), owner not set (issues.owner), every 30m
    issues: read_at never; the hub's last error: none

`issues.json` absent, no `gh` call.

## C2. `issues on` refusals write nothing (bed81cb)

No owner, exit 2, no call, `issues.json` absent:

    error: issues on: set issues.owner in chantier.yaml first (help issues)

Owner set, GitLab origin, exit 2, no call, file absent:

    error: issues on: only GitHub issues are read; origin is git@gitlab.example.com:acme/demo.git

Origin with `user:password@` in its URL: the same refusal prints `https://gitlab.example.com/acme/demo.git`, credentials removed.

GitHub origin, label missing, exit 2, file absent, the only call `gh api | repos/acme/demo/labels/chantier`:

    error: issues on: acme/demo has no label chantier; on the user's yes: chantier issues on --create-label

A failed `gh label create` writes nothing and a failed creation's text is passed on: `test_on_refused_writes_nothing[creation]` (C9).

## C3. `--create-label`, then the file and the three lines (bed81cb)

`chantier issues on --create-label`, exit 0:

    issues: label chantier created on acme/demo
    issues: listening on acme/demo for someone's /chantier comments on issues labelled chantier, every 30m
    issues: cost: while listening, the board and this session's watcher stay up with no 2 h end; the hub reads GitHub every 30m (one search of the labelled issues changed, plus one read per such issue), with your gh's rate limit; each /chantier comment wakes this session for one turn
    issues: 3 of 3 commands its agents run are not allowed by your settings (~/.claude/settings.json, ...): gh api repos/o/r/issues/comments/123 (add Bash(gh api repos/*/issues/comments/*), PowerShell(...)); gh issue view ... (add Bash(gh issue view *), ...); gh issue comment ... (add Bash(gh issue comment *), ...); the rules are in <worktree>/skills/chantier/references/hosts/claude-code.md, "Allow rules"
    next: on the user's yes, add the allow rules named above (help allow-rules)
    watch: not running: for the Chief of Staff, take the seat first (...)
    call: gh api | repos/acme/demo/labels/chantier
    call: gh label | create | chantier | --repo | acme/demo | --description | chantier listens to the owner's /chantier comments here | --color | 5319e7
    call: gh extension | list

`issues.json`: `{"schema":1,"listening":true,"on_at":T,"read_at":T}`, T the same instant. The planning folder's `.gitignore` holds `/issues.json` (line 20). (`gh extension list` is the existing permission check's local read.)

With the three rules in the scratch `.claude/settings.json`: `issues: allow rules ok`, no `next:` line.

## C4. `on` again writes nothing; `off` (bed81cb)

`issues on` when on: same state, cost and allow-rules lines, no `label create` call; sha256 of `issues.json` `40039bdc8d7d2576` before and after.

    $ chantier issues          (on)
    issues: listening on since 2026-12-10T11:56:45Z
    issues: repository acme/demo, owner someone, every 30m
    issues: read_at 2026-12-10T11:56:45Z; the hub's last error: none
    $ chantier issues off
    issues: listening off; your watcher keeps its 2 h end again
    $ chantier issues
    issues: listening off (last turned on 2026-12-10T11:56:45Z)

`off` keeps `on_at` and `read_at`. `on --create-label` with the label present made no creation call.

## C5. The hub filters, orders and journals; the watcher wakes (bed81cb)

Real `chantier serve --port 0 --stop-idle --ui none` plus `chantier watch --after 0`, no batch, one inbox CR with `issue: https://github.com/acme/demo/issues/7`. Prepared answers: issues 7, 8 and a PR entry 9; on 7 an owner comment (author `SomeOne`, owner `someone`, long), a stranger's, an edited one, one starting with the marker, `/chantierx`, a mid-body `/chantier`, one dated before `on_at`; on 8 an older `  /chantier, go`; on 9 a `/chantier`.

Watcher output (exit 0), two lines only, oldest first across issues:

    /chantier comment by someone on https://github.com/acme/demo/issues/8 (no CR yet): "/chantier, go"; for the Chief of Staff: help issues
    /chantier comment by SomeOne on https://github.com/acme/demo/issues/7 (1-inbox/001-from-the-issue): "/chantier is this feasible? xxx...[cut at 300]"; for the Chief of Staff: help issues
    watch: p (no batch) still running: for the Chief of Staff, start again in the background now: ... watch --after 2

Calls, the PR entry's comments never read:

    gh api | --paginate | repos/acme/demo/issues?labels=chantier&state=all&since=2026-12-10T11:58:15Z&per_page=100
    gh api | --paginate | repos/acme/demo/issues/7/comments?since=2026-12-10T11:58:15Z&per_page=100
    gh api | --paginate | repos/acme/demo/issues/8/comments?since=2026-12-10T11:58:15Z&per_page=100

`read_at` moved from 11:58:15Z to 11:59:24Z (the read's start).

## C6. A failed read keeps `read_at` and is named (bed81cb)

Server restarted, stand-in answering HTTP 502:

    $ chantier issues
    issues: read_at 2026-12-10T11:59:24Z; the hub's last error: gh api repos/acme/demo/issues: gh: Bad Gateway (HTTP 502) (at 2026-12-10T12:00:40Z)

`read_at` unchanged.

## C7. Dedup (bed81cb)

Listening turned on again (`on_at` 12:02:23Z, the prepared comments still later), server restarted, the same answers read again (three calls with `since=2026-12-10T12:02:23Z`): `issue-comment` lines in `forge-journal.jsonl` still 2, no new line told, `read_at` 12:02:52Z, last error `none`.

## C8. The watcher does not end idle while listening (bed81cb)

`CHANTIER_HUB_TEST_TIMES=2:2:15` (idle end 15 s). Listening: `watcher running 45 s after its start (idle end 15 s): True`. After `chantier issues off`: `watcher ended: True, 18 s later`, exit 0, with the idle end line `watch: no event for p (no batch) in 2 h; ended, ...`.

## C9. Tests of the diff at the head (bed81cb)

    uv run --locked --group dev pytest -q -n 4 test_issue_comments.py test_issues_command.py test_watch_board.py test_help_topics.py test_playbook_config.py test_playbook_layers.py test_event_types.py
    151 passed in 45.68s

## C10. Help topic, allow rules, configuration, host matrix (bed81cb)

- `chantier help issues` prints `topic issues: ... (chief-of-staff)` and `references/topics/issues.md`; `help --for chief-of-staff` lists `issues: an issue-comment@1 line, issues on|off, a project's listening`.
- Rules named by `issues on` are the three of the spec, in `references/hosts/claude-code.md`'s new row and in `allow_samples.py`; not in `RECOMMENDED_ALLOW` (capabilities `batch`, `stack` only).
- Host cells: Claude Code environment names the rules, or `allow rules ok` (C3). `COPILOT_CLI` only: `issues: allow rules not checked on this host (copilot; help allow-rules)`; `host allow-rules`: `No allow rule or permission setting is recorded on this host: recommend none.` `T3CODE_THREAD_ID` only: `... not checked on this host (t3code; ...)`; the row says no `~/.claude/settings.json` rule is written there.
- Configuration cells: owner unset refuses, set listens (C2, C3); GitLab origin refuses (C2). Wrong values: `playbook` exit 2 with `issues: "owner" is a forge login ..., found "no spaces here"` and `issues: "every" is <whole number><s|m|h>, 5m or more, found "1m"` (a wrong `events.wake_every` exits the same way); `issues` then shows `every 30m`, owner `not set`.
- Docs and rules asked by the spec are in the diff: AGENTS.md bullets, concepts.md "Tracker issue", the Chief of Staff card's two lines, configure.md, `docs/configuring-a-project.md` linked from README.md and forge-connectors.md, server-api.md.

## C11. CI and gates at the head (bed81cb)

`gh pr view 616 --json headRefOid,statusCheckRollup`: head bed81cb041a41d5036481d023edb2b6f5e3d4baa; SUCCESS for `just check` (ubuntu, macos 1/2 and 2/2, windows 1/2 and 2/2), `just scenario (ubuntu-latest)` (the long gate by the project's rules), `just eval-dry-run` (ubuntu, windows). `status`: `long gate owed: none` for batch-35; no local gate run here. `handoff CR-601` records `r1 coded; just check-changed origin/main pass (3416 passed)` and the r2 pass.

## C12. PR description (bed81cb)

Matches the diff and the claims above; the two UNVERIFIED gaps (no real GitHub comment; the clock-skew cursor) are stated; the secondary texts it names as not updated are indeed unchanged for `docs/planning-folder.md`'s ignored list and `docs/web-board.md`'s 2 h end. Review box: driver notes `r2 inspector approved at 511b6e3...` then `committed as bed81cb...`. No issue line in the CR, so no Issues References owed. No image.

Wording: Deliverables: "[Configuring a project](docs/configuring-a-project.md)" -> "[Configuring a project](https://github.com/gsemet/chantier/blob/bed81cb041a41d5036481d023edb2b6f5e3d4baa/docs/configuring-a-project.md)" (the rendered href is relative, so from the PR page it does not reach the file).

## Not proved

No real `/chantier` comment on GitHub and no real forge answer (the spec leaves that first real run to the Chief of Staff after merge). Linux and macOS: CI only.

## Cleanup

Each board was stopped with its own `server.stop` (200) or ended with exit 0; its `server` entry is gone, none of its ports listens, no process names the scratch folder. The probe's one forced end was of its own child watcher (the one of C7, by its PID). `work/scratch/` removed.

## Description pass at 6f71e75

C1 to C10 are judged at bed81cb, carried from bed81cb: clean rebase, `git range-diff bed81cb~1..bed81cb 6f71e75~1..6f71e75` prints `1:  bed81cb0 = 1:  6f71e755`.

C13 (6f71e75). Posted body (`gh pr view 616 --json body`) equals `work/pr-body.md` but for a trailing newline. Sections render; the link to `docs/configuring-a-project.md` is absolute at 6f71e75 (the earlier wording note is applied). Known gaps still true: `docs/web-board.md` line 249 keeps the 2 h end; `docs/planning-folder.md`'s ignored list (lines 60-65) has no `issues.json`.

C14 (6f71e75). Boxes: `gh pr checks 616`: 9 of 9 pass (`just check` x5, `just scenario (ubuntu-latest)`, `just eval-dry-run` x2). `log CR-601`: `r2 coded: ...; just check-changed origin/main pass`; `r2 inspector approved at 511b6e3` then `committed as bed81cb`; `carry head=6f71e75 verdict_from=bed81cb`.

C15 (base 511b6e3). The "before" of the Evidence box had no record; captured now: `chantier issues` at the base answers `invalid choice: 'issues'`, exit 2 (`verifier/evidence/before-after.md`).

VERIFIED
