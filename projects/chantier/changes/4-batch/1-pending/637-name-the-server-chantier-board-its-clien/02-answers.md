Short name: board-vocabulary
Destination: running batch (batch-36)
Spec critic: run twice (Fable); fixes applied; third pass answered (A37 to A39)

# Answers

Q1. Does the server have a name? No. It was called the surface server, the board, the forge hub, the writer.
A1. It is "the board": the server that holds everyone's state. Names tried: Whiteboard, Blackboard, Share board, Grue, Baraque.

Q2. Final name of the server?
A2. "Chantier Board" suffices (user, 2026-12-13).

Q3. Names of the clients?
A3. "Chantier Web" (the browser page) and "Chantier Live" (the terminal client) (user, 2026-12-13).

Q4. Command names?
A4. Not asked; unchanged for now.

## Round 2 (user, 2026-12-13)

Q5. The SVGs show the old names (surface-server.svg, how-chantier-works.svg, batch-flow-server.svg: "surface server", "web board", "live", "hub", "writer"). In scope?
A5. Yes: the three diagrams are in scope. "surface" alone stays only where it means the planning surface (the repository), as in planning-modes.svg.

Q6. What becomes of the words "surface server" in the texts?
A6. It disappears everywhere: write "Chantier Board". "Surface" means only the planning surface.

Q7. The forge hub and the writer (the server's two functions): keep their names?
A7. No: removed from the pages for people ("the Board reads the forge", "the Board syncs the planning"). Names stay in the code.

Q8. The commands `serve`, `webui`, `live`?
A8. Renamed, "migrating all the cards and the rest well. No backward compatibility." No alias, no old name kept. The exact new names are still to confirm (see open question below).

Q9. The diagram `docs/surface-server.svg` and its file name?
A9. Renamed `docs/chantier-board.svg`. Rebuilt (not patched) to remove the sentences. The redesign and the sync with the code are done by an Opus sub-agent.

## Round 3 (user, 2026-12-13)

Q10. New command names?
A10. `chantier board` (was `serve`), `chantier web` (was `webui`), `chantier live` unchanged. Confirmed. No old name kept.

Q11. The user's allow rules in `~/.claude/settings.json` (written by the Chief of Staff, preflight P10) name the old commands: what happens?
A11. The Chief of Staff migrates them on the user's yes: it sees the old rules, proposes the new ones, replaces them on the yes, and touches nothing else.

Q12. The server's files in the git folder (`chantier/server.json`, `hub.lock`, `writer.lock`): renamed too?
A12. Yes, renamed, but the code reads the old names and migrates to the new ones (a data migration, unlike the commands, which keep no old name).

## Round 4 (user, 2026-12-13)

Q13. Old texts no longer edited (published release notes, CR archives, eval reports)?
A13. Left with the old names: history is not touched. Only living texts change.

Q14. The board's Griller?
A14. Keeps its name: "the Griller of the Chantier Board". The role and its `board-griller` agent do not change; only the text says "of the Chantier Board".

Q15. One CR or several?
A15. One CR, priority P1.

## Round 5 (user, 2026-12-13)

Q16. The SVGs and their simplification, by Opus?
A16. Included, as asked in A9: the diagrams are in the CR's scope (`chantier-board.svg` rebuilt and simplified, with fewer sentences; `how-chantier-works.svg` and `batch-flow-server.svg` take the new names), and the redesign and the sync with the code are done by an Opus sub-agent. The user's yes names Opus for this work (AGENTS.md: no model outside a role's list without the user's yes).

## Round 6 (user, 2026-12-13, said while the spec was being written)

Q17. The lock files' new names?
A17. `hub.lock` and `writer.lock` become `board-*.lock` (for instance `board-hub.lock`, `board-writer.lock`); the old names are read and migrated (A12).

Q18. Anything to keep in mind?
A18. There is a degraded mode in which the Griller uses only the writer. The rename and the vocabulary must keep that mode working and named: the spec must find it in the code and cards, and say what it is called afterwards. (The user's words; the exact mode is for the spec-writer to find.)

## Round 7 (user, 2026-12-13, on the spec-writer's open questions)

Q19. `chantier board` already exists as a group (`board serve|webui|live|login|logout|watch`): what shape?
A19. The group goes: `chantier board` is the server; `live`, `login`, `logout` and `watch` stay top-level.

Q20. Screenshots of `docs/web-board/` and the page names `docs/web-board.md`, `docs/boards.md`?
A20. All in this CR: screenshots redone with the "Chantier Web" header, pages renamed after the new names, links fixed.

Q21. The other server files (`server.json`, `server.json.lock`, `writer.wake`)?
A21. The user asked back "is the hub the agents' state?" Not answered yet; asked again after the explanation.

## Round 8 (user, 2026-12-13)

Q22. The other server files and the locks?
A22. One file per lock: "if there are several locks, there must be several `board-xxx.lock`". Each lock keeps its own file, named `board-<function>.lock`; the server's identity file and its lock follow the same prefix. Old names are read and migrated (A12). Exact names to confirm below.

Q23. The words "forge hub" and "writer" in the agents' texts (cards, help topics, AGENTS.md)?
A23. Renamed in a clearer way (not kept, not removed). This replaces A7: the new names are used in the pages, the agents' texts and, as far as the rename reaches, the code. The clearer names are to confirm below.

## Round 9 (user, 2026-12-13)

Q24. Names of the Board's two functions and their locks?
A24. The forge hub becomes "the forge reader" (lock `board-forge.lock`); the writer becomes "the planning sync" (lock `board-sync.lock`). Chosen: "forge et sync".

Q25. The other files?
A25. `server.json` becomes `board.json`, `server.json.lock` becomes `board.json.lock`, `writer.wake` becomes `board-sync.wake`. Old names read and migrated.

Consequences recorded by the Chief of Staff, from A6 ("everywhere") and A23: the `writer:` word in printed lines (`seat`, `status`, P13, `sync`) becomes `sync:`; `started_by: [surface-server]` in `roles.yaml` and `roles_data.py` becomes `board`; the journal's `sync-*@1` lines keep their names (they already say sync).

## Round 10 (user, 2026-12-13)

Q26. How far does the rename go in the code (packages `hub/` and `writer/`, API names `writer.sync` and the `writer` field, keys `server`/`hub`/`writer` in the identity file, `source` values `hub` and `writer` in journal lines)?
A26. All of it, the old values still read wherever they are already on disk.

Q27. The new `writer:` line vs the launcher's `sync pending:`?
A27. The line is `planning sync: ...` (not `sync:`), so it is not mistaken for uv's sync. This replaces the consequence recorded in Round 9.

Q28. Help topics `writer` and `writer-off`?
A28. Renamed `planning-sync` and `planning-sync-off` (`help sync` stays the checkout's sync).

Q29. Page names?
A29. `docs/web-board.md` becomes `docs/chantier-web.md` with the screenshots folder `docs/chantier-web/`; `docs/boards.md` becomes `docs/views.md`. Claude Code's pane is called "the CR pane", so it is not mistaken for the Board (the server).

## Round 11 (Chief of Staff's decision from A6 and A26, told to the user)

Q30. The API op `server.stop`?
A30. Renamed `board.stop`, from A6 ("everywhere") and A26 ("all of it"). One consequence the spec must keep: a board still running on the old build only knows `server.stop`, and the first `chantier board --restart` after the update has to stop it, so the new client sends `server.stop` to a board that refuses `board.stop` as unknown (the one place an old name is still spoken).

## Round 12 (user, 2026-12-13, on the spec critic's questions)

Q31. A session of an older build still alive during the update (a watcher, a plugin copy) does not see the new locks: what must the new Board guarantee?
A31. It prevents any double: an older build never serves the same surface, so never two Boards or two planning syncs; the old watchers end with a line telling the session to restart.

Q32. The pane of Claude Code ("CR board" today, to become "the CR pane")?
A32. The user asked: is that the French or the English name, and is "panneau CR" not the same as "CR board"? Answer: same pane, "CR pane" being the English text of the repository, "panneau CR" its French. Only the word changes, because "board" now means the server. How far the rename goes (title and messages only, or the command and the pane's id too): asked again.

Q33. `STATUS.json`'s `services.server`, `.hub`, `.writer`, read by the Claude Code pane?
A33. The code migrates on the first read: the new keys are the final state (written, and what the pane's text and the spec describe); the old keys are only read once and replaced.

Q34. Who is the "Opus sub-agent" for the diagrams?
A34. Before the batch, outside the CR: the Chief of Staff starts an Opus sub-agent for the redesign and the sync with the code, and the CR only places and checks the result (A9 and A16 read this way; the user's yes names Opus for it).

Q35. The allow rules (A11), the spec critic noting that chantier's own rules are `chantier *` and name no command?
A35. Decided by the Chief of Staff from A11: P10 names a user's own rule that names `chantier serve` or `webui`, with its replacement; the Chief of Staff replaces it on the user's yes; AGENTS.md, `allow-rules.md` and the Chief of Staff's card permit that one replacement.

## Round 13 (user, 2026-12-13)

Q36. The Claude Code pane: how far does the rename go?
A36. Everything, with the command: the command becomes `/chantier-pane` (no old name), and the title is "Chantier Pane" (not "CR pane"; this replaces A29's "CR pane" and A32's wording). The pane id follows. The pane works only in Claude Code for now (the user's words); the docs say so. Its screenshots are redone.

## Round 14 (user, 2026-12-13, on the third critic pass)

Q37. An older watcher still alive can only print lines it already has, and none says "restart the session": what is guaranteed?
A37. No double is the requirement: the older watcher ends with one of its existing end lines (it names the board, not the session), quoted in the PR; the new `help board-restart` says what to do with that line.

Q38. What does Chantier Pane do with a `STATUS.json` that still holds the old `services` keys right after the update?
A38. It reads the new keys, else the old ones; the CLI's next write holds the new keys only. Nothing is rewritten on read (this corrects A33's "read once and replaced").

Q39. Where does the Chief of Staff replace a rule naming `chantier serve` or `webui`? P10 reads three settings files.
A39. In all three files (`~/.claude/settings.json`, `.claude/settings.json`, `.claude/settings.local.json`), on the one yes; AGENTS.md and the card permit it for the three. This widens A35.

Q40. Is the grill enough?
A40. Yes (user, 2026-12-13).

## Round 15 (user, 2026-12-15)

Q41. Where does the CR go once specified?
A41. Destination: the running batch (batch-36). The Chief of Staff starts the Opus sub-agent for the diagrams (A34) before running `order add`; the CR is not ordered before `work/diagrams/` holds them (section 11 of the spec).

## Open

- The CR reaches: AGENTS.md, the cards, `help` topics, the CLI's own messages, the tests and the scenario (long gate). The spec lists them.
