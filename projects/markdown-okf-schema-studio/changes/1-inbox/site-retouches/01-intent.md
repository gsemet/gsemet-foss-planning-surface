# Six site retouches: How we ship, How we test, Requirements

## Intent

A visitor of the published site reads the How we ship, How we test and Requirements pages without
layout faults, and the Requirements home tells the truth about where each test marker sits.

## Decided (owner)

- One change request and one pull request for the six P1 items, with one round of screenshots
  (`site-group-Q1`, 2026-12-01), in batch-11.
- Requirements home, "The figures": the **Known issues** card goes; ten cards remain, two rows of
  five at the screenshot's width. The known issues stay listed on the behaviour pages
  (`site-cards-Q1`).
- Requirements home, "How it works": a `@tests_req` box on the SwRS says that a test of any level
  (unit, contract, simulated VS Code host or integration) checks one scenario of the behaviour; a
  `@tests_req` box on the StRS says that a test walks a path of the use case on the simulated VS Code
  host (faster); an `@accepts_req` box on the StRS says that a test walks the path end to end in real
  VS Code. `@tests_req` no longer seems to point at `@implements_req` (`site-diag-Q1`).
- How we ship: a new generic figure of the release steps replaces the 1.6.1 swimlane and the table of
  times. The introduction no longer announces "one real release, 1.6.1"; "What the release taught
  us" stays as it is (`site-ship-Q1`).
- How we test: the **Where** column goes, and "Simulated bench" becomes "Simulated VS Code host"
  wherever it names the level: the page, `CONTRIBUTING.md`, the glossary and the figure
  (`how-test-Q1`).

## Decided by the Chief of Staff (shown to the owner, no objection)

- The site's common table style changes on every page: tables take the full width, headers are
  aligned left, and short labels in the first column no longer wrap.
- The Tested by list of a scenario card gets the same inner margin as the GIVEN / WHEN / THEN columns.

## To grill

Nothing open with the owner; the spec lists its own open points.
