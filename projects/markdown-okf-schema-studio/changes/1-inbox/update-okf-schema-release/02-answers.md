# Answers

1. okf-schema-Q1 (2026-11-26), "which okf-schema version should the next batch's CR target, with
   0.18.1 already in use and 0.19.0 on PyPI since this morning?" Answer: the latest release at the
   start of the next batch, at least 0.19.0. The owner chose, verbatim: "A. Dernière version (reco.)".

Destination: next batch (3-ready).

- 2026-12-01, Chief of Staff, shown to the owner with no objection: the latest release on PyPI
  at the start of batch-11 is okf-schema **0.19.0**; the target is `okf-schema>=0.19.0`, with
  `uv.lock` at 0.19.0. The owner asked for it in batch-11.
- 2026-12-01, Chief of Staff, rulings on the specification's open questions:
  1. The W2 warnings (26 old, 9 new) stay in this CR. They are explained in the PR, and no
     follow-up is filed now.
  2. The dated entry in `requirements/tiers/log.md` stays, as for the 0.18.1 bump.
