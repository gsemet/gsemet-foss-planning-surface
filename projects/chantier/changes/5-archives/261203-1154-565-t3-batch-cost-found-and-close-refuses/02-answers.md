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
- Q8 (taken for the owner, from the spec-critic) After `close --unpriced --yes`, the archived CR pages show the last recorded cost figure marked as not final (final cost unknown), never as a final figure.
- Spec-critic fixes to apply: (a) `docs/use-cases.md`'s sentence saying a T3 Code steering thread `close` cannot read closes the batch with `Spent: unknown` is removed or replaced; (b) the `t3code` `own-session-id` sentence says `$T3CODE_THREAD_ID` exactly as the variable prints it, any prefix such as `mcp:` kept, never shortened and never added to (not every thread id has a prefix), and Evidence checks that wording; (c) say that this CR does not change `foreman transcript`, that `watcher-lines-start-a-watcher`, chained after this one, does, and owns finding 7 (no flat claim that the CLI never rewrites the id); (d) move Q5 to Q7 into the decisions, note the owner's confirmation under Q3, and drop the questions section.
- Fact (Chief of Staff, 2026-12-03, read from the machine's uv cache): eval run 7 ran a cached `uvx` build of `55ae4bba` (built 2026-12-02T15:59Z), not `36f7d4b`; only the cards were read at `36f7d4b`. Where the specification cites run 7 it says so, and every behaviour it relies on is checked in the current code.
- Precision (2026-12-03, checked): that cached build was made at 15:59Z from run 6's head `882959a`, whose CLI source is identical to `55ae4bba` (the same change before its rebase merge on `main`, hence the later commit date).
