Short name: `context-limits`

# Answer 1 (2026-11-25, the owner, in chat)

Question (Chief of Staff): add `context-limits-of-the-drivers-configurab` to batch-31, at its end after `shortcut-commands`, grilled first?

Answer: "Oui, grille-la" (yes, grill it). The grill starts; the destination is confirmed at "grilled enough?".

# Answer 2, context-limits-Q1 (2026-11-25, the owner)

What "200K" is: A, the hand-back threshold at 200,000 with the agents' context window raised above it (for instance 300,000). Nothing proves the model accepts a larger window: the CR measures it first and comes back to the owner when it is impossible. Facts given with the question: the cards hand back at 130,000 (115,000 before the closing); agents with a 200,000 window were compacted near 162,000 (measured, batch-16 and batch-17).

# Answer 3, context-limits-Q2 (2026-11-25, the owner)

Where the thresholds are set: B, as A (the project's `chantier.yaml` and a command that lists each limit with its value and source) and, in addition, editable on the board's Configuration page, Limits tab (recommended was A, without the board).

# Answer 4, context-limits-Q3 (2026-11-25, the owner)

Incoherent settings: A, warn without blocking, in the list and when a batch opens.

# Answer 5, context-limits-Q4 (2026-11-25, the owner)

What the list holds: C, the context limits only (recommended was every limit). Rounds, slots, budget, lease, heartbeat, watcher wake and `specifying.parallel` are out; this narrows the request's "same list".

# Answer 6, context-limits-Q5 (2026-11-25, the owner)

"Grilled enough?": B, specify for the running batch batch-31 (recommended was the next batch), on this restatement:

- The Drivers' hand-back threshold moves to 200,000 tokens and their agents' context window is raised above it (for instance 300,000). The CR measures first that the model accepts that window; if it cannot, it comes back to the owner.
- The thresholds are set in the project's `chantier.yaml` and on the board (Configuration page, Limits tab).
- A command lists the context limits only, each with its value and source.
- Incoherent settings give a warning, in the list and when a batch opens, without blocking.

Defaults the Chief of Staff took, accepted with the restatement: the closing threshold stays 15,000 under the hand-back one (185,000); it applies to the Drivers (CR, stack, QA, release) and to the context thresholds the Foreman applies, the other agents unchanged; `chantier` prints the thresholds to the Drivers and the cards name no figure.

Open: the exact window, set by the trial. The extra cost of a large context is not measured.

Destination: running batch batch-31, after `shortcut-commands`. Spec critic: yes (it changes the Drivers' contract and the board's Configuration page).

# Answer 7, context-limits-Q6 (2026-11-25, the owner)

Asked: what to deliver if a Driver's window cannot be raised. Answer: "arrete on fera ca plus tard" (stop, we will do this later). The Chief of Staff reads it as: the whole CR is left aside. It does not join batch-31. Replaces the destination of Answer 6 and the "yes" of Answer 1.

context-limits-Q7 (release and QA Drivers) and context-limits-Q8 (when a threshold change applies) got no answer: still open, to ask again when the CR is taken up.

State of the specification: written, critic run once (8 findings), the 6 fixes applied; findings 1 (Q6) and 3 (Q7) and open question 1 (Q8) are not folded.

Destination: none for now, left aside by the owner. No `order add` without a new word from the owner.

# Decision 8 (2026-11-25, the owner, in chat)

"tu vas te concentrer sur livrer les CR 507 a 514 sur le rework. tu vas annuler les specs de tous les autres mais eviement pas perdre les reponses que j avais donnee en interview. Avec le rework en cours il faudra refaire la specification de tout, et on fera ca dans un batch 32."

The specification is to be written again after the rework, from these answers, for batch-32.

Destination: none for now; to specify again for batch-32.

The cancelled specification is kept for reference in `work/spec-before-rework.md`.

# Decision 9 (2026-11-25, the owner, in chat)

Asked (Chief of Staff): "Je passe en ready les 10 CR à respécifier, pour batch-32 ?" Answer: "Oui, les 10".

Not automatable: the request is not its specification. The Chief of Staff told the owner that the specification stays to be written before the launch: write it from these answers before any batch takes this CR; context-limits-Q6, Q7 and Q8 stay open.

Destination: next batch (3-ready), batch-32. Replaces the earlier destination.

# Answer 10, context-limits-Q9 (2026-11-27, the owner, in chat)

Asked (Chief of Staff), after the owner saw a Driver of batch-32 hand back for its context: take this CR up again now, for batch-32 (recommended), or later?

Answer, verbatim: "context-limits-of-the-drivers-configurab => laisse les drivers s'autocompacter, cette limite c'est pour tuer un driver qui n'a pas d'autocompact, donc il faudrait plutot le mettre a 500K. c'est vraiment pour éviter des driver qui monte au million de context sans control. il faudra bien expliquer que c'est pour les cas ou le autocompact est mal configuré. Il doit y avoir un settings qui permette de placer un autocompact autour de 400K par defaut (remonte par rapport a 200K, c'est trop peu), et que ce soit configurable par l'utilisateur.

doncil y a 2 chose: config autocompact qui depend du harnais, certains ne permettant pas cet autocompact, et de l'autre le max context pour tuer le driver quand il depasse 500K (pareil, configurable). laisse ca en P1"

What it asks, two separate settings:

- Autocompact: the Drivers are left to compact themselves. A setting places the autocompact around 400,000 tokens by default (200,000 is too low), configurable by the user. It depends on the host; some hosts do not allow it.
- Maximum context: the Driver's context limit is a safety net that ends a Driver passing it, default 500,000 tokens, configurable by the user. It exists so that no Driver climbs to a million tokens with no control. The text must say clearly that it is for a missing or badly configured autocompact.

Replaces: the 200,000 hand-back threshold and the window "for instance 300,000" of Answers 2 and 6.

Not named by the owner, so Answers 3 to 5 stand (settings in `chantier.yaml` and on the board's Limits tab, warn without blocking, a list of the context limits only).

Open, for the next grill or the specification:

- the closing hand-off at 115,000 tokens, not named;
- who ends a Driver past the maximum: itself (today's hand-back) or the steering session;
- context-limits-Q7 (release and QA Drivers) and context-limits-Q8 (when a threshold change applies);
- not measured: whether the agents' model and host accept a window of 400,000;
- not proved: that a compacted Driver reads its rules again (the host row `reload-after-compact` says the plugin's mod leaves a subagent's compaction alone).

Measured in batch-32 on 2026-11-27, from the Driver and worker transcripts: CR-515's Driver handed back at about 133,000 tokens and CR-522's closing hand-off came at about 116,000, neither having compacted; workers compacted between about 166,000 and 175,000 and went on.

Destination: backlog, P1 ("laisse ca en P1"); not batch-32. Replaces the destination of Decision 9.

# Answer 11, context-limits-Q10 (2026-12-01, the owner, in chat, to the markdown-okf-schema-studio Chief of Staff)

Context: the owner asked whether the Drivers' context limits are fixed, after the Chief of Staff described the 115,000 closing hand-off and the 130,000 hand-back.

Answer, verbatim: "115 ou 130 c'est beaucoup trop peu. Je voulais rendre ça configurable et les mettre à 300K et 400K, respectivement. Pas de mesure trop souvent d'ailleurs"

What it asks:

- Both thresholds of today's cards (the closing hand-off, 115,000, and the hand-back `blocked context`, 130,000) become settings, configurable, with the defaults 300,000 and 400,000 respectively.
- The context is not measured too often: the measure that feeds the `context:` line is taken less frequently than today (how often: for the specification).

Not reconciled with Answer 10 (autocompact around 400,000, maximum context 500,000): the owner's 400,000 here is the hand-back threshold, Answer 10's 400,000 is the autocompact. The Chief of Staff of chantier asks the owner at the grill whether these are one pair of limits or three. Until then, no figure is settled beyond "configurable, 300,000 and 400,000 by default, measured less often".

Priority: stays P1. Raised by the markdown-okf-schema-studio batch-11, where a Driver's closing is cut short by the 115,000 line; that batch keeps today's figures (no setting exists).

# Answer 12, context-limits-Q11 (2026-12-02, the owner, in chat, to the markdown-okf-schema-studio Chief of Staff)

Asked: Answer 11 read "300K and 400K" as the closing hand-off and the hand-back. The owner's reply settles it.

Answer, verbatim: "Et bien tu met cette CR à 300 et 400 K au lieu de 400 et 500 mais tu le met dans le batch en cours."

What it asks:

- This CR keeps Answer 10's two settings, with new defaults: the autocompact around **300,000** tokens (was 400,000) and the maximum context **400,000** (was 500,000). Both configurable.
- It goes into the running batch (chantier's batch-33), not the next one. This replaces the destination of Answers 10 and 11.
- Answer 11's reading (300,000 and 400,000 as the closing hand-off and the hand-back) is withdrawn: the closing hand-off at 115,000 and the hand-back at 130,000 disappear as figures; the two settings replace them. The "measure less often" of Answer 11 stands.

Rulings by the Chief of Staff on the points Answer 10 left open (the owner's night autonomy, the owner may change them at the review):

- The closing hand-off at 115,000 is removed. A Driver closes in the same session; at the autocompact value on a host that cannot autocompact, it hands back `blocked context` at a safe point (a note written first), as today.
- Past the maximum, the Driver ends itself by the same hand-back, at its next `context:` line. No process is stopped by the steering session (floor).
- The release and QA Drivers use the same two settings (context-limits-Q7).
- A changed setting applies from the next `take` of a Driver (context-limits-Q8).
- The context is measured at the start of a round, at a worker's reply and before the closing, not at every command (the specification states the exact points and which commands print the `context:` line).
- Not measured, to say in the specification as a known gap: whether the agents' model and host accept a 300,000 or 400,000 window.

# Answer 13, rulings of the Chief of Staff on critic 1 (2026-12-02)

(`work/critic-1.md`; the owner may overrule them at the review.)

- B1, autocompact with no effect: option (a). The setting ships. Its limit is stated wherever the
  field appears (the `playbook --context` list, the board's Limits tab, the CR-540 configure
  question, the PR body): on Claude Code it acts only through the user's own Driver agent file
  and the `does not compact` rule; the plugin's four Driver files carry the shipped 300,000. The
  S4 line prints the value the Driver really compacts at, not the setting, when they differ.
  The gap goes in Known gaps.
- B2, QA Driver: option (a). The maximum applies to the QA Driver; the line is printed by
  `lease O-k renew`. S6 is rewritten on the true fact (`agents set O-k` records the agent).
- B3, the chain: `order after <cr> CR-529, CR-532, CR-533, CR-534, CR-535, CR-541`. CR-542 is
  dropped as redundant. The overlap table adds CR-543 to CR-546 (AGENTS.md; CR-543 also
  `topics.json`) and CR-530 in the merged list.
- Non-blocking 4 to 12: all taken. S5 keeps the release Driver's measuring points (its `phase`
  before each step keeps the line). The risk text no longer claims the maximum ends a Driver at
  400,000 if the model's window is smaller: it says "or the window, whichever comes first". The
  compaction re-read is a known gap. The `git grep` acceptance excludes `docs/release-notes/`
  and `evals/results/`. The release-driver line 13 rewrite keeps the three dropped rules.
  Agent count: nine others at 200000, `board-griller.md` with none. `test_cli_runs.py` line 119
  joins the acceptance list. W2 warns only when a Driver uses the plugin's agent file. The CR-538
  row says: S3 records at `take`, CR-538 reads live.

# Answer 14, rulings of the Chief of Staff of chantier on the writer's two open questions (2026-12-02)

(Taken for the owner, who said "Stop les questions" for specs and asked for the CR tonight; the owner may overrule them at the review.)

- QA end line: the proposal stands. A QA Driver past the maximum ends with
  `qa blocked context <folder>: <where it stopped>`, with its row in `routing.md` and `ask-lines.md`;
  the Foreman reads it as a relaunch of the QA order. Reason: `qa done` would report a stop as an end.
- QA byte figure: `qa-driver.md`'s `BRIEF_BYTES` may rise by at most 300 bytes if the Driver cannot
  make room without dropping a rule; the PR says so (as CR-517 did for its ceilings).
- The two additions the writer named (the `routing.md` / `ask-lines.md` edit, the one clause in
  CR-540's configure skill) are accepted.
- Order: after CR-529, CR-532, CR-533, CR-534, CR-535, CR-541 (critic 1, ruling B3) and CR-547
  (it edits `AGENTS.md`'s hub paragraph and `routing.md` too).
