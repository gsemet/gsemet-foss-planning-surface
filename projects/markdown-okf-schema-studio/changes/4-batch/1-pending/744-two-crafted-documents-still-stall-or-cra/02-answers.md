## Owner's answer (2026-12-29)

Fix both in batch-16, before the 1.19.0 release. Public folder: names only, no input, no size, no
reproduction. The private inputs are untracked in the local folder `Projets/.private-cr729-backup/`;
tests that need them must not publish a working reproduction of a case that stays open.

## Spec writer's questions, decided by the Chief of Staff (2026-12-29)

1. The full-size documents become committed tests in a later change, once 1.19.0 is published.
2. No GitHub security advisory: the changelog line is enough (the owner may say otherwise).

## Added by the Chief of Staff (2026-12-29)

A third case, a crash in the Markdown parser seen while specifying the HTML writer crash, joins this
change. Private inputs, untracked: the local folder `Projets/.private-cr736-backup/` (case C).
Names only in this public folder.
