# Clip: Mermaid, PlantUML and Vega-Lite drawn from their own files

Short name: `clip-diagram-files`. Read [01-intent.md](01-intent.md) first. Every decision below comes
from [02-answers.md](02-answers.md) (item numbers in brackets). Every development rule is in the
project constitution (`.agents/constitution.md`) and the guidelines it links to; this spec does not
restate them. The process of a clip is
`docs/demo-video/guidelines/feature-clip-process.guidelines.md` (called "the guideline" below).

**Ordered after** `clip-draw-io-and-excalidraw-drawn-from-a` (the first clip CR) [4.5]: the Chief of
Staff records it with `chain clip-mermaid-plantuml-and-vega-drawn-fro after
clip-draw-io-and-excalidraw-drawn-from-a`.

## Goal

The owner asked for diagrams kept in their own files, "avec des jolis diagrammes genre sankey"
[1], and then "Faisons les clips" [2]. One feature clip shows that Studio draws a Mermaid Sankey
from a `.mmd` file, a PlantUML diagram from a `.puml` file and a Vega-Lite chart from a `.vl.json`
file, each by its own directive with a caption, in the colours of the theme [3, 4.1]. The
document's text editor stands beside Studio, so the three directive lines are on screen while the
drawings appear [5.2].

## What the shipped version does (read in the code at `a24b009b`, v1.14.1)

- `src/core/render/diagramKinds.ts` (`SHIPPED_DIAGRAM_KINDS`): the `mermaid` kind takes the
  `{mermaid}` directive and `.mmd` files; `plantuml` takes `{uml}` and `{plantuml}` with `.puml`;
  `vega-lite` takes `{vega-lite}` with `.vl.json`. The shared options are `:alt:`, `:width:`,
  `:align:`, `:caption:` (a numbered caption) and `:label:` or `:name:` (`docs/user/mermaid.md`,
  "Options").
- A `.mmd` file draws through the same path as a fence: `src/page/modules/mermaidPreview.ts`
  renders the source, then `repaintMermaidSvg` (`src/page/modules/mermaidTheme.ts`) calls
  `recolourSankey` on a drawing whose root has `aria-roledescription="sankey"`: nodes and links take
  the theme's chart palette instead of Tableau10, links are not multiplied (CR-536, PR #567, in
  v1.14.0). `test/page/chartCsp.test.ts` proves it in a real page on a fence
  (`SANKEY_DOCUMENT`). That the file form draws the same is read in the code, not yet seen: the
  trial take proves it (step 2).
- SwRS-MDOKFSTUDIO-DIAG-005 lists the Sankey's known issues: more than eight nodes repeat palette
  colours unevenly. The writing skill states that `sankey-beta` node names are ASCII only (no
  accents, even quoted).
- PlantUML draws with the built-in engine (`@plantuml/core`, no Java); a `.puml` file's local
  `!include` draws since CR-526 (PR #560, v1.14.0).
- A Vega-Lite file is drawn as a live SVG in the theme's colours; an author's own colour or
  `config` wins and stays fixed (`docs/user/charts.md`, "Your own `config`").
- The kit installs `GaetanSemet.markdown-okf-schema-studio` from the Marketplace when `--vsix` is
  absent and writes `extensionVersion` and `extensionSource: "marketplace"` in `check.json`
  (`docs/demo-video/clip-kit/lib/profile.mjs`). It films VS Code `DEFAULT_CODE_VERSION` (1.147.0,
  `lib/platform.mjs`).
- The kit films one VS Code window with its whole editor area, so two editor groups side by side
  are filmed together. `docs/demo-video/clips/drag-list-item/scenario.mjs` proves it: its `open`
  lists the file, which opens as text (no `workbench.editorAssociations` setting); its `setup(t)`,
  off camera, clicks the text editor, presses `ControlOrMeta+Backslash` (Split Editor Right) and
  `ControlOrMeta+1`, runs F1 "Reopen Editor With..." then "Markdown OKF-Schema Studio", and checks
  that exactly one text editor stays beside Studio. The result: Studio in the left group, the text
  in the right group; `t.frameOf()` then finds the preview frame as with Studio alone. It does not
  check that the two groups are equal halves: this clip's `setup` does (below), and the trial take
  proves it.

## The clip [4.1]

- Name: `diagram-files-mermaid-plantuml-vega`, folder
  `docs/demo-video/clips/diagram-files-mermaid-plantuml-vega/` (`clip.md`, `scenario.mjs`,
  `stage/`, the outputs and the evidence of the guideline's "Where things live").
- One clip, `Length` 5 to 30 s, aim under 20 s; the storyboard format of the guideline's section 2.
  A `Length` over 12 s says why in the review notes (guideline, first paragraph).
- Version: the Marketplace, no `--vsix` [4.2]: v1.14.1 today, or a later 1.14.x patch if one is
  published before the take. `clip.md`'s `Filmed on` row names the extension version that
  `check.json` records. A `check.json` with `extensionSource` other than `marketplace`, or with a
  version outside 1.14.x (a new minor or major), is a stop: the Driver reports it and nothing is
  shipped [5.5].
- **Layout: the text editor beside Studio** [5.2]. `stage/energy-note.md` is open twice in the one
  window: Studio in reading mode in the left group, the same file in the built-in text editor in
  the right group (the `drag-list-item` arrangement). `setup(t)`, off camera:
  - lays the two panes out with the `drag-list-item` steps above, each step checked with a
    deadline, then checks exactly one text editor and one Studio preview;
  - checks that the two editor groups (`.editor-group-container`) are each half the editor area's
    width within a few pixels; if not, runs "View: Reset Editor Group Sizes"
    (`workbench.action.evenEditorWidths`) through the Command Palette and checks the widths again,
    else the take fails;
  - records Studio's mode with `t.record("readingMode", mode)` before the screencast (the kit's
    `check` wants `readingMode` to be `"off"`), and fails unless it is `"off"`;
  - checks Cream (`data-sphinx-preview-theme-mode="cream"`), waits for the three drawings, puts
    both panes at the top and parks the pointer off the content. The text editor shows the three
  directive blocks, each with its `:caption:`; the document is short enough that the editor shows
  all of them without a scroll. The Sankey gets the width of the Studio half.
- Cream only (the default of a fresh workspace; `setup` brings the page to Cream if it is not)
  [5.3]; every setting at its default; `checks = { editMode: "off", paste: false }`.
- Framing [6.2]: one zoom whose rect spans both panes, so it plays at about 1x: the kit's
  `Clip.tsx` sets the scale to `min(MAX_ZOOM, cw / zoom.w, 0.86 * ch / zoom.h)`, so a rect of the
  whole window shrinks to 0.86 and nothing is magnified. Per beat, in turn, inside the zoom hold: a
  mark on the directive lines in the text editor, then a mark on the drawing they give in Studio.
  The trial take proves that the directive lines and the Sankey's labels read in the 960 px GIF; if
  they do not, the owner reframes at the storyboard hand-back.
  The beats' captions name the kind and its file (for example "A **Mermaid** Sankey from its own
  .mmd file"). Studio scrolls under the zoom only if the three drawings do not fit in its half (the
  `advanced-renderings-tour` way); the editor does not scroll. The loop ends on frame 0's view.
- The stage: one neutral Markdown document and the three files it names, small and readable, no
  personal data, no hard-coded colour in any of them (a colour set by the author stays fixed and
  would not show the theme). A starting point the storyboard may change:
  - `stage/energy-note.md`: a heading, one sentence, then three directives, each with `:caption:`
    and `:alt:`: `{mermaid} diagrams/energy.mmd`, `{uml} diagrams/supply.puml`,
    `{vega-lite} charts/output.vl.json`;
  - `stage/diagrams/energy.mmd`, the Sankey, the centre of the clip: `sankey-beta` with at most
    eight nodes, ASCII names, for example `Solar,Grid,40`, `Wind,Grid,35`, `Hydro,Grid,25`,
    `Grid,Homes,45`, `Grid,Industry,35`, `Grid,Transport,20` (seven nodes);
  - `stage/diagrams/supply.puml`: a short PlantUML diagram on the same theme (for example a
    sequence of three participants); it takes a local `!include` (for example the participants in
    `stage/diagrams/parts.puml`) if the trial shows it reads well, else none, and the review notes
    say which;
  - `stage/charts/output.vl.json`: a Vega-Lite bar or area chart with inline `values` (no data
    file), sized to fit the view.
- The expected result, the scenario's `verify` and the check before each mark, read from the page
  and from disk:
  - the Mermaid block is rendered (`data-render-state="rendered"`, an `img.myst-mermaid-image`), its
    SVG (decoded from the `data:` URL, as `test/page/chartCsp.test.ts` does) has
    `aria-roledescription="sankey"` and none of the ten Tableau10 colours;
  - the PlantUML block is rendered with an image and no `.myst-plantuml-error` is in the page;
  - the Vega-Lite block (`.myst-vega-diagram[data-myst-chart-kind="vega-lite"]`) is rendered with a
    live `.myst-vega-view > svg`;
  - each block shows its caption text;
  - exactly one text editor is beside Studio, and it shows the `{mermaid}`, `{uml}` and
    `{vega-lite}` directive lines;
  - every stage file on disk is byte for byte its `stage/` copy, and the workspace holds only the
    stage files.
- A drawing that differs from this (the Sankey in Tableau10 colours, a file message instead of a
  drawing, a missing caption) is a finding against the feature: it is not "fixed" in the scenario
  or the stage, the clip waits, and the Driver reports it with what the page showed [4.1].

## Order of work, with the hand-back points [4.3]

1. **Setup, then doctor.** In the CR's worktree at its base, before any commit: `just dev` first
   (`AGENTS.md`, "Setup"), then
   `fnm exec -- node docs/demo-video/clip-kit/clip.mjs <the CR's work folder>/clip/diagram-files-mermaid-plantuml-vega doctor`.
   With the dependencies in place, a failed `doctor` (the display, ffmpeg, the VS Code download) is
   a stop: the Driver hands back with `doctor`'s exact text; no fallback [4.2].
2. **Draft and trial, outside the repository.** A coder writes the draft `scenario.mjs` and
   `stage/` into `<the CR's work folder>/clip/diagram-files-mermaid-plantuml-vega/` (the CR folder
   in the planning surface, not the repository). The Driver writes the storyboard draft `clip.md`
   there and runs one trial take with the same command and step `all` (no `--vsix`). The kit's
   `render` writes the key pictures (`frames/`) beside the draft. The trial proves the guideline's
   points (a) and (d) and the expected result above; (b) and (c) do not apply (no selection, no
   chord). It shows whether the three drawings fit the Studio half (or need a scroll), whether the
   Sankey reads at half width, that the two groups are equal halves (`setup`'s check), that the
   directive lines and the Sankey's labels read in the 960 px GIF at about 1x, and whether the
   `!include` reads well. It also proves three things no shipped clip has proved, each a stop if it
   fails (the Driver hands back with the exact output; no `--vsix` fallback) [7.2]:
   - the Marketplace install with no `--vsix` succeeds (every shipped clip was filmed from a VSIX);
   - `check.json`'s `extensionVersion` is the version the Marketplace serves at that time (a 1.14.x
     patch, [5.5]), with `extensionSource: "marketplace"`;
   - "View: Reset Editor Group Sizes" (`workbench.action.evenEditorWidths`) runs from the Command
     Palette and leaves the two groups equal halves (run once in the trial even when the split
     already gives equal halves).
3. **Hand-back: `blocked approval: storyboard`.** The Driver hands back the path of the draft
   `clip.md` and its pictures. The owner edits the rows marked *(on screen)* and says when done; the
   Driver brings the rest of the file in line. A Sankey finding from step 2 is handed back instead,
   and the clip waits.
4. **Into the repository.** After the owner's approval, a coder moves the approved `clip.md`,
   `scenario.mjs` and `stage/` to `docs/demo-video/clips/diagram-files-mermaid-plantuml-vega/` and
   adds:
   - in `docs/demo-video/clip-kit/lib/storyboard.test.mjs`, a test that the shipped `clip.md`
     reads as the clip the owner reviewed (size, frame rate, the captions in order, end to end, the
     zoom id, the marks inside the hold, no badge, no expected paste), as the
     `advanced-renderings-tour` test does; and that each stage text the scenario exports (for
     example `STAGE`, `MMD`, `PUML`, `VEGA_LITE`, and `PARTS` when the `!include` stays) equals its
     shipped `stage/` file character for character, as the theme-switch test compares `STAGE_THEME`
     with `stage/handbook.md`. The scenario's `verify` compares the workspace files with the same
     constants;
   - in `docs/demo-video/clip-kit/lib/check.test.mjs`, the clip's
     `resolveChecks(checks)` equal to `{ editMode: "off", paste: false }`;
   - the GIF in the two docs pages and their two tests (see "Destination").
5. **Take, render, check.** `just clip diagram-files-mermaid-plantuml-vega all` (no `--vsix`), then
   the guideline's section 6 self-check: every frame of the contact sheet and the named frames, no
   tooltip, no personal name or path, no user name or home folder in any image. A change of text or
   time after the approval goes back to the owner before its render (guideline, "The storyboard
   first", step 4: the same hand-back as step 3). A change of the stage or the action is a new take.
6. **Pull request.** The commits, the push and the draft PR follow the project rules. The PR body
   shows the GIF inline from the file at the PR's head and links the MP4 and the WebM by their raw
   URLs at the same head; when GitHub does not play the GIF from the head (Git LFS), the three files
   go to the `-assets` side branch of `.agents/guidelines/pull-request.guidelines.md` ("Screenshots
   in the PR"). Each render pushed updates the three links. The owner reviews the cut in the PR;
   only the owner merges.

The Driver edits no project file: the coder writes the scenario, the stage, the tests and the docs
line [4.3]. Takes open a real VS Code window and overwrite the clipboard: none runs while another
change runs app-window tests on the same machine, and the screen stays unlocked [4.5].

## Destination [4.4]

- **Docs pages: two only** [5.1]. The same GIF, as a plain Markdown image with an alt text that
  says what the clip shows,
  `![...](../demo-video/clips/diagram-files-mermaid-plantuml-vega/diagram-files-mermaid-plantuml-vega.gif)`,
  in `docs/user/mermaid.md` at the end of "Options" and in `docs/user/charts.md` at the end of
  "Chart files" (the section that lists the shared options). Not in `docs/user/plantuml.md`. The
  site build turns each into the looping WebM.
- **Their tests.** In `test/site/siteClips.test.ts`, one test per page, as "the shipped editing
  page plays the renderings tour clip as video" does: the shipped `mermaid.md`, then the shipped
  `charts.md`, rendered and passed through `clipVideos`, holds a `<video>` of
  `diagram-files-mermaid-plantuml-vega.webm` with its poster and the GIF as fallback. Each of the
  two tests carries `// @tests_req SwRS-MDOKFSTUDIO-CORE-095#S1`, as the other page tests of that
  file do. Then `just requirements-update` runs, and only its generated output is committed (no
  hand edit of a generated field or index block).
- **Videos page.** Automatic: `videos.html` lists every clip with a WebM; its title is the clip's
  first `Text 1` row.
- **The next release** [7.1]. The owner's words (`intake/request.md`): "If the clip is not
  approved when the release v1.14.1 is prepared, it goes with the next release". v1.14.1 shipped
  without it, so the clip goes into the next release's notes: its GIF is the picture of the
  feature's highlight in `release-notes.md` (release-process step 3) and its MP4 is uploaded into
  the GitHub release body and attached to post 1 of the announcement thread (step 7.1). The Chief of
  Staff records that for that release. This CR changes no release-note file.

## What the project rules ask of this change [4.6]

- No requirement text changes: the clip films shipped behaviour (constitution, section 1 binds a
  behaviour change; there is none). No writing-skill change: no rendered syntax changes
  (constitution, section 6).
- **CHANGELOG:** none. The PR has only `docs` and `test` commits, which add no line
  (release-process step 2); the PR template's Changelog box says "No user-facing change".
- **Commits:** for example `docs: add the diagram files feature clip` (clip folder and docs page)
  and `test: check the diagram files clip storyboard` (the two test files); no scope on `docs` or
  `test`; attribution as `.agents/guidelines/git-commit-message.guidelines.md` says. Explicit paths
  only; the outputs and pictures go to Git LFS through `.gitattributes`; nothing under `out/`.
- `just clip-kit-test` (in `just check`) runs the new test on the shipped `clip.md`; the unit
  tests of `just check` run the two new `siteClips.test.ts` tests.
- **Issue comment:** none. This CR has no `issue:` line; neither the Driver nor the Spec-writer
  posts on any issue; the Chief of Staff proposes any text to the owner [5.4].
- `just preflight` passes (constitution, section 4; on Windows its static and security stages).
  The PR's CI: the simulated jobs and `security`; the visual jobs are skipped (`docs/` is not in
  `scripts/visual-scope-paths.txt`).

## Out of scope

- The draw.io and Excalidraw clip (its own CR, before this one).
- Vega (`.vg.json`), the image-link form, data files, the click that opens a file, the edit mode,
  a theme other than Cream, a theme switch, the `useJar` PlantUML pipeline.
- The GIF in `docs/user/plantuml.md`.
- Release notes, the announcement thread, the README, the writing skill, `src/`, `requirements/`.
- A newer VS Code than `DEFAULT_CODE_VERSION`.

## Evidence

- Step 2: the trial's `check.json` (`extensionSource: "marketplace"`, `extensionVersion` 1.14.x)
  and its key pictures, beside the draft in the CR's work folder.
- Step 3: the owner's approval of the storyboard, recorded in the CR's status.
- At the PR's head: `check.json` with every line of the guideline's section 6 passing, `verify`
  passed, the contact sheet and the named frames read; `just check` (with `clip-kit-test`) and
  `just preflight` green (with the two `siteClips.test.ts` tests); the PR's CI green.
- The PR body with the GIF inline and the MP4 and WebM links at the head.
