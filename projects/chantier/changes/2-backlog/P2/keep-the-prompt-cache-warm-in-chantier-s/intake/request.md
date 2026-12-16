# Keep the prompt cache warm in chantier's agents, proven by measure

Keep the prompt cache warm in chantier's agents on Anthropic models, and measure it with precise data.

## The user's words (2026-12-14)

"J'aimerais que l'on regarde comment faire le max que l'on puisse quand on est dans Chantier avec les modèles Anthropic. Surtout au niveau des réglages possibles dans chantier." Then: "je veux que tu tests. Je peux te laisser lancer une campagne longue si tu veux. Mais il faut des donnée précise." In scope too: compaction when an agent goes idle. First idea: make subagents run every long command through a wrapper that wakes the model before the 5-minute cache expires, and force Claude subagents to use it.

## Measured by the Chief of Staff (10 days of chantier agents' Claude transcripts, all projects and evals; approximate)

Units: input-token equivalents (cache read 0.1, write 5m 1.25, write 1h 2, output 5); models are not price-weighted.

- Cost of expired caches: 51.6 M of 971 M (5.3 %). By role: coder 8.3 %, conflict-resolver 8.0 %, verifier 6.4 %, investigator 5.6 %, inspector 4.3 %, cr-driver 3.9 %.
- Estimated net saving of a wake before expiry during shell waits: 35.8 M (3.7 %). An estimate, not a trial.
- Native Claude Code subagents write 5-minute caches; T3 Code delegated sessions write 1-hour caches.
- cr-driver, 1-hour sessions (214): 1,312 waits over 5 min, 36 cold, 97.9 % of prompt tokens read from cache. 5-minute sessions (15): 50 waits over 5 min, 50 cold, 86.8 %.
- 1 h for every worker would cost about three times what it recovers (computed, not tried).

## Tried (Windows, Claude Code native subagents, Haiku)

- A detached process survives three ordinary calls of one subagent (150 s).
- `run_in_background` works in a subagent. The task is killed when the subagent gives its final response, and no notification follows. A subagent that waits in the foreground gets the whole output and a completion notification (120 s).
- So a candidate with no new code: background command, then foreground waits of about 4 min each.

## Documented, not tried

`subagentPromptCacheTtl`, `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL`, a `cacheTtl` in an agent file's `experimental` frontmatter (Claude Code 2.1.248+), `idleCompaction`; no documented native keep-alive and no documented way to trigger compaction at run end (code.claude.com/docs, prompt-caching and settings-reference).

## To prove

- From the transcripts, that the cache stays warm across waiting slices (cache read and write per request), for waits of 6, 12 and 30 minutes, on a real build or gate.
- The real cost with and without, per model used by the workers.
- The break-even number of slices.
- A background command longer than 10 minutes; Linux, macOS and Copilot.
- How to make agents follow the rule (brief, hook) without widening their permissions: a rule allowing a generic wrapper would allow any command.
- Which compaction controls chantier really has.

The measuring scripts and the prototype are in work/measures/.
