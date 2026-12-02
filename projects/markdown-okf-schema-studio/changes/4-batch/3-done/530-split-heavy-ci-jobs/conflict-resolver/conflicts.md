# Conflicts: rebase of CR-530 on the CR-528 branch (head 0ba88fbe)

Rebase of the single commit 0efe2ffd "ci: run the integration and stress jobs in two parts"
onto `chantier/batch-11/cr-528-one-model-for-mermaid-plantuml-and-vega-`. Result: ebf0acf8,
no merge commit.

## requirements/tiers/log.md (one hunk)

Both sides added an entry under `## 2026-12-02`, right after the CR-535 entry.
- Choice: keep both whole entries, CR-528 "One model for Mermaid, PlantUML and Vega" first (the
  base's), then CR-530 "The heavy CI runs integration and stress in two parts", one blank line
  between them. The date headings stay newest first, one per date (project.guidelines.md); the
  guideline sets no order inside a date. No text of either entry changed. No BOM (file starts
  with `# U` as before), LF endings.

## Other files

All other files auto-merged. CR-528 (54022def..0ba88fbe) touched none of `.github/`, `justfile`,
`CONTRIBUTING.md`, `docs/how-we-test.md`, `AGENTS.md`, `scripts/`, `test/build`, `test/shared/`
(except `e2eGroups.ts`, which CR-530 does not touch), `test/integration/` or `.agents/`; so
`ci.yml`, the justfile and the docs keep CR-530's text unchanged. `git diff --check` is clean.

## Fast gate

Command as run, in the worktree: `just check` (output in
`work/scratch/check-after-rebase.log` of this CR's folder).
Result: exit 0, no failing line. The only W2 lines are the okfreq "Broken cross-link" warnings
on SwRS files (for example PALETTE-109, 153, 203, 217, 264), which do not fail the gate; they
are not in this change's files.
