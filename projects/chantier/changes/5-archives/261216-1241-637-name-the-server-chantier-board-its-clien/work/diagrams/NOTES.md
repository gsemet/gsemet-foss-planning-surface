# Notes on the diagrams

Checked against the code at `4933875a` (v0.18.0), read-only, with the new names of
`03-change-spec.md`. The rename is not coded yet: `chantier board` and `chantier web` do not run
at that commit.

## Facts that did not hold, fixed in `chantier-board.svg` and its texts

- "The forge hub runs no git": it reads the `origin` URL of a project that listens to its issues
  (`hub/issue_comments.py`). The sentence is gone.
- The forge reader's other job was missing: while a project listens (`chantier issues on`), it reads
  the owner's `/chantier` comments on the labelled GitHub issues. Now drawn.
- "One process, six jobs": the spec names two functions, the forge reader and the planning sync. The
  API is how clients reach them; the Griller and a logged-in client's command are two lines below.
- The Griller was drawn as available: it runs on Claude Code only (`HEADLESS` in
  `board/griller_host.py`) and its button is hidden in Chantier Web (`GRILL_BUTTON`). Now said.
- The planning sync runs only with an external planning surface (`board/command.py`). Now said.

## Left out of `chantier-board.svg` on purpose (true, but detail)

- How files are read (fingerprint, 1 s and 5 s delays, the 5 s check), the API's two transports, the
  Board's own read of a batch's PRs for a client (at most every 10 s), and the commands `cli.run`
  refuses.
- The forge reader also writes `read_at` in the project's `issues.json`.

## The other three: names only, no redesign

- `how-chantier-works.svg`: the box says "Chantier Board", "forge reader · planning sync",
  "chantier-board.svg".
- `batch-flow-server.svg`: "Chantier Web" and "Chantier Live" take two lines in their box; "Forge
  events" is "Forge reader"; the legend's "Surface watcher / events" is "Watcher / events" (it is a
  session's watcher). It has no `-texts.md` in `docs/`, so none here.
- `planning-modes.svg`: the three sentences.
- Seen, not changed: `how-chantier-works.svg` names the Pruning driver in its description but does
  not draw it, and neither it nor `batch-flow-server.svg` draws the Study driver.

## For the CR that places them

- `README.md`, `CONTRIBUTING.md` and `docs/web-board.md` name the old diagram file.
- `CONTRIBUTING.md` says the diagram draws "the server's three jobs": it now draws two functions.
