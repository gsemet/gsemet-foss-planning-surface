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
