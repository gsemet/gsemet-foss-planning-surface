# Retro, release 1.15.1

The version push, the tag, the Release VSIX run and Pages were green on the first attempt. What cost
time or needed a workaround:

- [project] Open VSX served 1.15.1 about 13 minutes after its publish step (9 minutes for 1.15.0), and the guideline gives no command for the "poll about once a minute" while an agent may not write a sleep loop: add the one-command form to step 6, `curl -sS -f -o /dev/null --retry 14 --retry-delay 60 --retry-all-errors <url>` (the shell tool's 10 minutes cap one call, so say to run it twice), and say a 404 up to 15 minutes is normal.
- [project] The notes folder was renamed from `2026-12-04-v1.15.1` to `2026-12-06-v1.15.1` when the PR date changed, but the CR's recorded drafts line kept the old path: the guideline says the folder is named by the PR date; have the release CR's facts name the folder by a pattern, or update them at the rename.
- [project] A single `acceptance (trust-security)` shard ran on the version push, so "every acceptance shard" in step 4 reads as one job: say in CONTRIBUTING which shards a release run lists, to avoid wondering whether a shard is missing.
- [chantier] `phase` refuses a detail over 40 characters only after the command ran with a long text: print the limit in `help` or in the card's `phase` line.
- [chantier] `gh run watch` of a CI run longer than the shell tool's 10 minutes returns by timeout, and the card's foreground wait has no form for it (same as the 1.15.0 retro): give the card the loop-free repeat (`lease hold`, then one bounded watch, then the list of jobs) as the wait to use.
