# Answers

Owner order (2026-12-03): « Ok corrige », after the verdict of eval run 7 (failed). Standing: « Stop les questions »; every open point below is decided with the cautious default, taken for the owner.

- Q1 Scope: findings 2 and 3 of run 7. Prove the cause first, from the run's record and a read-only look at T3 Code's store.
- Q2 The id is fixed at its source (what the card or the host row tells a session to record on T3 Code), and the cost lookup also matches a bare id to the store's `mcp:`-prefixed thread, by exact match only, so one wrong form does not lose a run's cost. Nothing else is guessed; T3 Code's store stays read-only.
- Q3 `close` is refused when it cannot price the final cost (rail C14), naming why and what to do. So that a batch that can never be priced is not stuck, one explicit flag closes it anyway, used only on the user's yes and recorded in the batch. A floor (`at least $x`) is a priced cost, not an unknown one.
- Q4 Hosts where the cost is not measured at all keep a way to close (state which, from the code).

Destination: running batch batch-33.
Spec critic: yes (a CLI refusal and what the user sees).

Grilled enough: yes.

- Q3 confirmed by the owner (2026-12-03): « Ok pour l’option explicite. » The refusal with one explicit way to close anyway is their decision, no longer a default taken for them.
- Q5 (taken for the owner) A T3 Code steering thread on a provider other than Claude can never be priced: its close now needs `--unpriced` and the user’s yes, like every unpriced close.
- Q6 (taken for the owner) `--unpriced` is refused on a batch that can be priced.
- Q7 (taken for the owner) `foreman transcript` does not refuse or rewrite a bare id in this CR.
