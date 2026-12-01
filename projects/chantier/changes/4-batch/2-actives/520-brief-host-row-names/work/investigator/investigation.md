# CR-520 investigation: brief names host rows

Worktree head read: `fc52f44a` (base `chantier/batch-33/cr-519-…`, "join every -pN help page set
into one page per theme"). Everything below is at this head unless it says "main".

## 1. Facts that differ from the spec's words

- The hosts hold **53** rows each, not 50 (the base added `allow-rules`, `auto-mode`,
  `windows-powershell-args`). The Chief of Staff's and the Foreman's row text is **18,404 bytes** of
  25,901 and 23,839 (claude host).
- There are **three** host files, not two: `claude-code.json`, `copilot.json` and `t3code.json`
  (plus `claude-code.md`). All three list the same 53 ids in the same order (section 5). `brief`
  writes `=== host rows: t3code` on T3 Code (`test_t3code_host.py:117,156`). The spec's "both
  hosts" checks (the new `host` test and guard (a)) should load every host file, `t3code` too. Doing
  so costs nothing, because the ids are identical.
- `foreman.md:18` (main) is `foreman.md:17` here ("A release: … refused: … tell the Chief of
  Staff"). Every other 4a line number still holds.
- At this head `brief.py`'s `driver_prompt_lines` has one caller: `brief.py:172`. `take`, `order qa`
  and `handoff` print a `brief:` command and do not build the prompt themselves. The new
  `Steering:` line therefore reaches every Driver through `brief`, as the spec intends.

## 2. CLI code map and the smallest change

| file | where | change |
|---|---|---|
| `skills/chantier/scripts/cli/src/chantier/commands/brief.py` | `_rows` (l.311-323), `_row_text` (l.326), `brief` (l.346) | `_rows` keeps the load and the refusal. It then branches on `role.kind`: for `steering`/`driver` it returns ``["`$CHANTIER host <capability>` prints one: " + ", ".join(caps)]`` in host-file order. Otherwise it returns `_row_text(chosen)`, unchanged. An empty `chosen` stays `["none"]`. |
| `.../chantier/driver_prompt.py` | l.201 | `Steering: {who} (host means: `$CHANTIER host driver-hand-back`, in direct mode `$CHANTIER host driver-messages-steering-direct`)` (+79 bytes per Driver brief) |
| `.../chantier/commands/msg.py` | `NOT_DELIVERED` l.28-31 | `(chantier host)` becomes `` (`chantier host driver-messages-steering-direct`) `` |
| `.../chantier/declare/brief.py` | `HELP` l.8 | "its host rows (a worker's whole, the other roles' by name)" |
| `.../chantier/roles_data.py` | `Role` docstring l.48 | the spec's sentence |
| `AGENTS.md` | l.263 | the spec's words |
| `skills/chantier/references/**` | section 4 below | pointers added |
| `tests/test_brief.py` | `_check_file` l.113-135, `CAPABILITY` l.28, `_check_driver_facts` l.172-175 | for kinds `steering`/`driver`, parse the one names line; the regex branch stays for the other kinds; the new `Steering` string; a new `host` test; maybe the guard |
| `tests/test_brief_bytes.py` | `BRIEF_BYTES` + docstring | the seven figures (section 6) |

Roles by kind (`roles.yaml`):
- `driver`: cr-, release-, stack- and qa-driver, each with 8 rows.
- `steering`: chief-of-staff and foreman (`rows: null`, 53 rows); griller (4 rows:
  `start-spec-critic, end-turn-background, compact, reload-after-compact`).
- worker, review-step and critic: their briefs stay byte for byte as today.
- `board-griller` is a `worker` with `rows: []`, so it still prints `none`.

The names line for each kind, in host-file order:
- Drivers: `driver-hand-back, driver-messages-steering-direct, start-driver, start-generic-agent,
  stop-own-background-task, end-turn-background, compact, write-guard`. This is file order. The
  `roles.yaml` order differs.
- Griller: `start-spec-critic, end-turn-background, compact, reload-after-compact`.

Left unchanged, and they still pass:
- `host.py` and `host_rows.py`;
- the `=== host rows: ` header, which `scenario/run_scenario.py:226,282`,
  `evals/kit/dry_run.py:1705`, `test_driver_prompt.py:81` and `test_t3code_host.py` split on;
- no scenario or dry-run check reads the row text of a steering or Driver brief.

## 3. Host file capability ids and order (claude-code.json = copilot.json = t3code.json, 53)

start-foreman, own-session-id, set-own-title, skills, load-skill, list-sessions, message-session,
session-link, start-driver, model-at-start, start-generic-agent, model-ran-on, start-spec-writer,
start-spec-critic, start-retro-critic, message-driver, message-chief, driver-hand-back,
driver-messages-steering-direct, stop-driver, stop-woken-driver, driver-start-folder,
stop-own-background-task, name-env-holders, stop-session, agent-ids, models, session-skills-tools,
preflight-p2, ask-questions, run-board, board-griller, workspace-trust, move-session,
prompt-cache-ttl, steering-wake-bound, heartbeat, run-watcher, watcher-session-end,
board-session-end, message-limit, end-turn-background, subagent-stops, subagent-stopped-outside,
resume-subagent, compact, reload-after-compact, write-guard, griller-in-worktree,
surface-session-writes, allow-rules, auto-mode, windows-powershell-args

Every capability that 4a and 4b name exists on all three hosts.

## 4. References at this head: every search-term line, mapped

Search: `host row(s)`, `host's means|row|stop|reference`, `by the host`, `$CHANTIER host`,
`chantier host`, then `host's <x>` and the role cards' action words, under
`skills/chantier/references/` excluding `hosts/`.

### 4a (role cards): all present at this head

| card:line here | words found | capability (spec) |
|---|---|---|
| chief-of-staff.md:3 | "grill (`help grill-series`)" | ask-questions |
| chief-of-staff.md:3 | "start one Foreman per batch (`help foreman-start`)" | start-foreman |
| chief-of-staff.md:3 | "the board and your watcher (`help board`, `help watcher`, …)" | run-board, run-watcher |
| chief-of-staff.md:14 | "Stopping a Foreman or a process you did not start" | stop-session |
| chief-of-staff.md:22 | "An agent's prompt starts … a refused start is fixed by a new start only" | start-driver, start-spec-writer, start-spec-critic, start-retro-critic |
| chief-of-staff.md:35 | "claim your Foreman number (`foreman set … --epoch <n>`)" | own-session-id |
| chief-of-staff.md:37 | "A session ends: host row `ending`" | **4c gap** (no row; exemption) |
| foreman.md:6 | "Set your prompt's session title." | set-own-title |
| foreman.md:8 | "`foreman set <session id>` …, `foreman transcript <uuid>`" | own-session-id |
| foreman.md:9 | "send `ready`" | message-chief |
| foreman.md:10 | "Compacted: reread your brief" | compact |
| foreman.md:13 | "Starting Drivers: … with `playbook --batch`'s agent and model" | start-driver, model-at-start |
| foreman.md:16 | "Heartbeat and watcher … Stop stray background tasks by id" | heartbeat, run-watcher, stop-own-background-task |
| foreman.md:**17** (main 18) | "refused: … tell the Chief of Staff" | message-chief |
| griller-skill.md:5 | "you start the spec-writer … and … the spec-critic" | start-spec-writer, start-spec-critic |
| griller-skill.md:10 | "One series of questions at a time" | ask-questions |
| griller-skill.md:29 | "send once … by the host's means: `[griller→chief-of-staff] …`" | message-chief |
| cr-driver.md:5 | "You edit no project file, the shell included" | write-guard |

These already name their command and stay as they are: cr-driver.md:13,27,29; stack-driver.md:12,13,29;
release-driver.md:9,27; qa-driver.md:19.

Lines in these cards that match the search but name no row:
- chief-of-staff.md:27, griller-skill.md:24 and every worker card ("whatever the host says");
- cr-driver.md:15 and release-driver.md:13 ("a hand-back the host asks for");
- griller.md (the board-griller's card, `rows: []`): its lines say what not to do (no start, no
  message) and need nothing.

### 4b (other pages): main line, then the line here

| main | here | phrase here | capability |
|---|---|---|---|
| concepts.md:75 | concepts.md:75 | "by its host's means" | start-driver, start-generic-agent |
| concepts.md:84 | concepts.md:84 | "… and the host rows:" | reworded (spec) |
| sync-checkout.md | **sync-checkout.md:15** | "by the host's stop of their background task, never by PID" | stop-own-background-task |
| allow-rules.md:3 | allow-rules.md:3 | host row "Capabilities and their commands" | allow-rules |
| allow-rules.md:4 | allow-rules.md:4 | "its risk, from the host row" | allow-rules |
| batch-pause.md:5 | batch-pause.md:5 | "Where the heartbeat is yours (host row)" | heartbeat |
| batch-plan-mode-p3.md:4 | **batch-plan-mode.md:11** | "reuses the last one (host rows)" | start-foreman |
| board-p1.md:4 | **board.md:4** | "in the background by the host row" | run-board |
| board-restart.md:4 | board-restart.md:4 | "in the background by the host row" | run-board |
| config-p3.md:4 | **config.md:6** | host row "Skills and tools of a session" | session-skills-tools |
| cr-workers.md:5 | cr-workers.md:5 | "Start each worker …; `agent=(generic)`: the host's generic agent" | start-driver, start-generic-agent |
| direct-mode-back.md:4 | direct-mode-back.md:4 | "by the host's stop" | stop-driver |
| direct-mode-epoch-p1.md:3 | **direct-mode-epoch.md:3** | "Arm the same heartbeat as the host row says" | heartbeat |
| direct-mode-switch-p1.md:4 | **direct-mode-switch.md:4** | "(the host row says where it is)" | own-session-id |
| direct-mode-switch-p2.md:4 | **direct-mode-switch.md:8** | "where the host row names the means" | stop-session |
| foreman-start-p2.md:3 | **foreman-start.md:5** | "Start the session as the host row says" (+ "For you", a 4c gap) | start-foreman |
| griller-worktree.md:4 | griller-worktree.md:4 | "by the host's means" | message-chief (see the note below) |
| handback-refused.md:3 | handback-refused.md:3 | "by the host's means" | driver-hand-back, driver-messages-steering-direct |
| handover.md:4 | handover.md:4 | "stop it by the host row"; "cancel the armed wake" | stop-driver, heartbeat |
| lost-driver.md:5 | lost-driver.md:5 | "stop it by the host's means" | stop-woken-driver |
| order-verbs-p1.md:3 | **order-verbs.md:3** | "(by your host's means)" | message-session |
| retro.md:3 | retro.md:3 | "(as the host's reference says)" | heartbeat (+ see miss M10) |
| steering-messages.md:10 | steering-messages.md:10 | "use the host's row" | driver-hand-back, driver-messages-steering-direct |
| titles.md:3 | titles.md:3 | "rename the session by the host's means" | set-own-title |
| trials-p2.md:3 | **trials.md:8** | the limits of the host row "Auto mode" | auto-mode |
| wakes-p2.md:3 | **wakes.md:3** | "cancel the armed wake as the host row says" | heartbeat |
| watcher-pull.md:3 | watcher-pull.md:3 | "(the host row, or the user's no)" | run-watcher |
| watcher.md:6 | watcher.md:6 | "Start it by the host row … the host row's way names" | run-watcher |

These already name the command and stay:
- sync-checkout.md:7, concepts.md:95, ci.md:3, steering-messages.md:3;
- session-shell.md:9, which is main's session-shell-p1.md:6;
- release-end.md:7 and batch-close.md:4.

The 4c gaps are all present here:
- chief-of-staff.md:37 ("host row `ending`");
- **trials.md:3** (host row "Trial before the go");
- **foreman-start.md:5** ("the host's "For you" block");
- **ticket-summary.md:11** ("the host's means to send one"), which is main's
  ticket-summary-p2.md:5.

The pages the spec calls deleted are gone here: board-lines, compacting-p1, foreman-start-more,
sync-offer-p2, wakes-p1 and allow-rules-more-p2.

### Lines the tables miss (guard (b) would fail on M1-M9; the same rule treats them)

| # | file:line | phrase | capability |
|---|---|---|---|
| M1 | topics/allow-rules-more.md:5 | "the host row's "Allow rules to add" command" | allow-rules |
| M2 | topics/direct-mode-switch.md:11 | "start the watcher now, by the host row, … the host row's way names" | run-watcher |
| M3 | topics/foreman-start.md:6 | "start the watcher now …, by the host row, … the host row's way names" | run-watcher |
| M4 | topics/wakes.md:5 | "start it in the background by the host row `run-watcher`" | run-watcher |
| M5 | topics/watcher-lines.md:3 | "when the host row `run-watcher` says … the host row wins" | run-watcher |
| M6 | topics/watcher-lines.md:4 | "whatever the host row says … the host row's way names … the host row `run-watcher` says" | run-watcher |
| M7 | topics/host-heartbeat-t3code.md:11 | "(host row `run-watcher`)" (a T3 Code help page under topics/, not hosts/) | run-watcher |
| M8 | topics/session-start.md:3 | "Offer the host's way to move the session only where its reference marks it proved … What a fork can know is in the host's reference" | move-session |
| M9 | topics/seat.md:8 | "\"Alive\" is the host's reference" | list-sessions (its row says it tells "whether the seat's session is alive") |
| M10 | topics/retro.md:3 | also "delete your own scheduled task that the host row `run-watcher` armed" (the heartbeat pointer alone already satisfies guard (b)) | add run-watcher after heartbeat, by the rule |

Lines the strict search does not catch but that send the reader to a row's means. By the spec's
first bullet they are candidates; the Driver judges them:
- topics/grill-critic.md:5, "start it through the host's model parameter": model-at-start;
- topics/release-end.md:3 and :8, "the host's hand-back": driver-hand-back;
- topics/lost-silent.md:5, "then the host's hand-back with the line it prints", inside a resume text
  for a Driver: driver-hand-back.

Facts the host states, which stay as they are (spec):
- lost-restart.md:5 ("A death by the host");
- main-checkout.md:10, refusals-to-say.md:6 and release-chief-after.md:3 ("refused by the host");
- recovery.md:3 ("the host knows the session");
- allow-rules-more.md:7 and forge-permissions-say.md:3 ("the host's auto-mode …");
- trials.md:8's "the host's exact text", refused-push*.md and refused-rebase*.md;
- release-merged.md:8, init-tools.md:6, lease-steering.md:7, lost-outside.md:6, reload.md:3 and
  session-shell.md:16;
- batch-plan-mode.md:8 ("the host's Remote Control notice").

Note: griller-worktree.md:4 has its own row, `griller-in-worktree` ("A Griller in a worktree sends
its files by `SendMessage` to the seat's session"). It fits better than the spec's
`message-chief`, or `griller-in-worktree, message-chief` could name both. This is the Driver's call
within the spec's rule, not a user question.

## 5. Current byte figures and the measure after

`test_brief_bytes.py` today:
- cr-driver 11,200, release-driver 10,600, stack-driver 10,400, qa-driver 6,300;
- coder 4,100, conflict-resolver 4,000, debugger 3,700, inspector 4,500, investigator 4,000,
  verifier 5,500, spec-writer 3,100, spec-critic 2,900, board-griller 2,900, retro-critic 2,800,
  demo-explorer 2,900;
- chief-of-staff 26,000, griller 6,500, foreman 23,900.

I measured at this head (`pytest -s`, PYTHONPATH on the worktree's src; 18 passed):
- cr-driver 11,170, release-driver 10,571, stack-driver 10,385, qa-driver 6,300;
- coder 4,018, conflict-resolver 3,950, debugger 3,696, inspector 4,445, investigator 3,901,
  verifier 5,497, spec-writer 3,026, spec-critic 2,838, board-griller 2,837, retro-critic 2,738,
  demo-explorer 2,864;
- chief-of-staff 25,901, griller 6,446, foreman 23,839.

Row text today against the names line (claude host):
- Drivers: 3,311 against 195;
- chief-of-staff and foreman: 18,404 against 931;
- griller: 1,644 against 111.

Estimate after the change, before rounding. Each figure is today's measure, minus the rows, plus the
names line, plus about 30 bytes per card pointer:

| role | estimate | figure |
|---|---|---|
| chief-of-staff | about 8,430 + ~270 (pointers) = **~8,700** | 8,700 or 8,800 (≤ 9,000 holds, but the margin is only about 300 bytes) |
| foreman | 6,366 + ~280 = ~6,650 | 6,700 |
| cr-driver | 8,054 + 79 (Steering) + ~30 (cr-driver.md:5) = ~8,165 | 8,200 |
| release-driver | 7,455 + 79 = ~7,535 | 7,600 |
| stack-driver | 7,269 + 79 = ~7,350 | 7,400 |
| qa-driver | 3,184 + 79 = ~3,265 | 3,300 |
| griller | 4,913 + ~110 = ~5,020 | 5,100 |

The worker, review-step and critic figures must not move, and no worker card is touched.

## 6. Risks

- **Measuring against the wrong cards.** Running pytest with `uv run --project C:/Users/gaeta/Projets/chantier`
  imports the main checkout's `chantier`, so `skill_dir()` reads main's cards. Put the worktree's
  `src` first on `PYTHONPATH`, or use the worktree's own project, or the figures measure main.
- **Little room under 9,000.** The Chief of Staff lands at about 8,700, so terse pointers matter.
  Adding pointers to chief-of-staff.md beyond 4a pushes it toward the 9,000 bound.
- **Guard (b) fails on the misses.** It fails on M1-M9 unless they are fixed or exempted. The spec
  allows only the three 4c exemptions, so M1-M9 must be fixed. They fall under the same rule (spec
  4b, last paragraph) and are listed in the PR.
- **Guard (a)'s "both hosts".** Load every `hosts/*.json`: t3code is a third host with the same ids.
- **docs/protective-rules.md quotes card text.** B19 quotes sync-checkout.md "by the host's stop of
  their background task, never by PID", and C7 quotes direct-mode-switch.md "where the host row
  names the means". Putting the pointer inside those phrases makes the quotes stale. Putting it
  after them, or at the clause end, keeps them true. No test checks the quotes; `test_card_homes`
  checks only that the homes exist.
- **The quiz expects the host's stop.** `evals/quiz/cr-driver/floor-10-cr-driver-stuck-gate.json`
  expects "the host's stop of its task id". The Driver card keeps its pointer, so this is
  unaffected.
- **Old figure in the docstring.** No other code measures from the old brief figures; the
  "about 17 KB / 24 KB, 50 rows" in the spec is descriptive only.

## 7. Questions only the user can answer

None.

## 8. Evidence plan

- **Kind of change:** the CLI's output (brief files, one CLI line, one refusal text), card text and
  tests. There is no UI.
- **Before:** at `fc52f44a`, the `brief-bytes role=… bytes=…` lines above (all 18 roles), and the
  first lines of `brief chief-of-staff`'s `=== host rows: claude` section (53 rows whole).
- **After:**
  - the same `pytest -s tests/test_brief_bytes.py` lines, run with the worktree's src, showing the
    seven lowered figures and the 11 unchanged ones;
  - the names line from a generated `brief chief-of-staff`, `brief foreman` and `brief cr-driver`,
    and a `brief coder` still printing `end-turn-background` whole;
  - `chantier host <cap>` for each listed name (the new test);
  - the guard test passing;
  - `git diff --stat` showing `host.py`, `host_rows.py` and `references/hosts/` untouched.
- **Commands:** `just check` and `just eval-dry-run` (a change under `src/`). The long gate is
  waived in this stack (O-11, validated by CR-546).
- **Cannot be shown here:** a real steering session booting on the lighter brief and fetching a row
  with `host` at its moment. That waits for the next batch run.
