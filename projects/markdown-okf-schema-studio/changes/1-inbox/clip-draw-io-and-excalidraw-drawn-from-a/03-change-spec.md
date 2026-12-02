# Change Specification: Clip of draw.io and Excalidraw drawn from a file

## 1. Goal

A reader of the docs, or of the owner's post, sees in a few seconds what Studio does since v1.14.0:
a Markdown document points at a draw.io file and an Excalidraw file with the `{drawio}` and
`{excalidraw}` directives, the preview draws both, as saved, on the Cream page, and when one file is
saved again the preview draws it again. The clip shows the document's text in the text editor beside Studio,
so the directives read on screen next to the drawings they make. The owner's words: "support de drawio et excalidraw directement
(fichier externe)", then "Faisons les clips" (2026-12-02).

The deliverable is one feature clip, `drawio-excalidraw-files`, made by the project's feature clip
process. That guideline rules wherever this text is silent, and a project rule wins over this text
(the conflict is reported):

- `docs/demo-video/guidelines/feature-clip-process.guidelines.md` (named "the guideline" below):
  "The storyboard first", section 1 (the kit, a take, "A trial first"), section 2 (the format of
  `clip.md`), section 3 (outputs and budgets), section 4 (docs page embed, release), section 6
  (self-check, review, commit, the PR body);
- `.agents/guidelines/local-worktree.guidelines.md`, "App-window tests";
- `.agents/guidelines/pull-request.guidelines.md` ("Screenshots in the PR", "Draft until mergeable");
- `.agents/constitution.md` (section 4: linear history, explicit paths, `just preflight`).

## 2. Settled (02-answers.md)

| Answer | What it fixes here |
| --- | --- |
| A1, the clip | Name `drawio-excalidraw-files`; one clip, `Length` 5 to 30 s, aiming under 15 s; MP4, WebM, GIF in Git LFS, `poster.png` and the evidence files. On screen: both directives with an external file, both drawings drawn as saved on the Cream page (A7), one file change that draws again. Demo files small, readable, pretty: a flow for draw.io, a hand-drawn sketch for Excalidraw; neutral content, no personal data (section 4.2). |
| A2, version | The take installs the extension from the Marketplace (no `--vsix`); `check.json` names the version (`extensionSource` `marketplace`, `extensionVersion`). `doctor` failing on the display is a stop, reported; no fallback (section 5, step 1). |
| A3, order of work | Storyboard first: draft and one trial take in the CR's work folder, outside the repository, before any branch; hand-back `blocked approval: storyboard`; the owner edits the *(on screen)* rows; only then the take, render, check and the PR. The Driver edits no project file: a coder writes the scenario and the stage (section 5). |
| A4, A12, destination | The GIF embedded in `docs/user/drawio.md` and `docs/user/excalidraw.md` under the feature; the WebM reaches the site's Videos page with no edit; the MP4 is the owner's, for his post. The clip goes into the next release's notes, which the Chief of Staff records for that release; this CR changes no release-note file and adds no CHANGELOG line (section 4.6). |
| A5, app-window work | A take never runs while another change runs app-window tests on the same machine; the clip CR `clip-mermaid-plantuml-and-vega-drawn-fro` takes after this one (section 7). |
| A6, requirements, skill, tests | No SwRS, no `requirements/` hand edit, no writing-skill change; `just clip-kit-test` (in `just check`) reads the shipped `clip.md` (section 4.5). |
| A7, theme | Cream only: no theme switch, no Dark. The scenario checks Cream off camera (4.3). |
| A8, directive on screen | The document's text editor beside Studio, each half of the window's width; the directives read in the text editor, the drawings in Studio; captions and framing follow from it (4.1, 4.3). |
| A9, issue #557 | Nothing posted on issue #557 by the Driver, the coder or the Spec-writer; the Chief of Staff proposes a comment to the owner at the PR and posts only approved text (section 6). |
| A11, the zoom | One zoom spanning both panes at about 1x; the trial proves the directive lines and the drawings read in the 960 px GIF; the owner reframes at the storyboard hand-back; no whole-window fallback (4.1, section 5 step 3). |
| A10, version drift | Film the Marketplace version when it is 1.14.1 or a later 1.14.x patch; a new minor or major (1.15.0, 2.0.0) is a stop reported to the Chief of Staff (section 5, steps 3 and 5). |

## 3. Facts at the time of writing (2026-12-02)

- `origin/main` is `a24b009b` ("chore: version 1.14.1"). v1.14.1 is published on the Marketplace.
- The features: `{excalidraw}` (CR-527, PR #561) and `{drawio}` with `:page:` (CR-535, PR #570),
  both from GitHub issue #557, shipped in v1.14.0. Their pages: `docs/user/drawio.md`,
  `docs/user/excalidraw.md`. Both say "A file that is created or changed draws again", and that on
  the Cream page a drawing is drawn as saved, on a transparent background.
- In the page, a drawing is `.myst-diagram[data-diagram-kind="drawio"]` or
  `[data-diagram-kind="excalidraw"]` (`src/core/render/diagramFigures.ts`), with
  `data-diagram-file` for a file, inside `a.myst-diagram-file`; when drawn it carries
  `data-render-state="rendered"` and holds an `img.myst-diagram-image` (`src/page/modules/diagramRuntime.ts`).
- The kit (`docs/demo-video/clip-kit/`): `node docs/demo-video/clip-kit/clip.mjs <clip folder>
  <step> [--vsix <path>]` takes any clip folder, so a trial runs on a folder outside the repository;
  `just clip NAME STEP` runs it on `docs/demo-video/clips/NAME`. With no `--vsix`, `setup` installs
  `GaetanSemet.markdown-okf-schema-studio` from the Marketplace and records `extensionVersion` and
  `extensionSource` (`lib/profile.mjs`). The pinned VS Code is `DEFAULT_CODE_VERSION` `1.147.0`
  (`lib/platform.mjs`). The helpers `t` gives include `t.workspace` (the workspace folder),
  `t.workspaceFile(name)`, `keyFrame`, `zoom`, `mark`, `record`; a scenario may use Node's `fs`
  (as `advanced-renderings-tour` and `figure-editor` do). `checks` accepts only `editMode` and
  `paste`. The kit films the whole VS Code window (the workbench page's screencast), so two editor
  groups side by side are in the frames; the profile hides the minimap, breadcrumbs, status bar and
  activity bar and turns `editor.wordWrap` on (`BASE_SETTINGS`, `lib/profile.mjs`).
- Two panes are already filmed: `docs/demo-video/clips/drag-list-item/` has the same file in Studio
  (left) and in the built-in text editor (right). Its `setup(t)` opens the file with no editor
  association (so in the text editor), runs Split Editor Right (`ControlOrMeta+Backslash`), focuses
  the left group (`ControlOrMeta+1`) and reopens it with Studio through the Command Palette
  ("Reopen Editor With...", then "Markdown OKF-Schema Studio"), each step checked with a deadline,
  then checks that exactly one text editor is beside Studio.
- Cream is the theme of a fresh workspace (`advanced-renderings-tour/clip.md`); the page shows it as
  `data-sphinx-preview-theme-mode="cream"`.
- The zoom (`docs/demo-video/clip-kit/remotion/src/Clip.tsx`): the scale is
  `min(MAX_ZOOM, cw / zoom.w, 0.86 * ch / zoom.h)` with `MAX_ZOOM` 2, so a rect as wide as the window
  plays at about 1x (a whole-window rect at 0.86, no magnification).
- `check.mjs` reads Studio's start mode from `verify.notes.readingMode` (its `takeLines`), which
  `setup` records with `t.record("readingMode", ...)` before the screencast starts.
- Every shipped clip so far was filmed from a VSIX built from a branch (their `Filmed on` rows);
  this is the first take from the Marketplace.
- The model clips: `docs/demo-video/clips/wide-table-auto-width/` (reading mode, no paste, one
  zoom, two marks, named key frames, 1280x720 at 15 fps) and `advanced-renderings-tour/` (diagrams
  waited on `data-render-state="rendered"` off camera).
- The shipped clips are tested by name: `docs/demo-video/clip-kit/lib/storyboard.test.mjs` (one
  test per shipped `clip.md`, one per stage file), `docs/demo-video/clip-kit/lib/check.test.mjs`
  (the test "the shipped scenarios declare their checks"), and `test/site/siteClips.test.ts` (one
  test per docs page that plays a clip, marked `@tests_req SwRS-MDOKFSTUDIO-CORE-095#S1`). Commit
  `b690afb7` is the pattern for the wide table clip.

## 4. What changes

### 4.1 The storyboard, `clip.md`

The format of the guideline, section 2, modelled on `wide-table-auto-width/clip.md`:

- front matter `title: Feature clip drawio-excalidraw-files`, `status`, `date`;
- `## Clip`: `Length` (aim under 15 s, at most 30), `Size` `1280x720 16:9` and `Frame rate` as the
  model clips unless the draft says why not, `Outputs`, `Cards | none`, `Logo | top right`,
  `Setting filmed` (every Studio setting at its default; the Cream theme, the default),
  `Filmed on` (platform, VS Code version and extension version, "from the Marketplace"), `Stage`
  (the document opened twice: in the text editor and in Studio, side by side, each half the width);
- one `## <n>. <beat>` per beat, each with its pictures (the key frames of the take) and its table:
  `Time`, `Shot *(filmed)*`, one `Text <n> *(on screen)*` per beat, the one `Zoom` and the `Mark`
  rows (a mark around each drawing, and one around what the file change redraws). No `Badge` row
  unless the scenario presses a key; no "Expected paste" block (the clip pastes nothing);
- "Expected result": the scenario's check in prose (section 4.3);
- "Review notes": what is not filmed (the edit of the file in draw.io or Excalidraw: the scenario
  writes the saved file, section 4.3), Cream only (A7), the two-pane layout made off camera, the
  measured render and redraw times, what the author did not check (motion, rhythm, the loop as
  watched).

Framing (A8, A11): the directives are read in the text editor, the drawings in Studio, in the same
frame. The captions say what happens (the directive in the text draws the file beside it; the file
saved again is drawn again); they need not quote the directives, which are on screen. No caption
claims the theme's colours: the drawings are drawn as saved on the Cream page (A7). The one zoom
spans both panes, at about 1x (a rect about the width of the window: section 3, the zoom); the marks
fall inside it (for example a directive line in the text editor, then its drawing, then the
redrawn part). There is no whole-window fallback; the owner reframes at the storyboard hand-back.

### 4.2 The stage, `stage/`

Copied to the workspace by the scenario's `stage` map; small, readable at 1280x720 with the zoom,
neutral content (no person, company, place or date that is not invented, no personal data):

- one Markdown document (a neutral name, for example `design-notes.md`) with a heading, a sentence,
  a `{drawio}` directive and an `{excalidraw}` directive, each naming a file under `diagrams/` and
  `:caption:` (draw.io may use `:page:` if the file has several pages). Short enough that its whole
  text fits the text editor's half of the window with no scroll (word wrap is on), and the drawings
  sized (`:width:`) so both, with their captions, are in Studio's half at frame 0;
- `diagrams/flow.drawio`: a flow of a few boxes and arrows, colours that read on Cream;
  written by hand as a minimal `<mxfile>` with its `<diagram>` pages only: no `host`, `agent`,
  `etag`, `modified` or `version` attribute (draw.io writes the editor's user agent there);
- `diagrams/flow.excalidraw`: a hand-drawn sketch (Excalidraw's hand-drawn font, `fontFamily` 5, and
  rough strokes), a few elements, `"source"` with no personal link;
- the saved version of the changed file (for example `stage/changed/flow.drawio`), not in the
  `stage` map: the scenario reads it from the clip folder and writes it into the workspace in
  `run`. Which of the two files changes, and what the change is (a box or step added, a colour),
  is the draft's proposal for the owner; the change must be visible at the zoom.

### 4.3 The scenario, `scenario.mjs`

Written by a coder, shaped like `wide-table-auto-width/scenario.mjs`:

- `stage`, `open` (the document), `settings` with no `workbench.editorAssociations` for the
  document (it opens in the text editor first, as in `drag-list-item`) and no theme setting,
  `checks = { editMode: "off", paste: false }`;
- the stage texts exported as constants (for example `STAGE`, `DRAWIO`, `EXCALIDRAW`, `CHANGED`),
  each the stage file character for character, so the tests compare them (section 4.5);
- `setup(t)` off camera, the two panes laid out as `drag-list-item/scenario.mjs` does: Split Editor
  Right, then the one group reopened with Studio by "Reopen Editor With..."; each step checked with a
  deadline; then exactly one text editor and one Studio preview; the two editor groups
  (`.editor-group-container`) each half the editor area's width within a few pixels, else
  "View: Reset Editor Group Sizes" (`workbench.action.evenEditorWidths`) through the Command Palette
  and the widths checked again; the text editor scrolled to the top with every line of the document
  in view; Studio in reading mode, recorded with `t.record("readingMode", ...)` as `"off"` before
  the screencast starts (what `check` reads for its start mode line), and in Cream
  (`data-sphinx-preview-theme-mode="cream"`, else the take fails); both drawings at
  `data-render-state="rendered"` within a deadline; the page at the top; the pointer parked off the
  content; no dirty tab. Which side holds which pane is the draft's proposal (the `drag-list-item`
  layout is Studio left, text right);
- `run(t)`: the filmed beats of `clip.md`, at the times of `clip.md`'s rows (the texts are
  `clip.md`'s alone); the file change is a write of the saved version into `t.workspace`
  (Node `fs`), standing in for a save from the editor; after it, `run` waits with a deadline until
  the changed drawing is `rendered` again and its `img.myst-diagram-image` `src` differs from the
  one before the write, then records the redraw time (`t.record`); key frames named for each beat
  (`keyFrame`), one zoom, the marks in turn;
- `verify(t)`: the document on disk is byte for byte its stage file; the unchanged diagram file is
  byte for byte its stage file; the changed file is byte for byte the saved version; the recorded
  redraw happened (both drawings rendered at the end, the changed one with a new picture). A result
  that differs from what the scenario expects is a finding against the feature, reported, never
  "fixed" in the scenario (guideline section 6).

### 4.4 Outputs and evidence

`just clip drawio-excalidraw-files all` (no `--vsix`), then the files the guideline lists in
`docs/demo-video/clips/drawio-excalidraw-files/`: `drawio-excalidraw-files.mp4`, `.webm`, `.gif`
(Git LFS by `.gitattributes`), `poster.png`, `contact-sheet.png`, `first-last.png`, `frames/*.png`
(the pictures of `clip.md`), `check.json`, committed together with `clip.md`, `scenario.mjs` and
`stage/`. `check` passes every line of the guideline, section 6, within the budgets of section 3
(MP4 10 MB, WebM 3 MB, GIF 3 MB at 960 px, the ladder reported if used).

### 4.5 Tests (in `just check` and the site tests)

Following commit `b690afb7`:

- `docs/demo-video/clip-kit/lib/storyboard.test.mjs`: a test "the shipped drawio-excalidraw-files
  clip.md reads as the clip the owner reviews" that parses the shipped
  `clips/drawio-excalidraw-files/clip.md` (size, frame rate, the captions' texts and times end to
  end, no badges, the zoom id and hold, the marks' ids and times inside the hold, no expected paste)
  and runs `validateStory` against a filmed record of the scenario's zoom and marks; and a test that
  imports the stage texts the scenario exports (`STAGE`, `DRAWIO`, `EXCALIDRAW`, `CHANGED`, as
  `STAGE_THEME` is imported from `theme-switch/scenario.mjs`) and compares each with its shipped
  stage file, byte for byte: the scenario's value against the file, never a file with itself. This is what
  `just clip-kit-test` (a step of `just check`) runs on the shipped `clip.md`.
- `docs/demo-video/clip-kit/lib/check.test.mjs`: the new scenario added to "the shipped scenarios
  declare their checks", `{ editMode: "off", paste: false }`.
- `test/site/siteClips.test.ts`: one test per page ("the shipped draw.io page plays the drawio and
  Excalidraw clip as video", and the same for the Excalidraw page) that renders the shipped page and
  finds `<video src="../demo-video/clips/drawio-excalidraw-files/drawio-excalidraw-files.webm"`, and
  checks the WebM, GIF and poster exist; both new tests carry `@tests_req
  SwRS-MDOKFSTUDIO-CORE-095#S1`, as their siblings. Each check reads the shipped file at the head under test, never a copy.

### 4.6 Docs pages, and what does not change

- `docs/user/drawio.md` and `docs/user/excalidraw.md`: one plain image line each,
  `![<alt>](../demo-video/clips/drawio-excalidraw-files/drawio-excalidraw-files.gif)`, under the
  entry of the feature: in "Three ways to write a diagram" (draw.io) and "Three ways to write a
  drawing" (Excalidraw), right after the directive example "kept in its own file". The alt text
  says what the clip shows. No other text of the pages changes.
- README: unchanged (a clip there is the maintainer's choice, not asked).
- `CHANGELOG.md`: no line. Release-process step 2: only `feat` and `fix` PRs add a `## Unreleased`
  line; `docs`, `test` PRs tick the template's Changelog checkbox with "No user-facing change".
- Release notes: the owner's destination holds (A4, A12): the clip goes into the next release's
  notes (release-process step 3: its GIF is the picture of the feature's highlight in
  `release-notes.md`; step 7.1: the owner puts the MP4 in the GitHub release body), and the Chief of
  Staff records that for that release. This CR still changes no release-note file
  (`docs/releases-notes/`).
- Requirements: no SwRS added or changed (constitution section 1 ties an SwRS to a feature or fix);
  the two new site tests carry the existing marker `@tests_req SwRS-MDOKFSTUDIO-CORE-095#S1`. Run
  `just requirements-update` and commit only its generated output, with no hand edit; no `requirements/tiers/log.md` entry unless it changes a requirement
  file.
- Writing skill: unchanged (constitution section 6: no rendered syntax changes).
- Constitution section 3 ("a behaviour change comes with a test that fails on the previous code")
  does not apply: no behaviour changes; the tests of 4.5 fail before this change because the
  shipped files they read do not exist.
- No product code (`src/`, `sphinx/`), no kit code (`docs/demo-video/clip-kit/lib/*.mjs` other
  than the two test files), no dependency. A kit change found needed is a finding reported to the
  Chief of Staff, not made in this CR.
- Commits: `docs: add the draw.io and Excalidraw files feature clip` (clip folder and the two
  pages) and `test: check the draw.io and Excalidraw clip's storyboard, stage and docs pages`, per
  the commit guideline and its allowed scopes.

## 5. The steps, with the hand-back points

1. **Doctor.** In the CR's worktree (at `origin/main`, no commit), `just dev` runs first; then the
   Driver runs the kit's `doctor` on the clip folder of step 2 (`fnm exec -- node
   docs/demo-video/clip-kit/clip.mjs <work folder>/drawio-excalidraw-files doctor`). A failure on the
   display (or ffmpeg, Node) is a stop: hand back `blocked` with the exact output. No fallback.
2. **Draft, outside the repository, no branch.** In the CR's `work/clip/drawio-excalidraw-files/`
   folder: the Driver writes the `clip.md` draft (4.1); a coder writes `scenario.mjs` and `stage/`
   (4.2, 4.3) there. No file in the code repository changes in this step.
3. **One trial take**, on that work folder with the kit (`setup`, `take`, `render`; no `--vsix`). It
   proves, per "A trial first": (a) the preview webview is in the screencast frames; (b) and (c)
   read here as "the file write reaches the preview and the redraw shows on screen" (the clip has no
   selection and no key press); (d) at least the storyboard's frame rate after retiming. A failure
   of (a) or (c) takes only the guideline's replacements, else stops and is reported. It also proves
   the two-pane layout of 4.3 (both panes in the frames, the directives readable in the text editor
   at the GIF's 960 px width). It also proves:
   - the half-width layout: the two editor groups each half the editor area's width within a few
     pixels, and the "View: Reset Editor Group Sizes" command (`workbench.action.evenEditorWidths`)
     run through the Command Palette evens them (the trial runs it once even when they are already
     even, and measures the widths after it); a failure is reported to the Chief of Staff, with no
     kit change;
   - the zoom (A11): one rect spanning both panes at about 1x, the directive lines and the drawings
     readable in the 960 px GIF;
   - the Marketplace install: `setup` with no `--vsix` installs the extension, and `extensionVersion`
     in `check.json` (with `extensionSource` `marketplace`) is the version the Marketplace serves at
     that time (read with `fnm exec -- npx vsce show GaetanSemet.markdown-okf-schema-studio`, the
     repository's `@vscode/vsce`). If the install fails or the versions differ: stop and report to the
     Chief of Staff; no `--vsix` fallback (A2).
   Then the version rule (A10), which stands on that proof: 1.14.1 or a later 1.14.x is filmed; a new
   minor or major is a stop, hand back `blocked` to the Chief of Staff with the version. The key
   frames go in the draft as its pictures.
4. **Hand-back `blocked approval: storyboard`.** The Driver reports the draft's path, its pictures,
   the measured render and redraw times, the version filmed, and what the trial proved. The owner
   edits the *(on screen)* rows and says when done; the Driver brings the rest of the draft in line
   (a changed *(filmed)* row means a new trial take, then the same hand-back).
5. **Branch and take.** Only after the owner's word: the branch from `origin/main`; a coder moves the
   approved files into `docs/demo-video/clips/drawio-excalidraw-files/`, runs `just clip
   drawio-excalidraw-files all` (no `--vsix`; the version rule of step 3 again), the self-check of the guideline's section 6 (every
   frame of the contact sheet and the named frames: framing, a tooltip, a dirty tab, a personal name
   or path), then 4.5 and 4.6, and commits with explicit paths. A text or time change after the
   approval goes back to the owner before its render (guideline "The storyboard first", step 4).
6. **Pull request**, draft until mergeable: the GIF inline in the body from the file at the PR's head,
   the MP4 and WebM linked by their raw URLs at that head; if GitHub does not play the LFS GIF, the
   three files go to the `-assets` side branch and the body says so; each render pushed updates the
   three links. The body says the version filmed and lists the host matrix (section 8). `just
   preflight` passes (on Windows, its static and security stages; CI runs the others). The owner
   reviews the cut in the PR and alone decides the merge.

## 6. Out of scope

- The clip `clip-mermaid-plantuml-and-vega-drawn-fro` (its own CR).
- Release notes, the announcement thread, the GitHub release body, the README.
- Any change to the draw.io or Excalidraw rendering, the kit, the site build or the Videos page.
- A clip of fences or image links (`drawio`/`excalidraw` fences, `![...](x.drawio)`), of `{figure}`
  or `{image}` with a drawing file, of clicks on a drawing, or of errors.
- Any comment on GitHub issue #557 by the Driver, a coder or the Spec-writer (A9: the Chief of
  Staff proposes one to the owner at the PR and posts only approved text).
- Dark and White themes, and a theme switch (A7).

## 7. Order and machine

The take (steps 3 and 5) never runs while another change runs app-window tests on the same machine
(`local-worktree.guidelines.md`, "App-window tests"), and the screen stays unlocked; a take
overwrites the system clipboard. `clip-mermaid-plantuml-and-vega-drawn-fro` takes after this CR:
`after` this one in the batch (its record is the Chief of Staff's, by `depends.json` in that CR or
`order after`), so the two clips never film at the same time.

## 8. Evidence

- The storyboard draft and the trial key frames, at the hand-back of step 4, and the owner's word.
- `check.json` at the PR's head: `passed: true`, every line of the guideline's section 6, the
  extension version and `extensionSource: "marketplace"`, VS Code `1.147.0`, the device scale, the
  work area, the platform; no absolute path, no user name. The redraw time the scenario records
  (the take's `verify.json`, in the kit's scratch folder) is quoted in the PR body and in "Review notes".
- `just check` green at the PR's head, its `clip-kit-test` step running the tests of 4.5 on the
  shipped `clip.md`; `test/site/siteClips.test.ts` green; `just preflight` passing.
- The PR body with the GIF inline and the MP4 and WebM links at the head.
- Host matrix (one line per cell; the clip films default settings and the default Cream theme, so
  no setting column; "1.14.x" is the Marketplace version filmed, A10):

| Host | VS Code | Extension | Expected | Proof |
| --- | --- | --- | --- | --- |
| Windows (the owner's machine) | 1.147.0 (pinned) | Marketplace 1.14.x | text editor and Studio side by side; both drawings drawn in Cream; the changed file drawn again; `check` passes | the take, `check.json` |
| macOS | 1.147.0 | Marketplace 1.14.x | the same | not proved (no take there) |
| Linux | 1.147.0 | Marketplace 1.14.x | the same | not proved (no take there) |
