# Foreman fills free slots at once

## Problem

In batch-36 a slot stood free with a CR takeable for about 3 h 10 (23:25 to 04:56 on 2026-12-15/16), and both slots for 1 h 19. `next` printed `due: a free slot … take CR-638` at each wake and the Foreman card already says "start every CR `take` accepts, up to the free slots". The Foreman did not take, on its own judgment: it kept a slot for a blocked CR waiting for the user's 4th round, it held CR-638 on a dependency no `after` recorded (and took no other CR then), it feared more rebases, and it waited for the Chief of Staff's go. Slots count only `working` CRs, so a blocked or ready CR holds none. Drivers did not wait after their hand-back: four Driver threads ended 8 to 51 seconds after it.

## Outcome

- A free slot with a takeable CR is filled at once by the Foreman alone. Only a recorded order keeps a queued CR back: an unmet `after`, `order hold`, or a park. The Foreman's own judgment, a chat message, a guessed dependency or the wish to avoid rebases do not.
- A doubt about a dependency goes by `chain <cr> after <cr>: <reason>` to the Chief of Staff, and the Foreman takes another takeable CR meanwhile.
- No slot is reserved for a blocked CR. A blocked CR the user cleared (a 4th round, a cleared wait) takes the first free slot, before any queued CR; the cap is never exceeded.
- `next`'s due line lists every takeable CR in order and says the rule; the Foreman card says it in one sentence.
- A watcher line, `watch: slot idle since HH:MM: <crs> takeable`, after 20 minutes of a free slot with a takeable CR, told once per episode, wakes the Foreman (the steering session in direct mode).
- `retro draft` prints the batch's idle-slot time per episode, from `events.jsonl`.

## Not in scope

- Driver waiting after a hand-back: the logs show it does not happen; no Driver card text.
- The user's merge and round decisions stay the user's.
- Idle time in `status` and the mini status line (not chosen).
