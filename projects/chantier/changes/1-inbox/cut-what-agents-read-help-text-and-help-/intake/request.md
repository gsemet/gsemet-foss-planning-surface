# Cut what agents read: help text and help round trips

Cut what an agent reads: help text and help round trips.

The user, 2026-12-03: this much card text is not normal. The aim of the rework was to cut the cards read at start and to use progressive disclosure and the CLI's tools to the full.

Measured (cost study, 2026-12-03): cards and briefs read fell 60 to 70 %, then `help` gave it back: run 8 printed 858,000 characters of help for 297 requests (run 7: 287,000). Five topics are 42 % of the requests, asked by almost every agent of a role (`session-shell` 31, `inspector-audit` 26, `verifier-description` 22, `pr-extras` 13, `verifier-review-box` 11). 68 CLI usage errors, most of them a `help` request carrying the batch option every other command takes; `next` and `inbox` called without a required option; 54 `--help` calls.

Direction: what an agent reads must go down, not move. A role's start text does not grow. First shorten the most asked topics to what the role needs, and have the CLI print the needed line where it is needed instead of naming a topic. Then `help` accepts the batch option and several topics in one call, and the usage errors are removed. A brief carries a topic only when nearly every agent of the role asks it, after it is cut.

Done when, on the 5 CRs of the eval, help requests are under 60 (run 8: 297), usage errors under 10 (run 8: 68), help and card characters read are below run 7's, and no role starts with more tokens than before.
