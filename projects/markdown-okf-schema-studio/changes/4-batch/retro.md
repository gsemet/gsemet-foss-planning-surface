## 2026-12-10: CR-570, CR-571, CR-572, CR-573, CR-574, CR-575, CR-576, CR-577, CR-578, CR-579, CR-580, CR-581, CR-582, CR-583, CR-584 (critic: kept 3, dropped 8)

- [project] A blank line or duplicated heading in requirements/tiers/log.md after a rebase kept CI red and cost rounds and asks on CR-571, CR-572, CR-573 (and CR-581): make the log's rebase result valid by construction (one entry file per change, or a check-and-fix recipe run after every rebase).
- [chantier] `release go` refused the screenshot upload until the CRs below were merged, and after the release PR was recorded refused it again as "the user's to merge", so it took a grant order and several hand-offs, and the heavy run ran again once the pictures were added: judge the action asked (push, upload), keep go for merge, tag and publish.
- [chantier] After the merge, `handback --wait pipeline` was refused with "has no recorded PR": keep the merged release PR usable for a typed wait.
