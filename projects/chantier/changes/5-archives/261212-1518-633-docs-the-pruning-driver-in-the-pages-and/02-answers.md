Short name: `docs-pruning-driver`
Destination: backlog P2 (the user asked for the CR, not for a batch)
Spec critic: no

- docs-pruning-driver-Q0 (the user, 2026-12-12): "ok fait la CR de doc".
- docs-pruning-driver-Q1 (from pruning-driver-Q10, the user: A): two CRs; this one is the docs-only one; the two full diagrams only (`how-chantier-works.svg`, `cr-lifecycle.svg`); the Pruning Driver drawn as a CR's Driver, with the doc pages. No release-notes entry (the release CR names the role).
- docs-pruning-driver-Q2 (settled by the Chief of Staff, an implementation detail): which pages list the Drivers is the writer's to find (concepts, role tables, the docs' own role list); AGENTS.md rules on screenshots and diagrams apply.
- docs-pruning-driver-Q3 (the user, 2026-12-12): the pointer from a user's request for mutation testing to the Pruning Driver goes into this CR, but light: wherever the Pruning Driver is presented (role tables, role lists, pages), add "(mutation testing)" in parentheses after its name, so a reader, the Chief of Staff included, links the request to the role. No new rule, no new card section. The release notes name the role (the user asked; the release CR holds it).
- docs-pruning-driver-Q4 (the user, 2026-12-12, after a Fable review that found the spec too heavy): "a few well-placed notes will be enough": no redrawn diagram, no box, no screenshots; one sentence in each of the two full diagrams' description and texts, plus the page edits. The `concepts.md` parenthesis is dropped from this CR (a card-side file; a card CR if wanted).
- docs-pruning-driver-Q5 (the user, 2026-12-12): "remet juste une parenthèse dans concepts.md mais ne passe pas la gate long": the one parenthesis `(mutation testing)` goes back into `skills/chantier/references/concepts.md` (Q4's drop is lifted for that one edit), and the user waives the long gate (no CI `scenario`, no local Windows `scenario` run) for this CR, knowing AGENTS.md owes it for a card-side file.
