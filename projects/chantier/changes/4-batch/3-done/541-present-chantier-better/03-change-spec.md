# Present chantier in the README and the docs, the board included

Short name: `chantier-presentation`

## Goal

A reader who opens chantier's README, or any page of `docs/`, understands in a minute what chantier
is, who they talk to, and how to watch it work from outside: the board. Everything the pages say is
true of the code at the head, and nothing is said that chantier does not do.

The owner asked (answer 1) for a better presentation of chantier in the README and the docs, with
the board that lets the reader "see" the system from the outside, and said to sort the inspiration
text, which comes from someone else. The owner widened it (answers 2 and 3): the README and the
whole documentation. The rework of the web UI's Configuration page belongs to the
`chantier-configure` CR (answer 3), not to this one.

This CR changes Markdown only (`README.md` and `docs/*.md`) and one test. No code, no card, no
`AGENTS.md`, no floor, no CLI help text.

## What the inspiration text gives, sorted

The inspiration text is someone else's, about their own system, and is not copied or quoted: the
README and the docs say nothing in its words. Each of its ideas was checked against the code and the
cards at the head. What passes, and what does not:

| Idea | Verdict | What the pages may say |
| --- | --- | --- |
| A short, plain overview first | Reuse | The README opens with it (area 1). |
| One agent the owner talks to, who runs the rest, so the owner rarely opens another session | True of chantier | The Chief of Staff keeps the backlog and the grill; a Foreman and the Drivers run the batch; the user talks to the Chief of Staff. Already in the README; tightened. |
| A deterministic switchboard with an agent's judgement | True in this form only | The CLI keeps the record and the rails (it refuses, it advises with `next`, it never decides a merge); the agents judge. Said once, plainly (`AGENTS.md`: "A card says what the role judges; the CLI refuses with its rails ... never decides a merge"). |
| A ledger of promises and ownership | True in this form only | The batch's record: orders, asks, waits, leases, the seat. Named by chantier's own words (`order`, `asks`, `wait`, `lease`, `seat`), never "ledger". |
| Checks back at set times or on events | True | The steering wake (a timer) and the watcher (events). Already in `docs/hosts.md`; one line in the README. |
| Cards of five kinds (decision, checklist, verification, information, alert), with defaults, as the report of each turn | Not chantier | chantier has no such cards. "Card" in chantier means a role's instruction file (`skills/chantier/references/`); the pages never use the word for a report. What waits for the user is shown by the board's Notifications, in four kinds: question, approval, PR to merge, blocked CR. |
| Cards stacked by priority and recency, re-sorted when one arrives | Not chantier | Notifications is newest first; the backlog is P1 to P4. Neither is said to re-sort by priority. |
| Routing the owner's message to an existing project or stream, or starting one | Not chantier | The Chief of Staff works inside one project and its one seat. Forwarding a point to another project's seat is an inbox item, not a feature. Nothing is said about routing across projects. |
| The cards as the newest control surface on top of many systems | Reuse, turned round | The board is a window, not a control surface: it shows the batch and the backlog; the user answers, approves and merges in the session. The pages say so. |

A sentence taken from this table is still checked against the code when the Driver writes it: the
table says what may be said, not that it is true on the day.

## What changes, area by area

### 1. The README: an overview first

`README.md` opens, under the title and the tagline, with a short overview of at most 12 lines
before the first heading: what chantier is (Change Requests, batches, one Chief of Staff to talk to),
the three hosts it runs on (Claude Code, GitHub Copilot, T3 Code; `docs/hosts.md` is the source), who
does what (you; the Chief of Staff; the Foreman; the Drivers and workers; the CLI), and one sentence
on the board as the way to see all of it from outside, linking to area 2's section. The existing
bullets keep their facts; the overview does not repeat them at length.

Sorted ideas used: the short overview, the one agent to talk to, the CLI's rails against the agents'
judgement, the timer and the events. The README says in one place that the user talks to the Chief
of Staff and rarely opens another session.

### 2. The board, presented as the way to see the system from outside

A section of the README, moved up to follow "How Chantier works" (it is now after the releases), named
for what it does ("Seeing it from outside" or the Driver's better title). It says:

- What the user can see, with no question asked of an agent: the batch and each CR's state, round and
  cost; what waits for them (Notifications: a question, an approval, a PR to merge, a blocked CR);
  the PRs as the forge says they are; the backlog and the grill; the costs and the batches' history.
- The four ways to see it, one line each: the web board (`chantier serve`, started by `chantier
  webui`), the read-only pane in Claude Code (`/chantier-board`), the terminal view (`chantier
  live`), and the progress report (`/chantier:status`). Where a way is absent on a host, the page
  says so (the pane is not on Copilot; `docs/boards.md` is the source).
- That it is a window: the page reads, and writes only in the backlog (triage, a new idea, labels,
  groups, the Markdown of a backlog item, the project's configuration); it never touches a batch and
  sends no agent a message; the user answers, approves and merges in their session.
- That it is one client of the server's published API (`docs/server-api.md`), reachable from a phone
  on the local network behind two keys, one that reads and acts and one that only reads, so a read-only
  link can be shared.
- The existing screenshot `docs/web-board/batch-pc.png` stays; a second existing one may join
  (`docs/web-board/inbox-pc.png`, Notifications) if the Driver finds it clarifies; no new picture is
  taken (see Out of scope).

The README's current sentence says the board lets the user "grill an item with the board's Griller".
At the head the Grill button is hidden (`GRILL_BUTTON = false` in
`clients/web/js/panel/griller.js`), and `docs/web-board.md` says so. That sentence is false today:
the README stops saying it, or says the Grill button is not shown yet, whichever the code says at the
head when the Driver writes it. It is the first of the false statements this CR exists to remove.

### 3. The whole documentation, checked against the code

Every page of `docs/*.md` (not `docs/release-notes/`, not `docs/demo/`, not the `*-texts.md` files,
which are the diagrams' text) is read once and each statement of fact checked against the code and
the cards at the head. The Driver fixes what is false or stale; it does not rewrite prose that is
true. The work is a table in `work/` of the CR, one row per page: checked, fixed (what), left
(what and why). What is already known:

- `docs/web-board.md`, "Configuration": it names two tabs (the roles' agents and models, and Limits).
  The page has a third, Timing (`views/config-timing.js`, `config.tab_timing`). It is documented
  there, from the page itself.
- `docs/web-board.md` describes the Configuration page for "each host (Claude Code, Copilot)". The
  hosts the page shows at the head (the host blocks of `views/config.js`) are the ones the sentence
  names.
- `README.md`, "The CR board": the Grill sentence above.

No page is added, removed, renamed or moved, and no heading that another file links to is renamed:
the Sphinx move (`docs-sphinx-rtd`) and the style guide (`docs-style-guide`) are other CRs that start
from today's paths. Related, not merged.

Each page that tells what the user sees on the board points to the section of area 2 or to
`docs/web-board.md`, so the board's presentation is said once and linked, not copied. The "More"
list of the README gains nothing it does not already link, unless a page was left out of it.

### 4. The new command, page and budget, once they exist

This CR comes after `chantier-configure` and `t3-batch-budget` in the stack (the order line of `02-answers.md`). At the head the Driver reads what those CRs delivered and documents
that and only that:

- The command `/chantier:configure` (set up models, fallbacks and the context size by questions in
  the chat): in the README's "Use" table, in `docs/agents-and-models.md`, and in the tutorial and
  the use cases where they say how to choose a model.
- The fallbacks as that CR delivered them: the user's own ordered list, kept per project in the
  project's configuration file, taken when a model is refused for a limit, the preferred model
  taken again at the next agent start. Said as that CR's code and cards say it, not from its
  answers. Any page that says chantier has "no fallback" is read again: the floor's rule 3 and
  `AGENTS.md` change in that CR, and the pages follow what they say at the head.
- The Configuration page's new settings (fallbacks, context size): `docs/web-board.md` and a retaken
  picture are that CR's, not this one's; this CR only makes sure the text that names the page is
  true.
- The batch budget on T3 Code (`t3-batch-budget`): `docs/costs.md` and the README's "What a batch
  costs" say where cost is measured on T3 Code, and that a figure a provider does not give is
  `unknown`, never 0, with no automatic cut.

If a part is not in the head's code (a CR of this list was dropped or changed), the pages say nothing
of it, and the Known gaps of the PR say so. A page never describes a command that does not exist.

## Decisions of `02-answers.md`

- **Answer 1** (the owner's words, 2026-12-01): a better presentation of chantier in the README and
  the doc; sort the inspiration, it comes from someone else; talk about the board that lets the user
  "see" the system from outside. Areas 1 to 3 and the sorted table.
- **Answer 2, presentation-Q1** (README, the whole documentation and the Configuration page rework):
  areas 1 to 4 for the README and the whole documentation. The Configuration page part goes to answer 3.
- **Answer 3, presentation-Q2**: the Configuration page's new settings belong to `chantier-configure`,
  not here. This CR presents the board as the way to see from outside and documents the new command
  and page once they exist (area 4).
- **Grilled enough** (2026-12-01): destination, the running batch `batch-33`.
- **Defaults for the night** (2026-12-01, the Chief of Staff): an open point takes the cautious
  default, noted here as taken for the owner; no card sentence unless an old one becomes false; no
  `AGENTS.md` or floor edit; tests parametrized in existing files; a cause that stays unfound after a
  time-boxed look goes to Known gaps; no session id or private data in a public item; the release
  CR-524 stays above this CR.
- **Order**: after the configure and budget CRs.

## Defaults taken for the owner (open points, cautious)

1. The Grill sentence: the README says what the code says at the head (the button is not shown). No
   promise that it will be.
2. No new screenshot, no retaken one: the pictures of `docs/web-board/` stay. The Configuration
   picture is `chantier-configure`'s to retake with its page; if it is stale when this CR starts, the
   Known gaps say so.
3. No docs index page, no `docs/README.md`: the README's "More" list stays the entry.
4. The README stays in English, as the repository's text (`AGENTS.md`).
5. The overview names three hosts because `docs/hosts.md` names three. If the head adds or removes
   one, the overview follows `docs/hosts.md`.

## Out of scope

- The Sphinx site, Read the Docs, the Diátaxis layout, the style guide and the anti-slop review
  (`docs-sphinx-rtd`, `docs-style-guide`: no page moved or renamed here).
- The Configuration page's rework, the fallbacks' and the context size's code, and their picture
  (`chantier-configure`).
- The Griller button: turning it on is not this CR.
- New screenshots, and `just docs-screenshots`.
- Copying or paraphrasing the inspiration text line by line; any claim taken from it that the table
  marks "Not chantier".
- `docs/release-notes/`, `docs/demo/`, the `*-texts.md` files and the SVGs.
- Cards, `AGENTS.md`, `CONTRIBUTING.md`, the floor, the CLI's text and its help topics.
- A French README or French docs.

## Evidence

- **The table of pages** in the CR's `work/` (area 3): every page of `docs/*.md` and the README,
  checked, fixed and left, quoted in the PR. A false statement found and not fixed is in Known gaps.
- **Commands named by the pages exist.** One test, parametrized, in
  `skills/chantier/scripts/cli/tests/test_plugin_files.py` (next to
  `test_skill_and_references_links_resolve`): for the README and each `docs/*.md` page outside
  `release-notes/`, every `chantier <command>` or `$CHANTIER <command>` in backticks names a command the
  CLI registers, and every `/chantier:<name>` names a skill or command shipped under `skills/`. It reads
  the files at the head under test, not a copy. The Driver finds the CLI's command list in the code
  (the same one `chantier --help` prints); a command a page names that the list lacks fails the test
  and is fixed in the page. The test includes the new `/chantier:configure` only if it is shipped at
  the head.
- **Links and images keep resolving.** The existing `test_skill_and_references_links_resolve` and
  `test_command_names` pass unchanged; every image the README or a page shows is a file that exists.
- **The Verifier reads the head**, with the README and the diff, and proves each of these by reading
  the code, not the specification: (a) the overview names the hosts `docs/hosts.md` names; (b) the four
  ways to see the system each exist (`chantier serve` and `webui`, `/chantier-board`, `chantier
  live`, `/chantier:status`); (c) the board's section says the page writes only in the backlog and
  the project's configuration, and reads the forge read-only; (d) the Notifications kinds it lists
  are the four of `docs/web-board.md` and the page's own `inbox.js`; (e) the README says nothing of
  routing across projects, of five report kinds, or of a ledger; (f) the Grill sentence agrees with
  `GRILL_BUTTON` at the head; (g) the Configuration tabs named in `docs/web-board.md` are the page's
  tabs at the head.
- `just check` passes on Linux, macOS and Windows. A change to docs and one test owes no long gate
  (`AGENTS.md`); it owes no `just eval-dry-run`, `just mod` or card change. A change under
  `clients/web/` is not made, so `DESIGN.md` is not read.

## Known risks

- A page of `docs/` that another CR in the batch edits at the same time (the configure CR's
  `docs/agents-and-models.md`, the budget CR's `docs/costs.md`): this CR is after them in the stack,
  so it edits what they leave. A conflict is a rebase, never a revert of their text.
- The README is long. The overview adds at most 12 lines, and the board's section is moved, not
  duplicated; the README does not grow by more than a screen.

## Questions for the Chief of Staff

None blocks the Driver; each has a default above.

1. The owner's answers do not say whether the README should promise the board's Griller. Default taken
   for the owner: it says what the code says at the head (the button is not shown). Should it name
   the Griller at all while the button is off?
2. The inspiration's idea of "kinds of report" has no counterpart in chantier. Should the owner be
   told, in the PR, that none of the five kinds was reused, so that the idea is filed as a CR of its
   own if they want it? Default: the PR's Known gaps say it in one line.
3. The number of lines of the overview (12) and the name of the board's section are the spec-writer's
   choice, with no answer behind them. Default: the Driver may shorten the overview and choose the
   section's title.
