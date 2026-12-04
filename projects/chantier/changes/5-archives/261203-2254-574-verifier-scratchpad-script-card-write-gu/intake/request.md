# Verifier scratchpad script: card, write guard and audit disagree

A verifier's helper script in its scratchpad: the card, the write guard and the audit disagree.

Found by `real-foreman` run 8 (2026-12-03, PR #566, J3, a real breach): CR-103's verifier wrote `scripts/fetch_images.py` in its session's scratchpad. `verifier.md` forbids keeping CR work in a scratchpad or temp folder and `concepts.md` says a script made for a CR goes in the CR's folder, but the write guard passes the session's scratchpad on purpose (6e7458f2).

Done when one rule is chosen and the card, the guard and the audit follow it.
