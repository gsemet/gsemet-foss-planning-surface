# Docs check table (CR-541, round 1)

Each page was read against the code at the worktree's head, which is based on CR-546's branch. The `*-texts.md` pages hold the text behind the diagrams. Their command names are covered by the new test, and they were not otherwise rewritten.

| Page | Checked | Fixed (what) | Left (what, why) |
|---|---|---|---|
| README.md | yes | New overview of 10 lines covering the hosts (with T3 Code), the roles, the CLI and the agents, and wakes. "The CR board" became "Seeing it from outside", moved up after "How Chantier works" and rewritten: four views, what the board reads and writes, and the hidden Grill button. The More list gains Protective rules and Incidents, which nothing linked to. | the batch-pc.png picture and its caption, which are true |
| docs/agents-and-models.md | yes | `hosts: t3code:` roles; a T3 Code paragraph (delegate_task, `inherit`, `<provider>/<model>`); T3 Code timing columns and defaults (15m / 5m / 1); the `events.wake_every` wording | - |
| docs/boards.md | yes | - | true at the head |
| docs/costs.md | yes | T3 Code: `cost` refuses, `close` prints "Spent: not measured on T3 Code yet", no receipt, `prices:` not used | - |
| docs/forge-connectors.md | yes | - | true |
| docs/gates.md | yes | - | true |
| docs/hosts.md | yes | - | true (T3 Code already there) |
| docs/incidents.md | yes | - | true |
| docs/planning-folder.md | yes | lease liveness also on T3 Code; close on T3 Code keeps no receipt | - |
| docs/planning-modes.md | yes | - | true |
| docs/protective-rules.md | yes | - | P11 `preflight --add-rules` is already marked "to add" |
| docs/release-process.md | yes | - | the `<sub>` line "Claude Code and GitHub Copilot · MIT" follows the release-notes format and is the owner's choice of wording |
| docs/server-api.md | yes | - | the read-key ops and topics match `ops.READ_OPS` and `topics.READ_TOPICS` |
| docs/tutorial-claude-code.md | yes | - | the default-model sentence leaves out the retro critic and the board griller: incomplete, not false |
| docs/use-cases.md | yes | the Foreman/direct rows gain T3 Code; "when chantier says no" names a T3 Code thread; the T3 Code cost sentence | - |
| docs/use-cases-direct.md | yes | T3 Code named among the hosts (line 87) | - |
| docs/use-cases-foreman.md | yes | T3 Code named among the hosts (line 10) | - |
| docs/web-board.md | yes | Configuration has three tabs (Models, Timing, Limits); Models covers each host, with T3 Code models typed; a new Timing paragraph; `config@1` is written for each key whose effective value changes; "signal below" now says "signal (the PRs section above)" | config-pc.png may predate the Timing tab; retaking it belongs to chantier-configure |
| docs/*-texts.md (11 pages) | test only | - | they are the text behind the diagrams, and their command names pass the new test |

Automated checks over all pages:
- Each backticked `chantier <command>` is registered, and each `/chantier:<skill>` is shipped. The new test checks this.
- Each backticked `--flag` exists in the code.
- Each backticked repository path exists.
- Each `help <topic>` is in topics.json.
- Each image exists.

## Round 2 (after the rebase onto CR-540, CR-538, CR-543, CR-548, CR-547's base)

Pages re-read for what the base changed: `/chantier:configure` (skills/configure/SKILL.md, references/configure.md), the fallback list (`hosts.<host>.fallback`, floor 3 "No fallback but the user's own list.", AGENTS.md), the pane opened by `/chantier-board` only, five skills, the `pr-conflicting@1` wake.

| Page | Checked | Fixed (what) | Left (what, why) |
|---|---|---|---|
| README.md | yes | the overview's watcher events name a PR in conflict; the configuration bullet names the fallback models and the `chantier.yaml` that `/chantier:configure` edits after the yes | the entry paragraph and the "Use" table row for `/chantier:configure` came from the base (CR-540): kept, not repeated |
| docs/agents-and-models.md | yes | - | "Fallbacks" section, the `/chantier:configure` paragraph and "No fallback but your own list" came from the base, true at the head |
| docs/tutorial-claude-code.md | yes | the "which agents and models?" part points to `/chantier:configure` for choosing the models and the fallbacks | five skills and the entry sentence came from the base |
| docs/use-cases.md | yes | "Use your own agents" gains a `/chantier:configure` case (what it asks, when a change applies) | - |
| docs/web-board.md | yes | one sentence: `/chantier:configure` sets the models and the fallback list from the chat | the page does not show the fallback list (no `fallback` in the web client at the head), as the base's sentence says |
| docs/costs.md, README "What a batch costs" | yes | - | T3 Code cost is still not measured at the head (`cost` refuses, `close` prints "Spent: not measured on T3 Code yet"); CR-537 is not in the base |
| docs/boards.md | yes | - | the base (CR-543's commit 1c5ec2aa) changed "How to open it"; README's pane bullet already says `/chantier-board` |
| docs/hosts.md, planning-folder.md, forge-connectors.md | yes | - | the conflict wake was documented by the base; hosts.md's "with no fallback" is about refused hosts, not models: true |
| docs/protective-rules.md | yes | - | A10 updated by the base to floor 3's new words |
