# Reader test (written from evidence/sample-release-notes.md alone, before any source, spec detail about the features, code or published notes)

## Item 1: See which change waits for which
- What: a new DAG tab in the web page's Batch section, drawing the batch's waits as a map: one card per change, layers top to bottom, an arrow from a change to each change that waits for it.
- Why: to follow what has to finish before what.
- What changed: before, the waits were drawn beside one long column, hard to follow; now a layered map in its own tab.
- How: `chantier web`, open the printed link, Batch, DAG, hover a card to light up its waits. Read-only: the order cannot be changed there.
- Unclear from the text: nothing blocking (the folder `chantier web` is run from is not said).

## Item 2: Get a guided demo of what was delivered
- What: a step-by-step walkthrough of the delivered changes in a separate running copy of the product; a helper (Demo driver) starts it and writes the steps, changes no code; the Chief of Staff guides, the user clicks.
- Why: judge changes by using them, not only by reading pull requests.
- What changed: new ("you can now"); before, implicitly, pull requests only.
- How: ask the Chief of Staff, or accept its offer at a batch's end or when a stack is ready to merge; at the computer where the project runs; start command from the `demo:` line of the `chantier` section of AGENTS.md, else the project's documentation. A demo approves nothing.
- Unclear from the text: nothing blocking.

## Item 3: Limit the agents working at once across your projects
- What: one limit on Drivers (agents working on one change each) for all projects of a planning surface (a folder outside the code repositories holding several projects' plans).
- Why: several projects together could run more agents than wanted.
- What changed: before, each batch limited only its own Drivers; now one limit for the whole surface.
- How: `surface.slots` in the chantier.yaml at the surface's root, or web Configuration > Limits > "Drivers at once on the surface"; default no limit. At the limit a new change does not start and chantier says why. A freed place is held (`surface.reservation`, default 3m) for a waiting project using the smallest share of its own limit. Lowering stops no running Driver.
- Unclear from the text: "its own limit" (each batch's limit) is understandable from the first sentence.
