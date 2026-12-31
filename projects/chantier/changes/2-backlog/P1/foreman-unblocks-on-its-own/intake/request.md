# The Foreman unblocks the batch on its own to deliver the most CRs

The Foreman drives the batch to deliver as many CRs as possible, even while a question waits for the user, and takes on its own the decisions that only unblock work.

Relayed by the surface Chief of Staff on 2026-12-31. Priority P1. Not to start before release 0.21.0 without the user's go.

## The user's words (2026-12-31)

- "le foremen est justement la pour finir le max de CR même si une question est bloquée"
- "Le foreman est tjs actif et c est lui qui doit driver pour arriver à livrer le max de CR"
- "pour ça le foreman devrait prendre la responsabilité de prendre ce genre de décision autonome"

## Facts: Studio batch-16, night of 12-30 to 12-31, UTC (relayed, from its events.jsonl and two threads)

- About 22:02 the Studio Chief of Staff opened a question form for the user. Until the answer at 09:01 no message reached it, the Foreman's included. Before that it had granted three rounds within 5 minutes each; after the answer it filed the repair CR and granted two rounds by 09:02.
- A new js-yaml advisory turned `static` red on every PR. CR-733, 750 and 752 had their code finished but could not go ready. The Foreman had found the cause and the fix (a small upgrade CR), but may not add a CR to the batch.
- CR-734, 739 and 740 were chained behind CR-733 and never started, although 733 was approved and verified at 21:27, with only CI missing.
- CR-751 (23:58) and CR-753 (00:56) needed one more round. From 00:56 to 09:05 no Driver ran, with 5 slots free. The Foreman woke every 30 minutes and sent one reminder.

## Proposals for the grill (the surface Chief of Staff's, not approved in detail)

1. The same check red on several PRs, for a cause outside their code: the Foreman files the repair CR, puts it at the bottom of the stack and starts it.
2. A chained CR may start once the one below is approved and verified, without waiting for its CI.
3. The Foreman may grant a further round for a small, identified defect, with a cap.
4. During a batch, the Chief of Staff asks in text, never in a form that stops messages from reaching it.
5. A batch with work left and no Driver for 30 minutes raises a clear alert to the user.

Unchanged: merging, publishing, dropping and deleting stay the user's.

## Related, to weigh in the grill

- `2-backlog/P2/autonomy-command` (grilled): a command by which the Chief of Staff goes on alone while the user is away. Overlaps on deciding without the user; differs in who decides (there the Chief of Staff on an explicit command, here the Foreman always).
- `2-backlog/P3/night-watch-independent` (not grilled): a wake outside the sessions when the Foreman stops. Overlaps on proposal 5 only; here the Foreman was awake.
- `3-ready/surface-chief-of-staff-role` also touches how asks reach the user.
- Seen on batch-38 the same days: the fifth round of CR-705 waited for the user, and every extra round is today the user's grant outside the rounds exception (`help rounds-exception`), which proposal 3 would widen.
