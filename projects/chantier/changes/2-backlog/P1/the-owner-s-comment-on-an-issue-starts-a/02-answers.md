# Answers

- Q1 (user, 2026-12-09): the trigger is a comment by the project's owner in a forge issue, e.g. "@chantier, grill this issue". It starts a Griller sub-session that studies the question and answers in the issue. A simple grill is enough: a pre-analysis waiting for a feasibility answer and maybe a P1/P2 classification or a rejection.
- Q2: for now only the project's owner can trigger it.
- Q3: the trigger runs on the server the watcher connects to: polling the forge API (about every 30 min), or better a webhook (it would have to cross the owner's WireGuard).
- Q4: the issue becomes an item (inbox/backlog) unless rejected; issue and CR stay in sync, the CR richer than the issue.
