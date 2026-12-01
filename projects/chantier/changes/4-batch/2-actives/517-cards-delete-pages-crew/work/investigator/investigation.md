# CR-517 investigation

Base: worktree HEAD `5776b305` (= origin/main). Read-only on the worktree. Paths are under
`skills/chantier/references/` (a bare topic page name is in its `topics/`) unless they start with `docs/`, `hooks/`, `src/` or `tests/`
(`src/` = `skills/chantier/scripts/cli/src/chantier/`, `tests/` = `skills/chantier/scripts/cli/tests/`).

## Stops: decide before building

- **S1, byte ceilings.** The new rows and lines push 5 briefs over `test_brief_bytes.py`:
  chief-of-staff +1331, foreman +1091, demo-explorer +37, conflict-resolver +23, inspector +18
  (5 test failures; table in part 5). A role with `rows: null` (chief-of-staff, foreman) prints every
  host row (`src/commands/brief.py:311`, `_rows`). CR-516's spec says "The ceilings are
  never raised" (03-change-spec.md:175) and adds about 150 B and 100 B to those two cards. Shortening
  card lines cannot absorb 1.3 KB. CR-520, later in the stack, is what stops printing rows.
- **S2, protective rule N1** (part 3): the spec's table does not place it. At this base it is a stop;
  CR-516 stacked below resolves it.
- **S3, two t3code pages are orphaned** (part 1, row 3): the spec's 29 deletions cannot pass the tests.

## 1. Where the base no longer matches the specification

| # | Spec | Base | Effect / smallest change |
|---|---|---|---|
| 1 | §2, §3, §7: host maps have two keys, claude and copilot | `src/commands/help.py:23` `HOSTS = ("claude","copilot","t3code")`; `_forms` wants exactly 3 keys | "two keys" is stale: keep 3. Nine kept topics (allow-broad, allow-add, allow-add-lines, refused, remote, subagent-signs, auto-fix, turn-end, driver-silence) read `topics/host-claude-only.md` for t3code |
| 2 | §3: `host-claude-only.md` kept | its text (lines 3-4) speaks of Copilot only, and is what T3 Code reads too | pre-existing; nothing breaks. Kept readings with own t3code pages: compact, sessions, heartbeat |
| 3 | §1: 29 pages; §2 removes 22 topics | `topics.json` `host-configuration` and `host-allow-rules` map t3code to `topics/host-configuration-t3code.md` and `topics/host-allow-rules-t3code.md` | removing the topics orphans both: `tests/test_help_topics.py::test_every_topic_file_has_a_topic` fails. Delete them too (31) and place their rules (below), or keep the two topics |
| 4 | §4: 3 new rows (claude, copilot) | `hosts/t3code.json` exists; `tests/test_host_rows.py` wants the same capability list on all three, length `KNOWN` (50 → 53), and a proof heading per host | add 3 rows to `hosts/t3code.json` and 3 headings to `docs/proofs/t3code.md` before `## Other: configuration` (:306; after `surface-session-writes` :300). The spec gives no T3 Code means; no trial to cite: mark untested |
| 5 | §4 wording "the host's documented matching" | `test_host_rows.py::test_means_carry_no_history` bans `proved\|unproved\|documented\|untested\|trial` | reword the means (simulated: fails as written) |
| 6 | §2 triggers | `pr-extras` trigger still says "GitLab forms" after `pr-gitlab.md` goes (topics.json; same words in `cr-driver.md:33`, `release-driver.md:31`, `stack-driver.md:33`); `release-evidence` trigger still says "the announcement thread" | not covered by §2/§6: trim both |
| 7 | §5 grep for new `gh`/`glab`/host names | `topics/session-shell-p2.md:3` already holds `gh --repo`, `glab -R` | limit that evidence to added lines |
| 8 | §7 edits `tests/test_card_homes.py` | its `HOMES` names none of matrix, stack-run, checkpoints, worker-shell (answer #6: change only if still there) | no-op |
| 9 | §5 `stack-run` row | commit `f2035acc` added a paragraph to `topics/stack-run.md:5` after the spec (`release done:`) | not in the table; held by the CLI (part 4) |
| 10 | §5 row "worker-shell … English … the brief's language rule" | no such rule in `brief.py`, a worker card or the floor | see part 4 |

T3 Code rules that would leave with the two pages of row 3:
- `host-allow-rules-t3code.md`: P10 does not run, no `~/.claude/settings.json` allow rule is written
  (no other home found: t3code `allow-rules` row); approvals follow the thread's `runtimeMode`,
  inherited by `delegate_task` children.
- `host-configuration-t3code.md`: P10 off, runtime mode (same); role models (`models` row,
  `docs/hosts.md:45`); skills install (`skills` row); "A refused force push is reported like any
  refusal … branches must stay force-pushable" (no other home found); name no compacting command
  (`compact` row).

No t3code row or page points at any of the 29 pages or 22 topics.

Line anchors checked and still matching: `hosts/claude-code.md:4`; `topics/cr-ship.md:4,5,7,9`;
`cr-rounds.md:3`; `merge-recorded.md:7`; `stack-deliver.md:4`; `host-allow-broad.md:19`;
`host-refused.md:19`; `host-sessions.md:16`; `verifier-before-after.md:11`;
`verifier-description.md:6`; `verifier-scratch.md:9`; `review-step.md:5`; `verifier.md:32`;
`src/commands/permissions.py:28`; `docs/incidents.md:34,42,72,97`;
`tests/test_cli_stop.py:22`, `test_launch_modes.py:134`, `test_triage_moves.py:156,159`,
`test_help_topics.py:115`; the parentheses at `qa-driver.md:21`, `spec-writer.md:15`,
`inspector.md:22`; the lead-ins `foreman.md:38`, `griller-skill.md:31`, `retro-critic.md:23`,
`spec-critic.md:19`. Topic count here: 240, 218 after removing 22.

## 2. Pointers to the 29 pages and 22 topics (all tracked files; `topics.json` itself = §2)

| Pointer | Covered by |
|---|---|
| `docs/incidents.md:34,42,72,97` | §6 |
| `coder.md:27`, `conflict-resolver.md:21`, `debugger.md:18`, `demo-explorer.md:18`, `investigator.md:21`, `inspector.md:22`, `review-step.md:5`, `verifier.md:32` (worker-shell, verifier-images) | §6 |
| `cr-driver.md:33` (checkpoints, matrix); `release-driver.md:31`, `stack-driver.md:33` (checkpoints) | §6 |
| `hosts/claude-code.md:4`; `topics/cr-rounds.md:3`; `cr-ship.md:4,5,7,9`; `host-allow-broad.md:19`; `host-refused.md:19` (`help host-allow-not-add`); `host-sessions.md:16`; `merge-recorded.md:7`; `verifier-before-after.md:11`; `verifier-description.md:6`; `verifier-scratch.md:9` | §6 |
| `topics/stack-deliver.md:4` (`help stack-run`) | §6: topic kept |
| `src/commands/permissions.py:28` | §6 |
| `tests/test_cli_stop.py:22`, `test_launch_modes.py:134`, `test_triage_moves.py:156,159`, `test_help_topics.py:115` | §7 |
| `docs/protective-rules.md:204` | §5 last paragraph (part 3) |
| inside deleted pages: `host-auto-mode-trials.md:6`, `host-for-you.md:19`, `host-for-you-sessions.md:3`, `host-foreman-worktree.md:6`, `host-write-guard.md:16` | leave with the pages |
| `release-template.md:3`, `topics/release-notes.md:4`: `help release-evidence` for "the thread", whose format leaves with `release-thread.md` | **not covered** (the name resolves; the promise is false) |
| `pr-extras` / `release-evidence` triggers and the three Driver "Rare cases" lines | **not covered** (part 1, row 6) |

No hit in `hooks/`, the eval kit, the scenario or `docs/proofs/`. `spec-writer.md:15` "matrix" and
`tests/test_card_names.py:24` are false positives.

## 3. `docs/protective-rules.md`

One line only names one of the 29 pages:

- **:204, N1**, "A workaround the user allows for one batch's Foreman in a worktree is passed in their
  words, stays in that batch and never becomes a rule." Status `held`. Homes at this base:
  `topics/foreman-start-more.md` "pass their words as they wrote them and never turn them into a
  rule"; `topics/host-foreman-worktree.md` "never becomes a rule".
  **The table does not place it**: its `host-foreman-worktree` row places only "the Foreman's
  worktree check and its ask" (`foreman.md`, Start). Stop for the Chief of Staff.

The owner's note: the base is **not** repointed. `topics/foreman-start-p2.md` step 4 lacks the
sentence. CR-516 (below in the stack; its branch is still at `5776b305`) deletes
`foreman-start-more`, adds "A workaround the user allows for one batch (a Foreman in a worktree, for
instance) is passed to the Foreman in their words, never made a rule." to step 4 and updates N1
(its §3b). Once CR-517 sits on that, check that N1 cites `foreman-start-p2.md` only; the quoted
`host-foreman-worktree` span must be gone.

No other quoted span is broken by §6's edits (B17/C1, B18, P14, A19, A20 checked).

Cross-CR gap: "the Chief of Staff tells the user the impact (Write refused, no work or evidence) and
gives the For you block" is only in `foreman-start-more.md:5` (CR-516 deletes) and
`host-foreman-worktree.md` (this CR deletes).

## 4. Protective statements the §5 table neither moves, finds nor drops

| Page:line | Statement | State |
|---|---|---|
| `checkpoints.md:4` | commit message rule | table sends it to `cr-ship.md:4` (topic role cr-driver only): **release-driver and stack-driver lose it** |
| `checkpoints.md:5` | fold an unpushed checkpoint: stage by name, `--amend`, `note "r<n> folded into <sha>"` | **gone** (only the pushed case is kept) |
| `worker-shell.md:13` | repository and forge text in English, a ticket's comment, plan and demo in the ticket's language | **gone for workers** (only CoS, Griller, `pr-template.md:12`) |
| `worker-shell.md:14` | missing skill or tool is not a stop | home given is `concepts.md`, which is not in a worker's brief |
| `host-for-you.md:3-7` | the "For you" block | new line only in `chief-of-staff.md`; **griller** (a topic role) loses it |
| `host-for-you-sessions.md:9-13` | block for a new session on the main checkout (Worktree off, paste `/chantier:…`) | **no other home found** (the `/add-dir` step is in the claude `surface-session-writes` row) |
| `host-sessions-more.md:9-10` | a fork with no id of its own: the user says "you are a griller" | **no other home found** (`seat-p2.md:6` covers a fork with its own id) |
| `host-surfaces.md:5-6` | offer every option that fits, each with its condition | table: "unproved options, nothing protective"; its twin `options.md` is deleted by CR-516 |
| `host-configuration-copilot.md:11-14` | branches stay force-pushable; an unwatched session may stop on a prompt | table maps this page to "the message limit", which it does not hold; "recommend none" fits `allow-rules` |
| `direct-mode-p3.md:4` | in direct mode only your Drivers count as running, not your session | **no other home found** |
| `merge-stack-gitlab.md:3,5` | next MR mergeable once GitLab shows it so (rebase = restack); only the bottom MR joins the train; else say it is recorded once the train merges, read at next report | only "recorded once it reads merged" is moved |
| `release-thread.md:3` | the thread's three posts and tone | only "no agent posts it" is placed |
| `stack-run.md:5` | `release done:` send the note before any readiness ask | not in the table; held by `src/status/due.py:115` (no ask while held PRs are drafts) and `:151-157` (the printed action) |

Held elsewhere although the table is silent (no action): auto mode's recorded refused command
(`refused-push*.md`); missing route rule (`refused-push-route.md`); body from a file
(`pr-gitlab.md:3`, held in `session-shell-p2.md`); evidence upload and UNVERIFIED (`pr-template.md`,
`closing.md`); `cr-proof` pointers (`cr-driver.md:14`, `cr-handback.md:8`); direct-mode leases and
escalation (`lease*.md`, `escalation.md`); release and fix grants (`hosts/claude-code.md:156`);
images (`pr-images.md`, `verifier-before-after.md`); write guard rows; surface notice to direct mode
(`batch-plan.md:5`).

## Files, entry points, smallest change

- Delete the 29 pages (31 with S3); `topics.json` per §2, plus the two trigger trims.
- `hosts/{claude-code,copilot,t3code}.json` (3 rows each; claude `start-foreman` +2 means),
  `docs/proofs/{claude-code,copilot,t3code}.md` (3 headings each, with `Mark:` and `Card row:`),
  `hosts/claude-code.md` (line 4 and §5's sentences).
- Cards: the six worker cards, `verifier.md`, three Driver cards, `qa-driver.md`, `spec-writer.md`,
  `chief-of-staff.md`, the lead-ins of part 1; topics of part 2 plus `session-shell-p1/p2.md`,
  `retake.md`; `forges/gitlab.md`; `incidents.md`; `src/commands/permissions.py:28`;
  `docs/protective-rules.md`.
- Tests per part 5.

## 5. Tests, and a simulation

Run on a `git archive` export, not the worktree, `NO_COLOR` unset (the export and the two scripts
were first made in the host's scratch folder, against my card; the scripts are now beside this file,
the exports removed):
`uv run --locked --group dev --project <copy> pytest -q -n auto --dist worksteal -p no:cacheprovider`.
Unchanged base: 2967 passed, 19 skipped, 3 failed, 145 s. The 3 are export artifacts (no `.git`,
BOM check): `test_allow_rules[dev]`, `test_roles_data::test_write_prints_each_committed_wrapper…`,
the `test_plugin_files` BOM test. Prototype (rows on three hosts, §6 card lines, 29 deletions, §2;
no test, doc or pointer fix; `sim.py` then `del.py` beside this file, each takes the export's root):
2947 passed, 23 failed, so 20 real:

| Failing test | Change that touches it |
|---|---|
| `test_host_rows` ×9 (KNOWN, "documented", proof headings on three hosts) | §4 |
| `test_brief_bytes` ×5 | §4 rows, §6 lines (**not in §7**, S1) |
| `test_launch_modes::test_the_four_skills_hold_one_launch_paragraph` | `worker-shell.md` deleted |
| `test_triage_moves::test_every_role_is_told_to_keep_its_shell_out_of_cr_folders` | `worker-shell` topic gone (KeyError) |
| `test_cli_stop[worker-shell]` | same |
| `test_help_topics::test_every_topic_file_has_a_topic` | S3 |
| `test_help_topics::test_every_topic_a_line_names_exists` | `permissions.py:28` (names in `src/`: 21 → 20, `MIN_NAMED` 19 still holds) |
| `test_plugin_files::test_skill_and_references_links_resolve` | `docs/incidents.md` |

`test_help_topics.py:39` resolves topics for claude and copilot only (pre-existing; check t3code by
hand).

Brief bytes, base / ceiling → prototype:

| Role | Bytes | Role | Bytes |
|---|---|---|---|
| chief-of-staff | 24476/24500 → **25831** | foreman | 22692/22700 → **23791** |
| conflict-resolver | 3871/3900 → **3923** | demo-explorer | 2785/2800 → **2837** |
| inspector | 4336/4400 → **4418** | cr-driver | 11090/11100 → 11042 |
| release-driver | 10465/10500 → 10469 | stack-driver | 10279/10300 → 10283 |
| qa-driver | 6220/6300 → 6273 | coder | 3939/4000 → 3991 |
| debugger | 3617/3700 → 3669 | investigator | 3822/3900 → 3874 |
| verifier | 5448/5500 → 5470 | spec-writer | 2933/3000 → 2999 |

Under their ceilings: griller 6441/6500, spec-critic 2838/2900, board-griller 2837/2900,
retro-critic 2738/2800. The two prototype lines in `chief-of-staff.md` are about 256 B; rows and
`start-foreman` lines about 1.1 KB. The cr-driver, release-driver, stack-driver margins are 31 B or
less: recount with the real wording, and after CR-516.

## Risks

- Values measured from changed sizes: `KNOWN` (50), the brief ceilings, `MIN_NAMED` (19), the topic
  count (240).
- CR-516 overlap, conflicts likely: `chief-of-staff.md`, `topics.json`, `docs/protective-rules.md`,
  `test_help_topics.py` (516 adds a test that every `help <name>` pointer resolves),
  `test_launch_modes.py`, `test_card_homes.py`. Recheck parts 2 to 5 after restacking on it.
- `session-shell-p1.md` is titled for Drivers and steering shells and allows bounded sleeps and
  background tasks: the worker line "no `sleep` and no background task" must be there and plain.

## Questions

For the Chief of Staff (to the user only if the approved scope changes, answer #7):
1. S1: raise ceilings, shrink or defer the rows, or order CR-520's change first?
2. S2: confirm N1 is CR-516's to place, CR-517 stacked above it.
3. S3: delete the two t3code pages and put their rules in the t3code rows, or keep two topics?
4. Part 4: which bold lines are kept, and which are knowingly dropped?

None the user alone can answer beyond that.

## Evidence plan

Kind: cards, host data, one CLI comment, tests. Nothing visual, no screenshot. `hooks/`, `types/`
untouched: no `just mod`.

| Proof | Before → after |
|---|---|
| `help`; `help <name>` for each of the 22 | listed → absent; each prints `no topic <name>` (240 → 218 topics) |
| `help host-allow-broad --host copilot`, `--host t3code` | both print `host-claude-only` |
| `help session-shell`; `help --for coder` (and verifier) | new worker lines and `pr-extras` for verifier |
| `host allow-rules`, `host auto-mode`, `host windows-powershell-args`, each on three hosts | none → the row, marked untested |
| `pytest -s tests/test_brief_bytes.py` | figures above → figures at the head |
| repo grep of the 29 file names and 22 topic names, outside `docs/proofs/`; grep of `docs/protective-rules.md` | hits of part 2 → none stale; N1 on its new home |
| grep of **added** lines for gh, glab, GitHub, GitLab, Claude, Copilot, T3 | none outside host and forge files |
| `just check` (NO_COLOR unset); `just eval-dry-run` (`permissions.py` is under the CLI's `src/`) | green at the pushed head |

Long gate: waived (O-11, stack), validated by CR-521. The PR carries the §5 table, updated with
part 4's outcomes, and names the three kept Copilot pages. Cannot be shown: that the new rows' facts
hold on Copilot or T3 Code (untested).
