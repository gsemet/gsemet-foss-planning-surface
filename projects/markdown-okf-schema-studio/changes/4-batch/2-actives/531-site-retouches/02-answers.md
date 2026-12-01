# Answers

Short name: `site`

Grilled by the Chief of Staff with the owner, 2026-12-01. The owner asked for the six items in
batch-11 ("les six retouches du site dans le batch en cours"). The parts' intakes are in
`intake/parts/`, the screenshots in `evidence/`.

1. `site-group-Q1` (owner): "One CR for all six". One PR, one round of screenshots.
2. `site-cards-Q1` (owner): remove the **Known issues** card from "The figures" on the
   Requirements page; ten cards stay, two rows of five at the screenshot's width. The known
   issues stay listed elsewhere on the site.
3. `site-diag-Q1` (owner): "Checks one scenario, any level". The SwRS `@tests_req` box says that a
   test (unit, contract, simulated VS Code host or integration) checks one scenario of the behaviour.
   This replaces the owner's first words ("une transition dans un test d'intégration"). The StRS
   `@tests_req` box says it walks a path of the use case on the simulated VS Code host (faster),
   and an `@accepts_req` box on the StRS says it walks the path end to end in real VS Code. That
   follows `requirements/guidelines/project.guidelines.md`, "Benches". `@tests_req` no longer
   seems to point at `@implements_req`.
4. `site-ship-Q1` (owner): "New step figure, generic". A new figure of the release steps replaces
   the 1.6.1 swimlane and the table of times: the work is done with the Chief of Staff, and at its
   end a release CR writes the release notes and presents them to the human; the human approves,
   CI makes the release, and the agent monitors it and watches its effect on the Marketplace.
   The introduction no longer announces "one real release, 1.6.1"; "What the release taught us"
   stays as it is.
5. `how-test-Q1` (owner, 2026-11-27): the **Where** column goes, and "Simulated bench" becomes
   "Simulated VS Code host" everywhere it names the level (page heading, `CONTRIBUTING.md`,
   glossary, figure).
6. The Chief of Staff's choices, shown to the owner on 2026-12-01 with no objection:
   - How we ship columns: the site's common table style changes on every page. Tables take the
     full width, headers are aligned left, and short labels in the first column no longer wrap.
   - Tested by margin: the list gets the same inner margin as the GIVEN / WHEN / THEN columns.
7. Rulings of the Chief of Staff on the specification's open points (2026-12-01):
   - "What the release taught us" stays as it is, except its opening words: "The same afternoon"
     pointed at the removed timeline and becomes "After release 1.6.1". The sense does not change.
   - The figure may show the owner's two steps as five boxes (the actions they name), grouped so
     that the two steps are visible. The list below it keeps the owner's two items.
