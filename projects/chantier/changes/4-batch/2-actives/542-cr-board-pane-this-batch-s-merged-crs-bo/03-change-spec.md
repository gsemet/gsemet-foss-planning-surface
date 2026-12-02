# Pane and status: the batch's merged CRs, counters and services

## Goal

When the user looks at a batch that has run or finished, the CR board pane (the Claude Code mod) and `status` both say, at a glance and in the same words: which CRs this batch merged, how many CRs are merged, in progress and queued, what the batch has spent (`unknown` when not measured, never 0) and for how long it has run, and whether the watcher and the surface server run (their PID and build, and the web board's link). A finished batch no longer looks empty.

## Where the code stands (read at head `5776b305`)

The pane half was mostly delivered by commit `10be2500` ("show the batch's CRs by state, the board's links and services"), after the 2026-11-22 request, and is on `main`:

- `hooks/register.tsx`: per batch, groups Pending, Working, Ready to merge and Merged (the batch's own merged CRs, from `b.merged`), a figures line (`countsText`: `18 CRs: 15 merged, 1 ready, 2 working`, `started <span> ago`, `$x per merged CR`), and a folded Services section (`Services`: server with PID, chantier version and `build_note`; hub; writer; watcher; the private and the read-only links, with the keys read from the git folder's `chantier/server.json`).
- `status/views.py` (`batch_view`, `_batch_merged`) puts `merged`, `created`, `counts` and `crs_total` in `STATUS.json`; `status/write.py` (`services_view`) puts the `services` snapshot there, with no key; `types/index.d.ts` types them; `docs/boards.md` describes them.
- `status` (the command, `commands/batch_status.py`) has none of it as a summary: it prints each CR as a row (merged ones included, among the others), one `forge hub:` line (PID), `watch:` lines naming sessions, a `board:` line only when the board runs another version, and `spent` in its first line. It prints no counters, no start time, no list of the merged CRs apart from the rows, and no server line with its build and link.

So this CR does not rebuild the pane. It closes what answers 1 to 3 still ask and the head does not give (below).

## What changes

### 1. `status`: the batch's figures, its merged CRs and its services (CLI)

`status` (without `--since`) gains a block, printed after the `watch:` lines and before the CR rows. It is one reading of the record shared with the pane's index, not a second one: the counters, the merged list and the services come from `status/views.py` (`batch_view`, `_batch_merged`) and `status/write.py` (`services_view`), called by `status` too, so the pane and `status` cannot disagree. No lines are removed or reworded: the existing first line, `batch:`, `forge hub:`, `watch:` and `board:` lines, and the CR rows stay, so the cards that quote them stay true.

- A **figures** line, in the pane's words: `figures: <total> CRs: <n> merged, <n> ready, <n> working, … ; started <span> ago; spent <as spent_text prints it>; <$x> per merged CR` (the per-CR mean only when at least one merged CR has a cost; otherwise `no merged CR priced yet`). Spend is `spent_text`'s word: `unknown` until a priced refresh, `at least $x` while calls are not priced, never `$0.00` for an unmeasured spend. The state words and their order are the pane's (`merged, ready, working, blocked, queued, cancelled`, then the others sorted). How long the batch has run is `started <span> ago` from the batch's `created`, as in the pane (`45 min`, `3 h 20 min`, `2 d 4 h`).
- A **merged** block: `merged in this batch (<n> of <total>):` then one line per merged CR of the batch, newest merge first, uncapped: `CR-<n> <title> | <PR link> | <$cost or -> | <merged_at>`. With none: `merged in this batch: none yet`. A CR that left the batch is not in it.
- A **server** line and a **watcher** line, from the services snapshot, taken now (`status` reads the live record, not the index's age):
  - `server: running, PID <pid>, chantier <version>, <the `build_note` when the server runs another version or build than this CLI, else the build's `source`>, <public link>`, or `server: not running`;
  - `watcher: this session's runs`, `watcher: another session's runs (<session id>)`, or `watcher: not running`.
  The server's PID and version are the `forge hub:` line's when the hub is the server process (same process, one PID): the new line adds the build and the link and does not repeat the hub's last-read text.
- The **link** printed is the **public, read-only** link only (`url?k=<read_key>`, built with the same function as the server's start lines, `board/start_lines.py`'s `read_only_lines`). `status` never prints the private link nor the private key, and never a key in any other form: its output goes into session transcripts and logs. With no read-only key readable: `no read-only link: the server's record holds no read-only key`.

The block is read-only: no write, no forge call, no network, no git, no new journal line.

### 2. The pane: the same words, and what is still missing (`hooks/register.tsx`, `types/index.d.ts`)

The pane keeps its sections and its private and read-only links with keys, as answer 2 asks (« Les deux »: it is the user's own screen). Changes:

- **Spend is `unknown` when not measured.** The pane's `money(null)` prints `-` and the batch title prints it as the spend. A batch whose `spent_usd` is null shows `spent unknown`, the batch title included (`b.priced`/`b.unpriced` already in the index: `at least $x` while calls are not priced). A measured `$0.00` stays `$0.00`. A merged CR's own cost keeps `-` in its table column (a table cell with no figure, as `status` rows print `-`).
- **The figures line and the Services section read the same fields as `status`** (the `counts`, `created`, `merged` and `services` of the index): wording equal to section 1 above (`figures:` content), so a screenshot and a `status` paste say the same thing.
- **A folded (paused) batch says what it holds.** A paused batch is folded and its title shows only the spend; a finished batch therefore still looks empty until it is opened. Its folded title gains the CR counters (`15 merged of 18`). *Open question 1.*
- **The watcher's line**: `running for this session` / `running for another session (<id>)` / `not running`, as now. A PID for the watcher is *open question 2*.

### 3. Services are shown, never written, and the key stays out of the index

`STATUS.json` and `STATUS.md` hold no key (unchanged; the existing test `skills/chantier/scripts/cli/tests/test_status_index_services.py` keeps proving it). The pane still reads the keys from the git folder's `chantier/server.json` at each drawing. `status` reads only `read_key`, for the one public link.

### 4. Docs and cards

- `docs/boards.md`: the pane's paragraph (the Services and Merged sentences) says the batch's merged CRs and counters are in the pane and in `status`, and that `status` prints the public link only.
- `skills/chantier/references/topics/status-notes.md` (or the card that already lists `status`'s lines, `references/status-layout.md` for the report's header): a sentence only where an old one becomes false (the Progress report's header reads `status`'s first line and `batch:` line: unchanged). No new card piece, no role card change.
- `AGENTS.md`'s list of what a command reads or writes: `status` reads `server.json` (`read_key`, `pid`, `version`, `source`) and the watcher locks already; this adds only the read of `read_key`. Say so in the PR if the wording needs it; no new write.

## Decisions of the owner (`02-answers.md`), each one applied

- **Answer 1** (the pane lacked the CRs merged in the running batch; wanted: the batch's merged CRs, the board's URLs, the state of the watcher and the server (running or not, PID, build), a few stats, maybe a small UI improvement): sections 1 and 2.
- **Answer 2, pane-Q1** (« Les deux »: the read-only and the private link with its key, in the pane, it is the user's own screen): the pane keeps both links with keys. `status` shows the public one only (the default below).
- **Answer 3, pane-Q2** (the stats and the services state appear in the pane and clearly in `status`: the batch's merged CRs, counters of merged, in progress and queued, spend or `unknown`, how long the batch has run, the watcher and the server running or not, PID, build): sections 1 and 2. Counters: the `figures` line's `merged`, `working`/`ready` (in progress) and `queued`.
- **Defaults taken for the owner (the Chief of Staff's cautious ones, « Stop les questions »)**: the private link and its key appear in the pane only, never in `status`; `status` shows the public link; spend is `unknown` when not measured, never 0; a PR screenshot hides the user name, the home folder and the key; a card sentence only where an old one becomes false; tests parametrized in existing files.
- **Destination:** the running batch, batch-33. The item `cr-board-pane-opens-on-demand-welcome-me` is a separate CR after this one (same pane file): out of scope here.

## Out of scope

- The pane opening on demand and its welcome (the separate item named above).
- Any new field written into the planning folder or the journal; any forge read; any change to the hub, the writer or the watcher.
- A key in `STATUS.json`, `STATUS.md`, `status` output or any log.
- A change to the web board (`clients/web/`), the TUI `live`, `/chantier:status`'s report skeleton, or the Completion report.
- Removing or rewording an existing `status` line.

## Evidence

- **Tests (existing files, parametrized, fast, `just test`):**
  - `skills/chantier/scripts/cli/tests/test_status_index_services.py` or the file that already tests `status`'s lines: a batch with merged, working, ready, queued and cancelled CRs prints the `figures:` line with the pane's wording and order; a batch with `spent_usd` null prints `spent unknown`, one with unpriced calls prints `at least $x`, a measured `$0.00` prints `$0.00`; the merged block lists the merged CRs newest first, uncapped, with PR and cost (`-` when none), and `none yet` for none.
  - The same file, services: with a live `server.json` entry holding a `key` and a `read_key`, the output holds the public link and holds neither the private key nor the private link (assert the key string is absent from the whole output); with no read-only key, the `no read-only link` text; with no live server, `server: not running`; watcher states: this session's, another session's, none.
  - A shared-reading test: for one prepared record, the `figures` content in `status` equals the one the index (`STATUS.json`: `counts`, `created`, `merged`) gives, so the pane's input and `status` agree.
  - `hooks/register.test.tsx` (the `1564` block on the figures and the Services section): the spend `unknown` for a null spend in a batch title and in the figures; a folded batch's title with its counters (if open question 1 is answered yes).
- **`just check`** passes on Linux, macOS and Windows; `just eval-dry-run` (the CLI's `src/` changes); the long gate `scenario` (ubuntu job; and locally on Windows, `chantier gate <cr> scenario`, as `AGENTS.md` owes for the CLI's changes).
- **The pane's screenshot (`AGENTS.md`'s rule for a change to what the pane draws):** one screenshot of the pane from a real Claude Code session running the PR's head, in the PR's Deliverables, captioned with the head's SHA (seven characters), showing a batch with merged CRs, the figures line and the open Services section. It hides the user name, the home folder and the key (floor 8: the link is cropped or the key replaced before the shot). Until it is there, the PR's Known gaps says « no screenshot of the pane from a real session ».
- A paste of `status` from the same session, in the PR, showing the figures line, the merged block and the server and watcher lines, with the key absent.

## Open questions for the Chief of Staff

1. **A folded batch's title.** A paused batch (a finished one) is folded in the pane and shows only its spend, so, closed, it still looks empty before it is opened. Add its counters to the folded title (`batch-33  $12.40 · 15 merged of 18`)? Recommended: yes, it is the owner's complaint in its simplest form and costs one string. If no, the finished batch is seen only by opening it.
2. **The watcher's PID.** Answer 3 asks the PID and the build of both the watcher and the server. The server's entry in `server.json` records them. The watcher's lock file is empty by design (`AGENTS.md`: "held while it runs, empty, never removed"), and `lock.watchers` returns only the sessions that hold one; a PID cannot be read from it portably. Options: (a) show the watcher by its session id only (server: PID and build; watcher: running or not, and whose); (b) the watcher writes its PID and version into its lock file while it runs, which changes the "empty" rule in `AGENTS.md` and the hub's reader. Recommended: (a) now, (b) as a later CR if the owner wants the PID. This spec is written for (a).
3. **The block's place and its line names** (`figures:`, `merged in this batch`, `server:`, `watcher:`) are this spec's choice; the existing `board:` prefix is taken by the version-difference line, hence `server:`. Any session or card that parses `status` line by line (the Foreman's, `status --since`) must be checked by the Driver; the spec keeps every existing line unchanged for that reason.
