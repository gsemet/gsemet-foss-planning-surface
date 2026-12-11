# Answers

## Request of the user (2026-12-11)

- "ok pour une CR de suivi pour les points SECURITY.md. planifie la tout de suite pour apres tout le reste": file the follow-up now, run it after all the other CRs of batch-14.

## Chief of Staff reading

- The CR is the one proposed to the user: the SECURITY.md points and the three files in the VSIX.
- It starts by re-reading the code as it is after CR-605: a point already closed is reported, not redone.
- An overstated restriction is fixed by correcting the text, or by a small code change that makes it true when that is the smaller and safer way; a missing proof is a test.

## Settled by the Chief of Staff (2026-12-11)

- This CR runs after CR-605. If an inherited PLANTUML_ALLOWLIST_URL still reaches PlantUML then, the CR makes the small change itself (the renderer drops or overrides it).
- The no-network build test covers the code that runs in the extension only; the preview page is bounded by its Content Security Policy, already tested.

## Answer of the user (2026-12-11)

- A new StRS in trust-security carries the no-network promise; approved text: "The extension collects no data and makes no network call of its own."
