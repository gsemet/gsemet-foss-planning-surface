# Release v1.14.0

Release v1.14.0 of the Markdown OKF-Schema Studio extension, by the project's release process (`.agents/guidelines/release-process.guidelines.md`) and the release-notes rules it holds.

The owner's words (2026-12-02): "Tout est mergé. On va faire une release." Version v1.14.0 (answered: yes). No docs diagram in the notes. Post-merge steps: "auto" (the owner's word): the steering session merges the release PR and runs the steps the procedure asks a go for, this release only; the announcement stays the owner's.

Scope: everything on `main` since v1.13.0 (published 2026-11-27): Excalidraw and draw.io drawn natively in the preview on a common diagram renderer (CR-527, CR-535; closes the draw.io issue #557), the diagram integration aligned for Mermaid, PlantUML and Vega (CR-528), charts and diagrams taking the theme's colours (CR-536), the reader's scroll kept after a layout change (CR-532), a security scan job and the HOL findings fixed (CR-529, issue #556), the heavy CI split in parts and the local dev judges (CR-530, CR-534), the requirement tooling on okf-schema 0.19.0 (CR-533), PlantUML `!include` next to the diagram's own file (CR-526), the dependency updates taken by hand (CR-537) and six retouches to the published site pages. `CHANGELOG.md` `## Unreleased` and the batch-11 reports are the sources of the notes.

Owner actions the notes or the report must keep in sight (from CR-529's pull request): enable private vulnerability reporting, Dependabot security updates and secret scanning with push protection in the repository settings.

Known: the version push runs the heavy jobs again on `main` (CI rule 14) and is the final gate; the local runs of `npm run test:integration` and `npm run test:acceptance` fail on the author's Windows machine, on `main` too (inbox item `local-integration-acceptance-fail-on-windows`), so the heavy run on `main` HEAD stands as the real-window proof.
