Short name: `foreman-model`

1. foreman-model-Q1: **Default Foreman model.** A: Sonnet by default, configurable like the other roles (2026-12-08).
2. foreman-model-Q2: **When an explicit yes is needed.** A: any agent or session on a model other than the configured one, with a question naming the role, the model and the effect on cost. What the user wrote (config, escalation, `fallback` list) already counts as the yes (2026-12-08).

3. foreman-model-Q3: **Who enforces it.** C, no CLI check: « Pas de CLI, règle stricte dans la carte du CoS pour vérifier qu’il lance le foreman avec le bon niveau. » (2026-12-08; first answer: « Je ne vois pas comment la CLI peut le faire »).
4. **Foreman context.** « Si possible il faut qu’il soit avec un autocompact bas, pas besoin de plus de 200K de contexte » (2026-12-08). Facts read the same day: the T3 Code thread launch takes no autocompact option; the user's `~/.claude/settings.json` has `autoCompactWindow: 300000`, which applies to every session; docs/proofs/claude-code.md "compact" measured sessions set to 300000 compacting around 165 to 170k (cap unproved).
