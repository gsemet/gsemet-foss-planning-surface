Short name: `slices`

- eleven-answer (2026-12-24): **Kept by the owner for batch-37.** Asked which of eleven proposed CRs go in batch-37, the owner answered "(Recommandé) Les onze"; asked how to end the grill, "(Recommandé) Recommandations des advisors". The table of the eleven (gain, architecture, impact) reached the owner only after that answer (the first message was refused by the host for its length). The scope is `intake/request.md`, written by the Griller from the study's proposal.

- slices-open: **Nothing left to the owner.** Recommended answers applied: slices of 4 minutes at most, only for a command that may last more than 4 minutes; no 1-hour cache for workers; one real trial in a batch, read in `chantier cost`. The restatement was shown to the owner (slices-Q1) and answered by the Chief of Staff, not by the owner.

- handover (2026-12-24): **The Chief of Staff takes this CR and specifies it.** The owner, asked in the Chief of Staff's thread who plans the eleven CRs kept for batch-37, answered "Je les prends (Recommended)" (the Chief of Staff takes them). The Chief of Staff relayed it to the Griller through the Griller's pending question: stop the per-CR restatements, start no spec-writer, ask nothing more. The Griller read the owner's answer in that thread before complying. No restatement was accepted by the owner for this CR; the detail answers are the advisors' and the studies' recommendations, on the owner's word "Recommandations des advisors".

Destination: the running batch (batch-37).

- slices-withdrawn (2026-12-24): **Withdrawn from batch-37 by the owner.** The owner, verbatim: "Les slices ou les problèmes de d'expiration des batches, des des caches, je pense pas qu'on puisse la le le traiter, il a la problématique, c'est une limitation technique, un sous agent ne peut pas déclencher de background, de background commande qui vont le réveiller le tool monitoring tool ne marche pas de la même manière, donc pour l'instant, on ne on est dépendant de ça, donc là la question du batch, la question, la question du T L dans les sous-agents, je vais le traiter dans un autre, dans un autre CR". The Griller's reading: this CR does not join batch-37 and is not specified; the cache lifetime (TTL) of subagents is handled in another CR of the owner's, not named. The Griller told the owner once, without insisting, that the study's proposal uses no background wake (the worker waits in foreground calls of 4 minutes at most) and that `2-backlog/P2/keep-the-prompt-cache-warm-in-chantier-s` holds the earlier campaign on the same subject. This item stays in the inbox until the owner says where it goes.

Destination: none; not for batch-37.

- slices-back (2026-12-27): **Taken back into the next batch by the owner.** Asked whether to take it, having withdrawn it from batch-37: "Oui, prends-la". Restatement accepted ("oui"): workers wait in slices of 4 minutes at most, only for a command that lasts longer, with one real trial measured in cost.

Destination: batch-38 (not open yet). This replaces "stays in the inbox" above.
- slices-choices (2026-12-28): **Accepted by the owner** ("Oui"). This CR goes first in batch-38, so the batch is its trial; at the close the owner decides from the costs whether to keep the rule. A project's added review step stays outside the rule.

- slices-critic (2026-12-28): **Accepted by the owner** ("ok mais avance stp"), the Chief of Staff's proposals on the spec critic's behaviour findings:
  1. Only the roles that run tests or long checks wait in slices: Coder, Verifier, Inspector, Debugger, Conflict resolver. The other cards keep today's line; the page says who is excluded, a project's review step included.
  2. `$CHANTIER gate` is not sliced: it stays as today. The gain is accepted as smaller than the study's figure.
  3. A sliced command that hangs: the worker waits to the background shell's time limit, then reports no result; the page sets a ceiling on that limit.
  4. Copilot, where the method was never tried, keeps today's rule.
  5. No ceiling on the total wait; the trial reports any wait above 80 minutes.
- slices-critic-fixes (2026-12-28, spec critic, no owner decision needed): mark the host figures (30 min, 2 min default, refused bare `sleep`) as seen on Claude Code and not proved in the repository, C4 to C6 recording what is seen; section 5 names the `BRIEF_BYTES` entries of `tests/test_brief_bytes.py` as ceilings that will be crossed (cut first, then raise in the PR); the page says "never end the turn" holds whatever the `end-turn-background` host row says, naming the trial of the intake; save batch-37's baseline figures as a file in this CR folder and name it in T1; "Out of scope" says what remains in `2-backlog/P2/keep-the-prompt-cache-warm-in-chantier-s`, which this CR does not close.

- slices-advisor (2026-12-28, a Fable advisor's recommendations, on the owner's word "utilise un advisor fable"; not the owner's answers): the batch's other CRs do not wait for this one; the ceiling of the background shell's time limit is 2 hours. This PR should be merged alone and early, else the trial measures nothing: it sits at the bottom of the stack and the owner is told so.
