# Retro: release v1.16.0

- [chantier] `release go` refused the screenshot upload until the CRs below were merged, though a version PR on top of a stack must exist before that merge: let a release push its branch and pictures before the merges, and keep go for merge, tag and publish.
- [chantier] Once the release PR was recorded, `release go` refused every action as "the user's to merge", so lifting the first guard needed a grant order and two more hand-offs: judge the action asked, not only the PR's merge.
- [chantier] After the merge, `handback --wait pipeline` was refused with "has no recorded PR": keep the merged release PR usable for a typed wait.
- [chantier] The heavy run ran several times because the pictures were added after it: upload pictures with the first push.
- [project] A changelog line gave a speed figure against an unreleased state (20,000 nested levels): state performance figures against the last published release.
- [project] Content nested over 256 levels is now cut and no changelog line says so: a PR that changes behaviour adds a "Changed" line.
