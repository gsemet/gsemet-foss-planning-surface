# Answers (user, 2026-12-23, relayed request then asked directly)

The user's go: "Tu peux faire cette demande"; "Ouvre un nouveau batch avec un nouveau foreman si besoin".

1. Colouring of the two excerpts: Pygments, a required dependency of okf-schema (always installed), not an extra.
2. The setting is one entry in `requirements/config.yml` naming the requirement to show. If the id is unknown or unusable (retired, no scenario, no code marker or no test marker): print a warning in the terminal and fall back to today's automatic choice. The report is still generated.
3. After the merge: publish 0.21.0 (the version pull request is prepared by the Chief of Staff; the user merges it). Studio waits for that version.

Decided by the Chief of Staff, told to the user: the setting lives in `requirements/config.yml` (not a command option).

Request details (from intake): excerpts are syntax-coloured, keep the file's real line numbers, and highlight the marker line. Colours must stay themable with the report's `--okfreq-*` CSS variables, neutral by default, and work in the single page, the site and the `--html-chunks` outputs.

Destination: running batch batch-03.
