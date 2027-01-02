# CR-719 rebase conflicts
rebase: done (second), 35a8f6a8 replayed onto db8e5200 (origin/main), new head c2cb9bb3, clean tree, no merge commit.
gate: the rules name no fast gate (none in chantier.yaml); `just check` NOT run, left to the caller by the prompt.
ran at c2cb9bb3: compile, bundle, bundle:web-host pass; page raw copy, localPaths, htmlExport, hostToPage 181/181;
  walks editing, editing-palette, trust, tables, preview 81/81 and review 14/14; test_workflows + test_requirements_log 138 passed;
  `just requirements-lint` pass (0 errors). `just requirements-update` changed nothing.
`just requirements-ids-check`: FAILED before the push, only on this CR's own old remote head:
  "SwRS-MDOKFSTUDIO-EDIT-141 is also added by origin/chantier/batch-16/cr-719-... (35a8f6a8)".
  No other ref adds that id (`git log --all`): no renumber; run it again after the force-with-lease push.
open: none

## CHANGELOG.md, `## Unreleased`
- Base added the CR-710, CR-707, CR-705 and CR-704 lines where the CR adds its line.
- Choice: all kept, the CR-719 line first.

## package.json, `scripts.test:breakout`
- Base added figureSizes, stickyBand, themeHosts, tocColumn and toolbarPlace; the CR added localPathsInChromium.
- Choice: base list, with localPathsInChromium after diagramPickInChromium (36 files, no duplicate, no BOM).

## test/build/test_workflows.py, expected `test:breakout` list
- Same choice and same place as package.json; base's new `out/test/walks` assertion kept.

## requirements/tiers/log.md (merged by git, bad form)
- The CR-719 entry followed the base's CR-718 entry with no blank line: one blank line added.

## test/walks/editing.test.ts (no conflict; walk new on the base)
- The comment of `copy()` said a first copy may be the browser's own; with CR-719 it holds the shown text.
- Choice: comment corrected, no code change. This adds the file to the CR's diff (one line).
