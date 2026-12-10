# Release gate blocks images of a version PR on top of a stack

The release gate blocks the version PR on top of a stack from getting its images

Source: the owner, 2026-12-10, in the markdown-okf-schema-studio batch-13 Chief of Staff session,
verbatim: "J'ai mergé mais je veux lever cette restriction du garde fou de release" ("I merged, but I
want this release gate restriction lifted").

What happened: batch-13 (shape stack) had its release CR-584 open the draft version PR on top of the
stack. `release go` for the upload of its two screenshots answered: "CR-581 CR-582 CR-583 not merged:
every irreversible step waits for their merge" (`rails_release.py`, `_unmerged`; `release_go` says
nothing lifts it). The release-driver card counts any image upload to the forge as irreversible.

Effect: the owner asked for one stack topped by the release PR, merged in one go. The version PR could
not be completed before the stack under it was merged, so the owner merged the stack first, and the
long CI of the release PR has to run again once the images are in.

Wanted: in a stack batch whose version PR sits on top of the stack, the images and the push of that
draft PR do not wait for the merge of the CRs under it. Merge, tag and publication keep waiting for
the owner's word. How the gate is lifted (the upload no longer irreversible, or an owner's word that
lifts the wait) is for the grill.

## Second case: chantier batch-34, CR-599 (v0.17.0), a different block with the same effect

Added by the chantier batch-34 Chief of Staff on the owner's word, 2026-12-10, verbatim: "Oui il faut aussi
que tu rajoutes dans cette CR ce qui t'as empêché de faire toi aussi le push. Je vois pas pourquoi tous les
deux vous avez été bloqué alors que je vous avais demander le commit de release au dessus de la stack a
chacun" ("add to this CR what stopped you from pushing too; I do not see why you were both blocked when I
had asked each of you for the release commit on top of the stack").

Asked the evening before: "Je vais au lit. Fait une eval real 0.17 sur t3code. Tu es en autonomie pour
fournir demain matin le commit de release avec ci longue passée prête à release".

What happened: the release commit (07564810) and the long gate were done overnight. Every CR under it was
already merged, so `_unmerged` was not the block here. The push waited about six hours:

- `release go` answered `ask`: no approval, no grant, and the owner's request for a release commit "ready to
  release" counts for none of them. The release-driver card treats an image upload to the forge as
  irreversible, and this release commit holds three images, so the push itself needed the owner's word.
- `--wait approval` was refused: CR-599 had no recorded PR. The Driver handed back `blocked approval:` (A-16).
- The Chief of Staff did not read the overnight request as that approval and recorded no `order approve`.
- The Chief of Staff also did not ask for that word before the owner went to bed, although the push was
  foreseeable then.

Unblocked by order O-47 on 2026-12-10; the version PR is https://github.com/gsemet/chantier/pull/612.

The owner's answer to this explanation, 2026-12-10, verbatim: "Mais de quoi tu parles ? Envoyer une image
attaché dans une PR n'est pas irréversible ?" (they do not hold an image attached to a PR to be an
irreversible action). The inconsistency to settle: every other CR uploads PR screenshots without asking
(`.agents/guidelines/screenshots.guidelines.md`, PR 610), while the release-driver card makes any image
upload need the owner's word, and here it also held back the push of a branch holding committed images.

Wanted as well: a request for the release commit and its PR "ready to release" is enough to push the branch
and open the version PR, or the steering session asks for that word at the time of the request, not after the
work. Merge, tag and publication keep waiting for the owner's word.
