# Upgrade mermaid to 13 and @vscode/test-electron to 4

See intake/request.md.

The owner asked on 2026-12-27 to merge the open Dependabot pull requests; two are major versions and
red, and the owner chose to handle them in batch-16 before release 1.19.0.

- #812, mermaid 12.4.1 to 13.0.0: does not compile (`src/page/modules/mermaidPreview.ts` lines 97
  and 152: `mermaidAPI` is gone from the `Mermaid` type, and a call matches no overload; run
  52119897786). Every diagram behaviour must stay: rendering, theme, comments on flowchart elements
  (PRs #837, #842).
- #810, @vscode/test-electron 3.1.0 to 4.0.0: job `static-windows-unit` was cancelled after about
  15 minutes (run 52119417861). Find whether the new version hangs there or the runner was slow.

Delivery: one PR from the CR's own branch with both upgrades, replacing #812 and #810. Changelog and
release notes name the mermaid major version.
