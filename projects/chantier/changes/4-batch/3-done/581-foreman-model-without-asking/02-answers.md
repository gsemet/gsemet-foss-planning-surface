Short name: `foreman-model`

1. foreman-model-Q1: **Default Foreman model.** A: Sonnet by default, configurable like the other roles (2026-12-08).
2. foreman-model-Q2: **When an explicit yes is needed.** A: any agent or session on a model other than the configured one, with a question naming the role, the model and the effect on cost. What the user wrote (config, escalation, `fallback` list) already counts as the yes (2026-12-08).

3. foreman-model-Q3: **Who enforces it.** C, no CLI check: « Pas de CLI, règle stricte dans la carte du CoS pour vérifier qu’il lance le foreman avec le bon niveau. » (2026-12-08; first answer: « Je ne vois pas comment la CLI peut le faire »).
4. **Foreman context.** « Si possible il faut qu’il soit avec un autocompact bas, pas besoin de plus de 200K de contexte » (2026-12-08). Facts read the same day: the T3 Code thread launch takes no autocompact option; the user's `~/.claude/settings.json` has `autoCompactWindow: 300000`, which applies to every session; docs/proofs/claude-code.md "compact" measured sessions set to 300000 compacting around 165 to 170k (cap unproved).
5. foreman-model-Q4: **Foreman context.** C, nothing to do: « Laisse le comme ça pour le contexte. » (2026-12-08). The 200K wish of point 4 is out of scope.
6. foreman-model-Q5: **The right level.** Sonnet 5.5 at effort medium: « Oui c’est sonnet en médium pas High » (2026-12-08).
7. foreman-model-Q6: **Grilled enough.** A: specify, for the running batch (2026-12-08).

Spec critic: no, a narrow change (one setting and one card rule).

Destination: running batch batch-34.

9. foreman-model-Q7: **Copilot's Foreman.** A: Sonnet 5.5 too, the same rule on every host, as the specification wrote it (2026-12-08).
10. foreman-model-Q8: **The shipped escalation.** A: it stays automatic, as part of the configuration, as the specification wrote it (2026-12-08). No question is open.

8. Ticket summary: yes to post the shown comment with its plan, no demo: « Oui ajoute un commentaire » (2026-12-08).
Posted on https://github.com/gsemet/chantier/issues/582, 2026-12-08: comment https://github.com/gsemet/chantier/issues/582#issuecomment-7525292572; plan collapsed in the comment; demo none.
