# CR-526 evidence plan (Driver)

No Investigator: the specification gives the diagnosis with file and line, read at the base
(`860e9424`), and the base has not moved.

The Verifier shows, at the pushed head:

- AC1, the real flow: the real render, the real page module and the real `PreviewController` /
  `PlantUmlController` on built bundles (a harness like CR-524's
  `changes/4-batch/3-done/524-correct-swrs-diag-032-after-cr-521-s-mer/work/verifier/harness.cjs`),
  two cases: a `{uml}` `.puml` file with a local `!include`, and a `plantuml` fence with one in a
  document pulled in by `{include}`. Base (detached worktree of `860e9424`):
  `data-render-state="error"` with `PlantUML file ... could not be read.`. Head:
  `data-render-state="rendered"`. Both logs.
- AC2: the new tests (render bases, session, apply path with the switch-during-await case) pass at
  the head and fail when copied into the base worktree.
- AC3: invented `from` refused; document switch clears the bases; a base dropped from the 1024
  remembered ids refused until a render brings it back. Adversarial additions: a raw-HTML
  `data-plantuml-base` in the document gives no accepted `from`; `useJar` on still serves no include.
- AC4: `git diff 860e9424..HEAD -- src/core/render/plantUmlIncludes.ts src/core/security/` empty
  apart from comments; the DIAG-054 to DIAG-061 tests pass unchanged.
- AC5: `git diff 860e9424..HEAD -- test/` removes or weakens no assertion.
- AC6: `just requirements-lint`; `just requirements-update` leaves no diff; DIAG-053 S3/S8 and
  DIAG-068 S8 read as the specification says; the `requirements/tiers/log.md` entry;
  `git diff 860e9424 -- requirements/tiers/strs/` empty.
- AC7: `docs/user/plantuml.md`, the CHANGELOG line, `just release-notes-check`.
- AC8: CI green at the head (read from the forge's check list); `just check`.

Host and default matrix: the table of the specification ("Host and default matrix"), four rows.
