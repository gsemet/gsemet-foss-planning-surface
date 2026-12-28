# A Chief of Staff above the projects, and a site manager per project

Request of the user, relayed by the G3code session on 2026-12-28. Not grilled, nothing started; priority left to the user. Not urgent: it depends on an open T3 Code PR.

Overlaps 2-backlog/P1/surface-chief-of-staff (the same two roles, already partly answered by the user: relays and never launches a batch, important events only, "Site Manager", no backward compatibility, project history keeps working). This request adds the T3 Code captain mode. Where they differ (it asks for a transition where the old name still works; it offers "project lead"), the user's answers in that CR are the later word to confirm at the grill.

## Need
One interlocutor above all the user's projects, "Chief of Staff". The per-project role is renamed "site manager" or "project lead" (the user decides). Site managers must always stay directly reachable by the user.

## Context
T3 Code prepares a "captain mode" (https://github.com/pingdotgg/t3code/pull/67294, experimental, open on 2026-12-28, may change). A captain is a thread that talks to the user and drives other threads. Read in the PR's code, not tried:
- On Claude a captain has no tool of its own (no shell, files or plugins), only a short list of T3 tools (`message_user`, `user_status_update`, `delegate_task`, `t3_thread_list`, `t3_thread_read`, `t3_thread_send`, `t3_pending_request`, `schedule_task`, ...). It cannot run `$CHANTIER`. The per-project role cannot be a captain; the new top role can.
- A thread moved under a captain leaves the sidebar, stops with the captain's stop, and its background wakes seem to wake the captain too.

## Proposed lead: link without moving
The captain writes to site managers with `t3_thread_send` and reads them with `t3_thread_read`, without taking them under it (`t3_captain_thread`). Site managers stay ordinary visible threads with all their tools, seat, Foreman and Drivers.

## To study
1. The link: how each side knows the other with nothing hard-coded; it works with no Chief of Staff above, as today.
2. What goes up: only a decision expected from the user (with its choices), a finished batch or a block. Never mini statuses, heartbeats or empty wakes (cost).
3. Questions of a thread not moved do not show in the captain's chat: the site manager sends them, and a question asked in both places closes everywhere at the first answer.
4. Authority: when the user talks both to the Chief of Staff and to a site manager, what counts as the user's word? Proposal: a relayed agreement is not enough for an irreversible action, except an exact quote for that action.
5. The Chief of Staff's instructions: a captain has no skills, so they fit in a first message, with the list of site managers and the order not to take them under it.
6. The rename: skill `/chantier:chief-of-staff`, seat, session titles, `[foreman→chief-of-staff]` messages, docs, running sessions and batches. A transition where the old name works; never "Chief of Staff" for two roles at once.
7. The other hosts (Claude Desktop, Copilot), which have no captain.

The rename may be its own CR, shipped first.
