# CR-708 investigation (base 8558425a, CR-706; nothing implemented)
Smallest change: a `chief-of-staff` role in data, card and skill; a brief that works at the surface root; `watch --surface`
(a seatless watcher of the Board's `board` topic); one read command for the whole surface; three new events in a board field
of their own; the relay wording; one shared D34/D35 rule; docs, host rows, tests. No new page, seat, record key or channel.
Two successive Coders: A (data, watch, read), then B (role, words, docs).
Risk "Audit reads the new role as the Site Manager"
Risk "Ask text reaches the read-only key"
Risk "Told once: dedupe and memory"
Risk "Sizes and counts other code pins"
Risk "Files at the length limit"
Risk "Surface read and links"
Risk "Criteria that need a live session"
Questions for the user: open: none

Paths: `<cli>` = `skills/chantier/scripts/cli/src/chantier`, `<tests>` = `skills/chantier/scripts/cli/tests`.

## Files and entry points

### Slice A (first Coder): surface events, read, watch
- `<cli>/board/`: new module (e.g. `surface_events.py`) for end of batch, budget exceeded and ask. Call it in
  `state._project_state` (state.py:187, where the `BatchRecord` is in hand; closed batches from `history`) and put the
  result in `state.project_line` (state.py:272) beside `needs_you`, never inside it (`needs.py` KINDS stays four).
  Block, question, approval and merge are the `needs_you` entries as they are. The revision in `api/topics._board`
  hashes `projects`, so it moves by itself.
  Reuse `rails.over_budget` and `releases.over_amount`. Read the last cost written, refresh none.
- `<cli>/board/reads.py` `for_read_key`: strip the ask texts (see the risk).
- New `<cli>/forge/watch_surface.py` subclassing `SeatlessWatch` (`watch_seatless.py`); flag in `declare/watch.py`,
  dispatch in `forge/watch_cmd.watch` (today `Repo.find()` first). `forge/feed.py` `LinkFeed` hard-codes the `events`
  topic: give it the topic and its args. Own lock name in `forge/lock.py`, so that `watchers()` and `status` never
  take it for a Site Manager's or Foreman's watcher. `autostart.watch_command` prints the restart command.
  Idle: none while any project's batch runs, or is paused with an open PR (D21); else the seatless 2 h.
- Surface root without `--project`: `core/repo.py` `SurfaceChoice`. `help` and `host` already work there (they catch
  it). The brief, the watch, the surface read and the seat read need a path that does not raise, and they ignore
  `--project` (C13). Keep one helper for it; B's brief uses it.
- New read command (no `surface` command exists today): every project from the recorded files, with or without a
  Board (D14, D31), the same data as "All projects" plus the three events, each item with title, link and session.
  Register it in `commands/registry.py` GROUPS; check `core/remote_wire.py` NEVER_REMOTE (`watch` is in it).
- Told memory: one file per session key under the surface's `.git/chantier/`. Keys: the `needs_you` keys;
  `end:<project>:<batch>:<sorted CR ids>`; `budget:<project>:<batch>:<amount>`; `ask:<project>:<batch>:<id>`.
- Tests: new `<tests>/test_watch_surface.py` with `watch_fakes.py` (fake Board and clock: C10, C11, C12, C25, C28,
  C29, C35), `test_board_needs.py` (C26), `test_board_read_key.py`. Few and parametrized.
- Text: `CONSTITUTION.md` sections "The scope of the CLI...", "No setup, the files written...", "The Chantier Board",
  "The forge reader", "The watchers", "`open`, `preflight`, `brief`: a declared planning surface", "`brief`";
  `docs/server-api.md` (the new field, and what the read key does not get).

### Slice B (second Coder): role, words, docs
- `skills/chantier/roles.yaml`: `chief-of-staff` (steering, `first: null`, writes none, started_by user, in no other
  `started_by`; C14). The CLI knows roles as data: prefer an optional field (validated in `<cli>/roles_data.py`,
  FIELDS/OPTIONAL, unknown keys are refused) to a third named exception.
- New `references/chief-of-staff.md` (short) and `skills/chief-of-staff/SKILL.md` (launcher `--print` only, no
  `--project`). Lists: `scripts/install_t3code_skills.py` (SKILLS), `scripts/version.py` (TARGETS),
  `.github/plugin/plugin.json`, `docs/hosts.md`. `.claude-plugin/plugin.json` has no skills list (the spec names it).
- `<cli>/commands/brief.py` (368 lines): surface path before `Repo.find`; stop in a code checkout that declares a
  surface (reuse `commands/declared_surface._clones`, D25); stop with `/chantier:site-manager` in a project with no
  surface. Title D17 through `commands/session_title.py`, `topics/titles.md`.
- D33 and reload: `topics/reload.md`, `seat.md`, `watcher.md`, `board.md`; `hooks/register.tsx` ROLE_SKILLS (l.27),
  WHO (l.28) and `register.test.tsx` (l.207, l.1103-1135). Then `just mod` (C8).
- Messages and relayed agreements: `topics/routing.md` (three prefixes, both closing sentences); `site-manager.md`
  (the yes-in-this-turn asks, item 6 on models, direct-mode asks); `concepts.md` near l.83 (one sentence: merges and
  releases excepted). `floor.md` unchanged. `topics/refused-push-site-manager-more.md`: drop "in direct mode" (a
  refused push must be an ask in Foreman mode too, or the watch cannot tell it). Router skill offers both roles.
- D34/D35 (C46, C47): one place only, e.g. a new help topic (`topics.json`) holding D35's two lines verbatim plus
  D34's phone/pushed-page/no-key details. One citing line in: `site-manager.md`, `chief-of-staff.md`, `griller.md`,
  `griller-skill.md`, `issue-griller.md`, `researcher.md`, `foreman.md`, the Driver cards (`cr-`, `stack-`,
  `release-`, `pruning-`, `qa-`, `demo-driver.md`) and the ask formats (`topics/ask-lines.md`, `stack-asks.md`).
  Test: one parametrized case over that list (beside `<tests>/test_card_homes.py`).
- Host rows `references/hosts/{claude-code,t3code,copilot}.json`: add the role to set-own-title, list-sessions,
  message-session, session-link, own-session-id, run-watcher, ask-questions, message-limit, compact,
  reload-after-compact, skills, load-skill; all untested for it (C39), with `docs/proofs/*.md`.
- Docs: `docs/multi-project.svg` + `-texts.md`, shown in README.md and `docs/planning-modes.md` (also "What runs
  where", "Two sessions on one surface"); use-cases.md, protective-rules.md, chantier-web.md, hosts.md,
  agents-and-models.md. `evals/quiz/chief-of-staff/` new, cases in `evals/quiz/site-manager/`;
  `evals/kit/quiz.py` entry map (about l.285-296); `evals/kit/behaviour.py` (see the risk).

A's commands are named by B's card and role data, hence A first. A is testable alone.

## Risks

### Audit reads the new role as the Site Manager
`evals/kit/behaviour.py` maps the skill name `chantier:chief-of-staff` to `site-manager` (CHIEF_SKILLS l.69-72,
`skill_role` l.391), the file `skills/chief-of-staff/SKILL.md` to `SKILL.md:site-manager` (`card_names` l.287), and a
previous results role `chief-of-staff` to `site-manager` (`regressions` l.670). All three are wrong once the new role
exists. The spec's test, "a transcript a batch's record names", cannot be applied there: the tool reads no record and a
closed record keeps no transcript. Old and new load the same skill name and `brief chief-of-staff`, so tell them apart
by a marker only the new role's loaded skill or brief holds; rename in `regressions` only when the previous file has no
`site-manager` role. The existing fixtures (`behaviour-fixture/`) must keep reading as Site Manager. The `cost` tool
needs nothing: it types rows from `chief_transcripts`, and the new role takes no seat.

### Ask text reaches the read-only key
The `board` and `project` topics are open to the public read-only key; `reads.for_read_key` only rewrites `local_url`.
Today only `asks_unread` (a count) is served. Ask texts can hold local paths (study report paths from
`status/judge_words.py`), so they must be removed for that key, on every route (`api/push.py`, `api/ops.py`).

### Told once: dedupe and memory
- An ask has no kind, only text. Drop an ask as a repeat only when the matching event exists (same CR `needs_you`
  entry, or budget); else a `question` with no wait (long gate not written down) or a budget warning is never told.
  `ready-to-merge` repeats a merge entry; `pr-in-draft` and `findings-ready` have none (`board/crs.py` to_review).
- Informing lines and `delivery final, not due` asks are not told (`topics/ask-lines.md`, `stack_final.py`).
- Keep told keys that are still open (cleared and back is a new occurrence) but prune nothing for a project that could
  not be read. At first start, mark already-closed batch ends and already-read asks as told.
- A batch closed between two reads loses its asks (closed records keep none); only its end is required.

### Sizes and counts other code pins
- `<tests>/test_brief_bytes.py` BRIEF_BYTES: a new `chief-of-staff` figure, raised figures for every card that gains
  the D34/D35 line; `test_brief.py` (UNWRAPPED, `_world`, ROLE_COUNT). C22 says the Site Manager's brief grows only
  by the relay and message lines; D34 (added later) adds its one citing line: say so in the PR with both sizes.
- `test_help_topics.py` TOPICS_TOTAL 402_700 and REFERENCES_TOTAL 760_100.
- 22 roles becomes 23: `test_roles_data.py` (AGREE l.24, STEERING, ROLE_COUNT); `test_host_rows.py` (EXTRA_ROLES,
  asserts "six" in the `skills` row; MAX_MEANS 4, MAX_LINE 160, no "untested" word in means).
- "six skills" becomes seven: README.md:314 and :343, CONTRIBUTING.md:61, docs/hosts.md:49,
  docs/tutorial-claude-code.md:33, justfile:102, hosts copilot.json:68 and :83, t3code.json:72, the docstring of
  `install_t3code_skills.py`, and claude-code.json:72 ("three role skills").

### Files at the length limit
400 lines is the cap (`test_code_targets.py`), and `rails.py`, `core/records.py`, `forge/watch.py`, `commands/crs.py`,
`commands/orders.py`, `status/views.py` are at it: add in new modules, or move lines out first.

### Surface read and links
- The Board's `_seat` gives title and env only. The read must also give each seat's session id and link, or the new
  role cannot find a Site Manager by seat, message it or link its conversation. Keep them out of the read key's data.
- A Board page address is `?p=<project>&v=batch&b=<batch>` (`clients/web/js/core/router.js`): no page per CR, no key,
  so it opens only in a browser that already holds the key. Order stays forge, Board page, folder path (D26).
- `events.wake_every` is read from a project repo today (`read_wake_rules`); at a surface root read the surface's
  own configuration, never one project's.

### Criteria that need a live session
C36 asks a measured wake cost and context size. It needs a real session of the new role on the worktree's plugin
(the installed plugin runs the main checkout). A Coder cannot open a user session; a short headless session with
`--plugin-dir` on a made-up surface is the way to try. If it cannot run, say so; give no estimate as a measure.
C17-C19 and C27 are after the merge.

## Questions for the user
open: none (the spec's critic pass is applied whole; what remains above is the implementer's to settle and report).

## Evidence plan
Kind of change: new CLI behaviour, a new board field, a new role and card text, one new diagram.
Before = base 8558425a; after = the PR's head.
- CLI, before and after, on a made-up surface of two projects under `work/scratch` (paths and names fictional):
  `brief chief-of-staff` at the root, in a project folder, in a declaring checkout, with no surface (C13; before:
  unknown role); the surface read; `watch --surface` output for one case per source. Text in the PR, no image.
- Tests: the watch and board cases above (C10-C12, C26, C28, C29, C35), D34 citation test (C46, C47), role and host
  row tests, `just roles` (C31), `just mod` (C8), `just check-changed 8558425a`; CI jobs, the ubuntu scenario and the
  Windows `gate CR-708 scenario` when on top of the stack (C16, C21).
- Brief sizes before and after from `test_brief_bytes.py` for every role that changes (C22).
- Quiz criteria (C15, C30, C40, C41, C44, C45) are shown only by a graded run: `just eval-dry-run` checks the
  plumbing, no answer. Run `just quiz chief-of-staff` and the new `site-manager` cases (`--case`), capped with
  `--max-usd`, saved with `--save`; it spends money (`evals/README.md`, "The situation quiz"), so the PR gives the
  cost. Not run means said as not run.
- Screenshot (per `.agents/guidelines/screenshots.guidelines.md`): one capture of `docs/multi-project.svg` rendered
  alone at 2x (C20); new file, so no before. No Board screenshot: no page changes (C26 is a test). The watch's output
  is plain text.
- C36 as in the risk above.
- Cannot be shown before the merge: host behaviour on claude-code, t3code and copilot (C17-C19, C27), phone opening
  of links in a real conversation, and that a live agent follows the D35 lines.
