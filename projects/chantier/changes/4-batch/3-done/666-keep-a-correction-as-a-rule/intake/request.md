# Offer to keep a user's correction as a project rule

When the user corrects an agent and the correction will serve again, the agent asks once whether to keep it, and on a yes it becomes one line of the project's `AGENTS.md`.

User's order, 2026-12-23: "ok pour 1, 2, 3 en CR P1" (this is 2 of 3). Not grilled, not specified.

## Today (read at v0.19.0)

- The retro's card lists what counts as a problem (an ask, a block, a refusal, a red gate, a round past the first, ...). The user's corrections are not in the list, so a remark made in a session can be lost and has to be made again.

## Wanted, as proposed to the user

- The question comes only after a real correction that would hold next time; never for a typo, a wrong name or a single value.
- One question per correction, in the user's words. A yes writes one line; a no is not asked again.
- Asked outright to keep something, the agent keeps it and says where in one line.
- One or two sentences in the cards, no new command.

## To settle in the grill

- Which roles ask: those that talk with the user (Chief of Staff, Griller) or others too.
- How the line reaches `AGENTS.md`: the default branch may be protected, and the main checkout must stay clean during a batch (a direct edit, an inbox CR, or a group of lines at the pause).
- Whether a correction about chantier itself goes to the retro, not to the project's rules.
- Whether the retro's list also names corrections.

## Origin

The comparison with AWS Labs' AI-DLC workflows (v2.12.0): its learning loop ("Keep for next time", `docs/guide/09-rules-and-the-learning-loop.md`).
