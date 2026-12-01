# Wake the steering session when a batch PR turns conflicting

One Driver, one PR, in the next batch. Code read: `main` at `5776b305` (chantier 0.15.1). Short
forms: `src/` is `skills/chantier/scripts/cli/src/chantier/`, `tests/` is
`skills/chantier/scripts/cli/tests/`, `refs/` is `skills/chantier/references/`. Issue: none.
Order: this CR edits `hub/batch_prs.py`, `hub/watch_lines.py` and the watcher page of the cards that
CR-535 (the hub's missed-merge safety net) edits too, so the Chief of Staff declares it
`after: CR-535` (answers, 8).

## Goal

In the owner's terms (answers, 1): a PR of the running batch that stops being mergeable because it
conflicts with its base must not go unnoticed. Today the forge hub tells the steering session of
three things only (a merge the record does not hold, a CI turning red on a PR ready to merge, a
wait the forge shows met). The board's PRs page already classes a PR "conflicting" (`board/prs.py`,
`why_not`), but nothing is journaled, so no watcher wakes. The owner asked for "monitorer quand une
PR devient en conflit pour réveiller le driver pour qu'il le rebase" (`intake/request.md`).

After this CR: the hub appends one journal line when the forge shows an open PR of the batch in
conflict with its base; the steering session's watcher carries it and wakes the session like a red
CI; the session has the CR's Driver rebase the branch by the route that exists (rebase only,
`--force-with-lease`, the CR's own branch).

## What the code does today (read at `5776b305`)

- `hub/batch_prs.py`: `BatchPrs.judge` reads the batch's PRs through the connectors and calls
  `events_of(d, withpr, forge)`, which builds the rows with `prs.rows_of` (the one function the
  PRs page and the hub both judge with) and returns `journal.merged_events(...)` plus one
  `journal.red_event(...)` per row whose CR is ready to merge in the record, whose PR is `open` on
  the forge, whose `checks` are `failing`, with a `head`.
- Each row already carries `conflicting` (`prs.row_of`), from the connector's facts:
  `connectors/github.py` `github_state` sets `conflicting` to `mergeable == "CONFLICTING"` and
  `checking` to `mergeable == "UNKNOWN"` (or no checks yet) for a live PR (open or draft);
  `connectors/gitlab.py` `gitlab_state` sets `conflicting` to the MR's `conflicts` field and
  `checking` while `detailedMergeStatus` is `CHECKING` or `UNCHECKED`. No new field is read: the
  forge query is unchanged.
- `hub/journal.py` `append` skips an event whose duplicate key is already in the journal (the key
  is each type's `Entry.key` in `hub/schemas.py`; `checks-red@1`'s is `("checks-red", batch, cr,
  head)`), so the hub, which keeps no memory of what it told, writes each red CI once per head.
- `hub/schemas.py` holds one `Entry` per published type (model, wake rule, text, duplicate key,
  example); `hub/schemas.json` is the shipped JSON Schema of each (`just journal-schemas` adds an
  entry, never changes one; `tests/test_event_types.py` fails when the two differ).
- `hub/watch_lines.py` `FOREMAN_TYPES` is the list of lines the Foreman's watcher reads for its
  batch: `merged@1`, `checks-red@1`, `wait-cleared@1`, `msg@1`. The Chief of Staff's watcher reads
  every line addressed to the project.
- The cards: `refs/topics/wakes-forge.md` (read by the Foreman and the Chief of Staff, in direct
  mode too) says what each `forge saw …` line asks; `refs/topics/watcher-events-p1.md` is the Chief
  of Staff's reading of a watcher's lines; `refs/routing.md` row "Chief of Staff → Foreman" names
  the `checks red <cr> <pr> at <head7>` relay.

## What changes

### 1. The hub judges conflicts (`src/hub/batch_prs.py`, `src/hub/journal.py`)

`events_of` also returns one conflict event for each row that meets all of (answers, 3 and 4):

- the CR's record state is not ended (`core/ended.py` `ENDED`: merged, cancelled, abandoned); the
  `withpr` dict already carries it as `state`;
- the forge shows the PR `open` or `draft` (a draft is a PR a stack's upper CRs hold, and the one a
  merge below leaves in conflict), and `conflicting` is true;
- the forge gives a `head` (as for the red CI; none, no line).

Not required, unlike the red CI: the CR being ready to merge in the record. A `working` CR's PR
conflicts too, and it is told. Only the followed batch's own PRs are read, as today (`followed_batch`
and the interests): no PR of another batch or project.

A state the forge has not computed yet writes no line: GitHub `UNKNOWN` and GitLab `CHECKING` or
`UNCHECKED` make `conflicting` false and `checking` true in the connectors, so such a PR gives no
event this cycle and is read again at the next, with no guess and no fallback (answers, 4).

`journal.py` gets `conflict_event(batch, cr, pr, head)`, beside `red_event`. The event is built
exactly as `red_event` is: type `pr-conflicting@1` (name: see question 1), payload `batch`, `cr`,
`pr` (the CR's recorded link, as `red_event` carries it), `head`.

### 2. The published type (`src/hub/schemas.py`, `src/hub/schemas.json`)

A new published type, `pr-conflicting@1`: model `PrConflicting1(Payload)` with the four fields of
`ChecksRed1` (`batch: str`, `cr: CrId`, `pr: str`, `head: Sha`), wake rule `True` (it wakes a
watcher, answers 6), a text function, a duplicate key and an `example`. The JSON Schema is added to
`hub/schemas.json` by `just journal-schemas`, never by hand. `checks-red@1` and every published
type stay as they are.

- Duplicate key: `("pr-conflicting", batch, cr, pr, head)`: one line per PR and head, as
  `checks-red@1` is one per head (answers, 4: "keyed on the PR and its head sha"). A head that moves
  while the PR still conflicts is a new line; the same head is told once. See question 2 for the
  one case this does not tell.
- Text (the sentence the server gives as `text`, and the watcher prints), in the shape of
  `red_text`: `forge saw conflict: <cr> <pr> at <head7>, in conflict with its base; for the steering
  session: have the CR's Driver rebase it (help wakes-forge), record nothing`. The head is cut by
  the same `SHA_SHOWN` as the red CI's.
- Audience: `["project"]` like the hub's other lines (no change to `journal.audience` rules).
- The hub writes it with source `hub`, through the one append function, in the same append as the
  cycle's other events; a payload the model refuses is set aside and named in the entry's
  `skipped:` error (`journal.set_aside`), as today.

The board's PRs page (`board/prs.py` `answer`) appends only `merged@1`, as today: it shows the
conflict on its row and writes no conflict line. The board's open-PRs state (`board/overview.py`,
`ready`, `red`, `working`) is unchanged.

### 3. The watchers (`src/hub/watch_lines.py` and the lines that name it)

- `FOREMAN_TYPES` gains `pr-conflicting@1`: the Foreman's watcher reads, for its batch, the new
  line as it reads a red CI, and it wakes the Foreman (answers, 2 and 6: a block of the watcher, not
  a timer; the `events.wake_every` and quiet rules are unchanged).
- The Chief of Staff's watcher reads it as every addressed line, and tells it by its `text`; no
  code change there beyond the type being published.
- The prose that lists the Foreman's lines says "merge, red-CI, wait-met" in `hub/__init__.py`,
  `hub/watch.py`, `declare/watch.py` (its watch declaration text), `tests/test_watch_foreman.py`
  (its docstring) and the comment of `FOREMAN_TYPES`: each becomes "merge, red-CI, conflict, wait-met"
  (or the same in the words of that line), so none is left false.

### 4. What the steering session does (cards: `refs/topics/wakes-forge.md`, `watcher-events-p1.md`, `routing.md`)

Cards only; the CLI decides nothing about it (`AGENTS.md`: a card says what the role judges, the CLI
refuses and advises). On `forge saw conflict: <cr> <pr> at <head7> …` (answers, 2 and 5):

- Record nothing, send nothing to the user for it (the user's yes is not needed to rebase: it is the
  Driver's own work on its own branch).
- Foreman mode: the Foreman has the CR's Driver rebase the branch by the existing route, the one
  `help merge` uses for `rebase: <merged cr> merged`, with this reason: a `working` CR gets the
  note `[foreman→driver <cr>] note rebase: PR in conflict at <head7>`; a `ready` or `blocked` one is
  taken back, `take <cr> --note "rebase: PR in conflict at <head7>"` (`help take-back`); a CR of a
  stack goes to the stack driver by `take stack --note "rebase: <cr> in conflict"` (`help
  stack-restack`). Rebase only, `--force-with-lease` through `chantier push`, the CR's own branch;
  a refused rebase or push goes to the Chief of Staff's settles-alone routes as today
  (`help refused-push`).
- Direct mode: the Chief of Staff is the steering session and does the same itself.
- If a rebase is already running on that CR (the silent restack after a merge, `help merge`,
  `help merge-stack-ready`: a `rebase:` note sent or a take with a `rebase:` note since the merge
  that moved the base), the session notes the line and sends nothing.
- The Chief of Staff settles no conflict's content: a Driver that cannot resolve it hands back
  `blocked` as today and the existing routes follow.
- The Chief of Staff in Foreman mode, with `foreman watch: running`: the line is the Foreman's; it
  tells the user nothing and sends nothing, as for a merge, a red CI and a wait met. With
  `foreman watch: not running`: it sends the Foreman `conflicting <cr> <pr> at <head7>`, as it
  relays `checks red`. `refs/routing.md`'s row "Chief of Staff → Foreman" gains that message with
  the same condition as `checks red` (relayed only while the Foreman's watcher is not running;
  the Foreman records nothing for it, and with its watcher running it hears the line itself).
- `refs/topics.json`: the `wakes-forge` trigger adds "a `forge saw conflict` line"; the topic's
  readings are unchanged. No change to a role's card, brief or `roles.yaml`, so the brief-size
  bounds of `tests/test_brief_bytes.py` hold untouched (the changes are in topic pages read on
  demand).

### 5. The documents that list what the hub appends

- `AGENTS.md`, the forge-hub paragraph: the list "one line per merge the record does not hold, per
  CI turning red on a PR ready to merge and per wait of that batch's CR that the forge shows met
  (`wait-cleared@1`), and nothing else" becomes false and is edited to add "per PR of that batch that
  the forge shows in conflict with its base (`pr-conflicting@1`)"; the Foreman's watcher's
  sentence ("it reads only that batch's `merged@1`, `checks-red@1` and `wait-cleared@1` lines")
  adds `pr-conflicting@1`. Nothing else in `AGENTS.md` changes (the hub still reads no new forge
  field, runs no git, messages no agent, and a Driver still never watches the forge).
- `docs/planning-folder.md`: the event journal's lead sentence ("a merge the record does not hold, a CI
  turning red on a PR ready to merge"), the `type` row's list of types, the audience paragraph (the
  hub writes it) and the "Wakes a watcher" table (a row `pr-conflicting@1`, the hub, yes).
- `docs/server-api.md`: the `events` topic's lines are the journal's; where the page lists the
  published types or the hub's lines, the new type is listed with the same words as for
  `checks-red@1` (where it lists none, nothing is added: the Driver reads the page and says which).
- `docs/forge-connectors.md` (the `batch` provider: it judges the batch's PRs and journals a
  merge, a red CI, and now a conflict), `docs/surface-server-texts.md` and `docs/surface-server.svg`
  (the hub box's line "appends journal lines: a merge, a red CI, a wait met" becomes "a merge, a
  red CI, a conflict, a wait met", in both files, kept equal), `docs/hosts.md` and
  `refs/topics/host-heartbeat.md` ("wakes it on a merge, a red CI or a met wait": add a conflict).
  `docs/proofs/claude-code.md` is a dated proof and is not edited.

### 6. GitLab (answers, 7)

The same, with the connector's own field: `gitlab_state` already reads `conflicts` and holds
`conflicting` false while the merge status is `CHECKING` or `UNCHECKED`, so the line is written for
GitLab by the same code. The Driver cannot prove `conflicts` on a real MR in this CR (no stand-in
test for a forge: the tests replace `connectors.read` with prepared facts, as they do for GitHub).
The PR's Known gaps therefore says "GitLab conflict reading not proved on a real MR" unless the
Driver proves it; the line stays written for both forges.

## Decisions of `02-answers.md`, where each lands

1. The owner's ask, the hub and the server watch for a PR turning conflicting, the steering
   session is woken, its Driver rebases: Goal, Parts 1 to 4.
2. The steering session's watcher is woken, as for `checks-red` (the Foreman's, or the Chief of
   Staff's in direct mode); the hub never messages an agent, a Driver never watches the forge; the
   session reaches the Driver by the existing route: Part 3 and Part 4.
3. Every open PR of the followed batch that the record holds neither merged, cancelled nor abandoned,
   drafts included, no other batch or project: Part 1.
4. One line per episode on the same head, keyed on the PR and its head sha, as `checks-red@1`; an
   uncomputed state writes nothing and is read again: Parts 1 and 2 (and question 2).
5. What the session does: rebase by the existing route, a refused one to the settles-alone routes, a
   silent restack already running is noted and nothing is sent, no conflict content settled by the
   Chief of Staff: Part 4.
6. A wake, a block of the watcher and not a timer: Part 2 (wake rule) and Part 3.
7. GitLab with the connector's own field; if the read cannot tell, Known gaps and GitHub only; no
   stand-in test: Part 6.
8. Order after CR-535: header.
9. One field already read, no new forge call, parametrized tests in the existing files, `AGENTS.md`
   edited only where its list becomes false, the published API's docs and the planning-folder doc
   list the line: Parts 1, 5 and Evidence.

## Out of scope

- A Driver watching the forge itself, any merge, and the Chief of Staff settling a conflict (the
  intent's own list).
- Any new forge call or field, a change to `connectors/` (the facts already carry `conflicting`), and
  a timer or heartbeat that makes the hub read while no client is subscribed.
- A change to `checks-red@1`, `merged@1` or any published type; a `pr-conflicting@2`.
- The board's open-PRs states and the web client (no screenshot is owed: no pane or `STATUS.json`
  field changes).
- A line when a conflict clears; the hub tells what the forge shows conflicting, not what stopped.
- Any change to a role's card, a brief, `roles.yaml` or an agent file.

## Evidence

Tests, parametrized, offline (`connectors.read` replaced, no test reaches a forge or sleeps), in
the existing files, within `just test`'s 30 s allowance:

- `tests/test_forge_hub.py`, a case in `CYCLES` for each (the `World` of `tests/forge_world.py`
  with `conflicting` true and a `head` in the PR's facts):
  - a conflicting `open` PR writes one `pr-conflicting@1` line for its CR, once over three cycles
    with the same head; a second head writes a second line;
  - a conflicting `draft` PR of a `working` CR writes one (no readiness needed);
  - a PR the forge shows `checking` (not conflicting) writes none, and writes one at the cycle that
    shows it conflicting;
  - a CR the record holds merged, cancelled or abandoned writes none; a PR with no `head` writes
    none; a merged or closed PR writes none;
  - the red CI and the merge cases keep their expected lines (no change to them); a PR that is both
    failing and conflicting gets both lines;
  - the conflict lands in its own project's journal only (the existing assertion).
- `tests/test_event_types.py`: `pr-conflicting@1`'s example is valid, a bad `cr` or a short `head` is
  refused, a second line with the same key is not written and a different head is (the file's
  existing parametrized tables); the shipped schema equals the model (the file's existing check).
- `tests/test_watch_foreman.py` (with `tests/watch_fakes.py`): the Foreman's watcher reads a
  `pr-conflicting@1` line of its batch and ends its wait on it, and reads none of another batch's;
  `tests/test_watch_events.py`: the Chief of Staff's watcher tells it by its `text`.
- A card check, if the cards' tests already read the pages named in Part 4 (`tests/test_help_topics.py`
  and the help trigger list): the changed pages and `topics.json` stay valid and the line is found
  by `help wakes-forge`.
- `just check`, and `just eval-dry-run` (a change under the CLI's `src/`); the long gate `scenario`
  on the pipeline's ubuntu job, and locally at the PR's head (`chantier gate <cr> scenario`, the
  Windows rule of `AGENTS.md`): the Driver reads the scenario's `status` and `watch` calls, and
  `scenario/run_scenario.py`'s checks on `checks-red@1` (around its `status does not print the
  checks-red line` check) so none becomes false.
- The PR's Known gaps: "GitLab conflict reading not proved on a real MR" unless proved, and any
  reading of the docs the Driver could not check.

## Questions for the Chief of Staff

1. The type's name. The spec writes `pr-conflicting@1` (the journal's names say what the forge saw:
   `merged@1`, `checks-red@1`) with the red CI's four fields. A name or an extra payload field (the
   base branch, for the Driver's note) is the owner's to overturn before the Driver starts, since a
   published `name@1` never changes. Keep `pr-conflicting@1`, four fields (recommended), or another?
2. The same-head re-conflict. Answer 4 says "once per episode on the same head (the same dedup as
   `checks-red@1`, keyed on the PR and its head sha), again if it clears and conflicts again or its
   head moves". A key on the PR and the head cannot tell "clears and conflicts again" on one
   unchanged head, because the journal's duplicate rule is per key for the whole journal and the hub
   keeps no memory. The spec follows the key (a head that moves is told again; a conflict that
   clears on its own and returns with no push is not), the cost being one missed wake in a rare
   case that needs the base to move twice with no push from the Driver, and the Driver's rebase
   moves the head anyway. Telling that case too needs a state that the hub does not have
   (the hub's entry in `server.json`, or a base sha in the key and a base field in the payload).
   Accept the key (recommended), or add that state?
3. Which hand-back states are told. The spec tells every non-ended CR with a PR, a `working` one
   included (answers, 3: "every open PR"), so a Driver mid-round whose PR conflicts after a merge
   gets one `note`; the silent-restack rule (answers, 5) keeps that note from doubling a rebase
   already sent. If the owner wants only the CRs ready to merge, as for the red CI, say so: it is
   one condition in Part 1.
