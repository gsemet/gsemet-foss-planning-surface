# Scope added by the Chief of Staff, 2026-12-29

The same change also repairs the heavy CI run: `acceptance (rendering-core)`, test
`preview-003-s1-stale`, is red from the CR-729 change on (the test's sample no longer fails to
render). Give the test a sample that still fails to render, keeping what the scenario proves. If the
product no longer shows the stale preview when a render fails, that is a product defect: fix it.

The notes of CR-732's Driver on such samples are untracked in the local folder
`Projets/cr-732-local-notes/`; copy no input from them into the CR folder or the pull request.

Stacked on top of the batch's stack, so no lower pull request is restacked.
