# Answers

Short name: `clip-diagram-files`

1. 2026-12-02, owner: "support des directives fichiers externes pour puml, vega (avec des jolis
   diagrammes genre sankey)" (the feature, shipped in v1.14.0, PR #573 and PR #560).
2. 2026-12-02, owner: "Faisons les clips".
3. 2026-12-02, owner, answering the Chief of Staff: show Mermaid, PlantUML and Vega together. The
   Sankey is Mermaid's `sankey-beta`, not Vega's (the shipped Vega and Vega-Lite have no Sankey).
4. 2026-12-02, Chief of Staff, rulings:
   1. **The clip.** Name `diagram-files-mermaid-plantuml-vega`; one clip, 5 to 30 s, aim under
      20 s; the storyboard format of the guideline's section 2. It shows a `.mmd` Mermaid Sankey
      (the pretty centre), a `.puml` PlantUML diagram and a `.vl.json` Vega-Lite chart, each from
      its own directive with a caption, in the theme's colours. The demo files are small, readable,
      pretty, neutral content (for example an energy or budget flow for the Sankey), no personal
      data. The code is checked: a Mermaid `sankey-beta` file draws with the theme (CR-536) and the
      Vega-Lite file is one the shipped version draws. If the Sankey does not draw as expected in
      the shipped version, that is a finding against the feature: the clip waits, the Driver
      reports.
      Why: one clip tells "your diagram files draw in the page" for the three kinds the owner
      named; the Sankey answers his "jolis diagrammes genre sankey".
   2. **The version.** The Marketplace v1.14.1 (published 2026-12-02): no `--vsix`; `check.json`
      names the version. If `doctor` says the display cannot take it, the Driver stops and reports;
      no fallback.
      Why: the feature is released; a clip shows what a user installs.
   3. **Order of work.** The guideline's "storyboard first": the Driver writes the storyboard draft
      and one trial take with its key pictures in the CR's work folder (outside the repository,
      before any branch), then hands back `blocked approval: storyboard`; the owner edits the
      on-screen rows. Only then the take, render, check and the pull request with `clip.md`,
      `scenario.mjs`, `stage/`, the outputs, and the GIF inline in the PR body. The Driver edits no
      project file itself: a coder writes the scenario.
      Why: the owner sees and corrects the clip on paper before anything is filmed (guideline,
      "The storyboard first").
   4. **Destination** (changed since the owner's first word: v1.14.1 is already published). The GIF
      in the diagrams' docs page under the feature, the WebM on the site's Videos page, the MP4 for
      the owner's post; the next release's notes may carry it (guideline section 4,
      release-process steps 3 and 7.1). No release notes, and no CHANGELOG line beyond what the
      project rule asks for a docs or clip change.
      Why: the request's destination was v1.14.1, which shipped without waiting for the clip, as
      the request allowed.
   5. **Machine.** Takes open a real VS Code window and overwrite the clipboard; they never run
      while another change runs app-window tests on the same machine. This CR takes after the
      first clip CR, `clip-draw-io-and-excalidraw-drawn-from-a` (`after`).
      Why: one real window at a time on the machine; the first clip CR proves the kit on v1.14.x
      first.
   6. **Scope.** No requirements change, no writing-skill change. The spec says what the
      constitution requires of a clip change. `just clip-kit-test` runs in `just check` on the
      shipped `clip.md`.
      Why: a clip films shipped behaviour and changes no rendered syntax.
5. 2026-12-02, owner, through a questionnaire (relayed by the Chief of Staff), on the spec's two
   open questions and on the other clip of the same questionnaire:
   1. **Docs page:** "Uniquement mermaid et vega, 2 types de diagrammes". The GIF goes in two
      pages only: `docs/user/mermaid.md` (end of "Options") and `docs/user/charts.md` ("Chart
      files", where the shared options are listed); not in `plantuml.md`. One test of
      `test/site/siteClips.test.ts` per page.
   2. **"From a file" on screen:** "Éditeur de texte à côté". The document's text editor beside
      Studio, the three directives visible in the editor; each pane half the window, so the Sankey
      gets half. The captions and the framing follow.
   3. **Theme:** Cream only.
   4. **Issue comment:** none is posted by the Driver or the Spec-writer; the Chief of Staff
      proposes any text to the owner.
   5. **Version drift:** film a Marketplace patch of 1.14.x; a new minor or major on the
      Marketplace is a stop, reported.
6. 2026-12-02, Chief of Staff, ruling on the spec critic's framing finding:
   1. **Two panes, equal halves.** `setup` checks that the two editor groups are each half the
      editor area within a few pixels, re-evens them (View: Reset Editor Group Sizes) if not, and
      the trial take proves it.
      Why: `drag-list-item` proves two panes in one window, not equal halves.
   2. **Framing, ruling A.** The one zoom spans both panes and plays at about 1x (the kit's
      `Clip.tsx` scales a whole-window rect to 0.86; nothing is magnified). The trial take proves
      the directive lines and the Sankey's labels read in the 960 px GIF; if they do not, the owner
      reframes at the storyboard hand-back. No other fallback.
      Why: each beat marks the directive in the editor and its drawing in Studio, so the zoom must
      hold both panes; whether that reads is the trial's proof and the owner's call, not a second
      framing decided in advance.
7. 2026-12-02, Chief of Staff, on the clip 1 critic's points that apply here:
   1. **Next release.** The owner's own words (`intake/request.md`): "If the clip is not approved
      when the release v1.14.1 is prepared, it goes with the next release". The clip goes into the
      next release's notes (release-process steps 3 and 7.1); the Chief of Staff records that for
      that release; this CR changes no release-note file. This replaces "may carry it" in 4.4.
      Why: the owner already decided; "may" left it open.
   2. **Trial proofs.** The trial take also proves that the Marketplace install with no `--vsix`
      succeeds, that `check.json`'s `extensionVersion` is the version the Marketplace serves, and
      that "View: Reset Editor Group Sizes" (`workbench.action.evenEditorWidths`) works. If one
      fails: stop and report; no `--vsix` fallback.
      Why: every shipped clip was filmed from a VSIX, and no clip has used that command yet.
