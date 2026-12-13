# Release the work of batch-14

Release the work of batch-14 as one version pull request on top of the stack, with a green heavy CI run on the top branch, ready for the owner to merge in the morning.

The owner went to bed on 2026-12-12 and asked for no interruption before the stack is there with the release CR green on top of it. The owner picks nothing: the Release driver picks the version and says why in the pull request body.

Procedure: the project's own, in `AGENTS.md` and `.agents/guidelines/release-process.guidelines.md` ("The steps of a release" and "The version PR on top of a stack"): version commit on the top branch, release notes folder, the heavy run dispatched on the top branch, the version pull request marked ready only when that run is green. The owner reviews the notes in the version pull request and merges the whole stack by rebase, bottom up.

Grant: none. Every irreversible action (tag, publication) waits for the owner.
