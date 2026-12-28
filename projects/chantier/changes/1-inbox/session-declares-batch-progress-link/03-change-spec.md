# On T3 Code, a session declares its batch's progress link

## Goal

In G3code (the user's T3 Code interface), the thread of a session that steers a batch shows the
batch's progress by itself, with no click and no setting. For that, the session writes one line in
its thread: the address of the Chantier Board, read-only, for this project. G3code finds the line
and reads the progress from the Board. When it is done, a batch that has just opened on T3 Code has
such a line in its thread, and the address opens the project's page, read-only, in a browser.

## Why

G3code knows how to read a Board (API v1: `board.get`, `project.state`), but not which Board and
which project a thread is about. Only the session knows. The CLI already prints the read-only link
(the `read-only:` line of a Board's start), but without the project, without a mark G3code can
recognise, and inside a sentence.

## The declaration

One line in the thread, holding only this address:

```
http://<address>:<port>/?k=<read key>&p=<project id>#t3progress
```

- `<address>:<port>` and `k`: those of today's `read-only:` line. The network address when the
  Board listens on the network, else the local one. Always the read key, never the private one.
- `p`: the id of the session's project (`project_name` in `board/projects.py`), URL-encoded.
- `#t3progress`: the mark G3code looks for. It is always last.
- Bare: no Markdown link, no code block, no quote, no text on the line.
- The last declaration of a thread wins, so a repeated one does no harm.

## What changes

Code paths are under `skills/chantier/scripts/cli/src/chantier/`.

### 1. The CLI builds the line

One builder, next to `read_only_lines` in `board/start_lines.py`, returns one line or none:

```
progress link: http://<address>:<port>/?k=<read key>&p=<project id>#t3progress
```

The address ends the line, with nothing after it. The CLI builds all of it; the model never
composes one. The builder returns nothing, with no error and no change of exit code, when:

- the host is not T3 Code. The host is the one `detect_host()` (`plugin_files.py`) gives. It raises
  when it knows no host (a bare terminal): here that means "not T3 Code";
- no Board runs, or `chantier/board.json` names one whose process is dead;
- the Board has no read key;
- the session has no project of its own (a Board started where no project was chosen);
- the command runs for a client through the Board or a server (`CHANTIER_VIA_SERVER`). The Board
  may have inherited `T3CODE_THREAD_ID` from the thread that started it: that is not the client's
  host.

### 2. The commands that print it

| Moment | Command | Note |
|---|---|---|
| A batch opens | `open`, also for a batch born paused with no CR | placed before the CR list, so that the ten-line cut never drops it; the `watch: not running` line stays last |
| The seat is taken, or taken back | `seat take`, with a batch running | |
| The steering is taken | `foreman transcript`, with a batch running | `foreman set` always comes just before it and prints none, so the line comes once |
| A Board starts or restarts, or its port or key changes | `board`, `board --restart`, `board --new-key`, `board --seat`, also when they find a Board already running; `web` | after the read-only lines; `web` prints it itself, since the Board it starts is detached |
| The watcher starts the Board | `watch`, only when this run started the Board | among the lines it passes on for the detached Board (`passed_on`, `forge/feed.py`) |

"A batch running" is a batch whose record says `running`; a paused one does not count. A Board's
start prints the line whether a batch runs or not.

These print none: `status`, `next`, `seat get`, `seat leave`, `foreman set`, every report, a `watch`
that joins a Board already running, and a command run with a profile.

There is no code for one role: the line follows the command, so a Foreman or a Griller that runs one
of these commands on T3 Code gets it too.

On every other host, the output of every command stays byte for byte what it is today.

### 3. The card

One sentence, for T3 Code, saying: when a command prints a `progress link:` line, write its address
alone and bare on its own line in the thread, copied and never retyped, and never write one as an
example. It must reach both the Chief of Staff and the Foreman, and have one home
(`tests/test_card_homes.py`). It must not raise a brief's limit in `tests/test_brief_bytes.py`,
unless question 1 is answered otherwise.

### 4. The project's rules and the docs

- `CONSTITUTION.md`, "The Chantier Board": one sentence. On T3 Code the commands above print the
  read-only link with the project's id for the session to write in its thread; its exposure is that
  of the `read-only:` line, and `board --new-key` revokes it. No new exception.
- `docs/chantier-web.md`, "The link": what the line is, when it comes, that it holds the read key
  and so stays in the thread, and that `board --new-key` revokes it.
- `docs/server-api.md`, "The key": the address's form, for a client that reads it.

No example in the cards or docs holds a real key: they use `<read key>`.

### 5. The Board: no change expected

A `GET` of `/?k=<key>&p=<id>` answers 303 to `./?p=<id>` and sets the cookie (`board/guard.py`,
`exchange`). `p` is kept by the code. The fragment never reaches the server; the browser is expected
to carry it over, since `Location` has none. C6 and C7 prove both. If one fails, the Board is
corrected in this CR.

## Decisions

From `02-answers.md`:

- **D1**: T3 Code only, by the CLI's host detection. Elsewhere `#t3progress` means nothing and each
  line costs tokens.
- **D2**: the CLI builds the whole line; the model never composes it.
- **D3**: it is printed when a batch opens, when the seat or the steering is taken with a batch
  running, and when a Board starts, restarts, or has a new port or key. Not in `status`, not in a
  report.
- **D4**: the card says it in one sentence: alone, bare, on its own line, never retyped, never as an
  example.
- **D5**: `p=<project id>` only.
- **D6**: no running Board or no read key: nothing is printed, and it is no error.
- **D7**: the address is that of today's `read-only:` line.
- **D8**: no code of its own for the Foreman or the Griller.
- **D9**: same exposure as the `read-only:` line, revoked by `board --new-key`; one sentence in
  `CONSTITUTION.md`, no new exception.
- **D10**: `#t3progress` and `p=` surviving the Board's 303 is to be proved.

## Out of scope

- `&p=*` (every project): no role follows every project yet.
- G3code itself: finding the line, reading the Board, showing the percentage.
- Any other host, and any setting to turn the line on or off.
- A new key, a new route, or a change of what the read key gives.
- Declaring again at each report, or removing an old declaration from a thread.

## Known limits

- A thread learns of a new address only through a command its session runs. If a Board is
  restarted, moved or given a new key from elsewhere (another project's session, a terminal, or the
  watcher finding the Board again during its run), the other threads keep the old address until
  their next printing command. After a new key the old address is refused.
- Resuming a paused batch prints no line. The thread that opened it already has one.

## Evidence

Tests are in `skills/chantier/scripts/cli/tests/`: few, parametrized, in-process, extending the
existing files. "The line" is the `progress link:` line.

- **C1**: on T3 Code, with a Board running and a read key, the builder gives exactly one line, in
  the form of section 1. It holds the read key and not the private key, and a project id with a
  space or an `&` comes back whole when the address is parsed.
- **C2**: the line's address and port equal those of the `read-only:` line, for a Board on the
  network and for a local one.
- **C3**: each command of section 2's table prints the line exactly once on T3 Code, in its case:
  `open` with CRs, `open` with none, `seat take`, `foreman transcript`, `board` started, restarted,
  with a new key (no Board running, and one running), on another port, joined by `--seat`, `web`
  (Board started, and already running), and `watch` that starts the Board.
- **C4**: on T3 Code, these print none: `status`, `next`, `seat get`, `seat leave`, `foreman set`,
  `seat take` and `foreman transcript` with no batch running, and `watch` joining a running Board.
- **C5**: on T3 Code, no Board, a dead Board, no read key, no project chosen, or
  `CHANTIER_VIA_SERVER` set: no line, and the same exit code and other output as today.
- **C6**: on the real route, a `GET` of the printed address (its fragment left out, as a browser
  does) answers 303; `Location` keeps `p`, has no `k` and no fragment; the cookie set is the
  read-only one.
- **C7**: in a real browser (Chromium by Playwright, on the demo folder), opening the whole printed
  address ends on the project's page, in read-only mode, with a final address that holds
  `p=<project id>` and ends with `#t3progress`, and no `k`.
- **C8**: after `board --new-key` and after a change of port, the line holds the new key or port;
  the address printed before the new key is refused.
- **C9**: an `open` with more than ten lines of output still shows the line whole, and the
  `watch: not running` line is still last.
- **C10**: the host matrix, one line per cell, on `open` and on a Board's start:
  - T3 Code (`T3CODE_THREAD_ID` set): the line is printed;
  - T3 Code named by `CHANTIER_HOST=t3code`: the line is printed;
  - Claude Code: no line, output unchanged;
  - Copilot: no line, output unchanged;
  - no host known (a bare terminal): no line, output unchanged, no error.
- **C11**: read at the head under test, not from a copy: the shipped card holds the sentence of
  section 3 in one home, and the brief of the Chief of Staff and that of the Foreman lead to it on
  T3 Code; `test_card_homes.py` and `test_brief_bytes.py` pass.
- **C12**: read at the head under test: `CONSTITUTION.md` and the two docs pages say what section 4
  asks, and no added text holds a real key.
- **C13**: `just check-changed <base>` passes, the PR's CI is green with `just scenario
  (ubuntu-latest)`, and the local long gate `scenario` passes at the head before the PR is called
  ready to merge. The scenario's existing checks of the Board's output are not loosened.
- **C14**: acceptance, on a real T3 Code thread, with the merged code: after a batch opens with a
  Board running, the thread holds the address alone and bare on its line, equal to the one printed,
  and it opens the project's page read-only in a browser. The PR's report shows no real key.

## Questions for the Chief of Staff

1. **Where does the card's sentence sit?** `02-answers.md` says "the card", but two roles need it
   and only on T3 Code. Proposed: the T3 Code host rows (`hosts/t3code.json`), if both briefs show
   them, so that the other hosts read nothing more. The other way is the Chief of Staff's and the
   Foreman's cards, read on every host.
2. **Does a Foreman's thread declare too?** "The line follows the command" gives it a line at
   `foreman transcript`, so in Foreman mode two threads can show the same batch. This specification
   takes that as wanted. Is it?
3. **Are the two known limits accepted?** Above all the first: when a Board moves or its key changes
   from elsewhere, the other threads keep a dead address until their session's next printing
   command. `02-answers.md` does not speak of it.
