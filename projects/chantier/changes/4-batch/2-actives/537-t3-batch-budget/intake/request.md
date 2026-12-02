# Measure a batch's spend and apply its budget on T3 Code

## The owner's words (2026-12-01), verbatim

« Il faut que l’on trouve le moyen de calculer le budget d’un batch dans T3: nouvelle CR à faire dans le prochain batch »

## What is asked

- A way to compute what a batch spends on T3 Code, so that its budget can be followed there.

## Looked up (2026-12-01, `b600ec4f`)

- `commands/cost/sessions.py`: a batch recorded on `t3code` has no cost (`cost pricing is not yet implemented for T3 Code (multi-provider transcripts)`; the Chief of Staff's part reads `not measured on this host`). `commands/cost/pricing.py` reads no price table on `t3code`.
- The session key chantier records on T3 Code is the thread id (`T3CODE_THREAD_ID`, `plugin_files.py`), not a transcript of the provider that runs the thread.
- Observed: a T3 Code thread on the Claude provider writes a Claude Code transcript in the user's `.claude/projects` folder. Nothing was checked for the other providers.
- Lead, not read: T3 Code keeps its own usage data in its user data folder (`usage-model-rates.json`, `usage-scan-cache-v17.json`, `statev2.sqlite`).

## Related, not merged

- `1-inbox/a-batch-s-host-cannot-change-claude-desk`: a batch recorded on `claude` and resumed on T3 Code does not count the spend of Drivers started in their own threads (confirmed on another project's batch, 2026-12-01, `intake/trial-result.md` there).
