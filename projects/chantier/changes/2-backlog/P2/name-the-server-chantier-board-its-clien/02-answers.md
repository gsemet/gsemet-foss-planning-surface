Short name: board-vocabulary
Destination: docs, cards, CLI texts and the web client's title
Spec critic: not run yet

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

## Open

- New command names: proposed `chantier board` (was `serve`), `chantier web` (was `webui`), `chantier live` unchanged. To confirm.
- A command rename reaches: AGENTS.md, the cards, `help` topics, the CLI's own messages, the tests and the scenario (the long gate), and the user's allow rules in `~/.claude/settings.json` that preflight P10 wrote (they name the commands). The spec must list them; with no old name kept, a user's old rule stops matching.
