# Lighter cards: the CLI says the step, the card says which tool

State of the reflection, 2026-12-12. Not grilled, not specified. The user put it in P2 to do later ("on fera plus tard").

## What it is
Cut the CLI-like detail from the role cards without losing the rule "go through the CLI, never the raw command": a card keeps each command's name, when to use it and the raw command not to use (`chantier push`, never `git push`); the CLI prints the exact form and the next step at the call; a help topic holds the rare cases.

## What exists (in `intake/`)
- `cards-review.md`: a read-only review of all role cards by a Fable 5.2 sub-agent: sizes, CLI-like passages with file and line, rules a card lacks, the five first changes (about 3.9 KB, 0.6 % of the cards' 688 KB).
- `cards-plan.md`: the three-level plan (the guideline; part A the CLI prints the step; part C the sub-commands alike; part B the cards), with the revision after the critic at its end.
- `cards-plan-critic.md`: the critic's report (Fable 5.2): context reduced partly, mental load partly, CLI consistency no, with a table of the differences between sub-commands (unit positional or `--cr`, free text positional or `--note`, `--lease` never enforced by the parser, `--epoch` accepted by some only, usage errors exit 1 or 2, `next:` printed by eight commands only), and the guard against a raw `git push`.

## Decisions already made by the user
- A card must keep telling the agent which chantier command to use and which raw command not to use; only the arguments go (the fear: an agent running `git push` itself).
- Wanted: the sub-commands look and work the same way.

## To decide when it is picked up
Whether to file the three CRs (A, then C limited to the worst rows, then B); and whether words added to an existing CLI line need a measured cost (AGENTS.md asks it for a new tool, not for a line). The critic's order and changes are at the end of `cards-plan.md`.
