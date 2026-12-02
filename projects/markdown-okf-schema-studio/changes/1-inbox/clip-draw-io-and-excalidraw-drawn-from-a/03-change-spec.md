# Change Specification: Clip of draw.io and Excalidraw drawn from a file

## 1. Goal

A reader of the docs, or of the owner's post, sees in a few seconds what Studio does since v1.14.0:
a Markdown document points at a draw.io file and an Excalidraw file with the `{drawio}` and
`{excalidraw}` directives, the preview draws both in the theme's colours, and when one file is saved
again the preview draws it again. The owner's words: "support de drawio et excalidraw directement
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
| A1, the clip | Name `drawio-excalidraw-files`; one clip, `Length` 5 to 30 s, aiming under 15 s; MP4, WebM, GIF in Git LFS, `poster.png` and the evidence files. On screen: both directives with an external file, both drawings in the theme's colours, one file change that draws again. Demo files small, readable, pretty: a flow for draw.io, a hand-drawn sketch for Excalidraw; neutral content, no personal data (section 4.2). |
| A2, version | The take installs the extension from the Marketplace (no `--vsix`); `check.json` names the version (`extensionSource` `marketplace`, `extensionVersion`). `doctor` failing on the display is a stop, reported; no fallback (section 5, step 1). |
| A3, order of work | Storyboard first: draft and one trial take in the CR's work folder, outside the repository, before any branch; hand-back `blocked approval: storyboard`; the owner edits the *(on screen)* rows; only then the take, render, check and the PR. The Driver edits no project file: a coder writes the scenario and the stage (section 5). |
| A4, destination | The GIF embedded in `docs/user/drawio.md` and `docs/user/excalidraw.md` under the feature; the WebM reaches the site's Videos page with no edit; the MP4 is the owner's, for his post. No release-note file and no CHANGELOG line (section 4.6). |
| A5, app-window work | A take never runs while another change runs app-window tests on the same machine; the clip CR `clip-mermaid-plantuml-and-vega-drawn-fro` takes after this one (section 7). |
| A6, requirements, skill, tests | No SwRS, no `requirements/` hand edit, no writing-skill change; `just clip-kit-test` (in `just check`) reads the shipped `clip.md` (section 4.5). |

## 3. Facts at the time of writing (2026-12-02)

- `origin/main` is `a24b009b` ("chore: version 1.14.1"). v1.14.1 is published on the Marketplace.
- The features: `{excalidraw}` (CR-527, PR #561) and `{drawio}` with `:page:` (CR-535, PR #570),
  both from GitHub issue #557, shipped in v1.14.0. Their pages: `docs/user/drawio.md`,
  `docs/user/excalidraw.md`. Both say "A file that is created or changed draws again", and that the
  drawing takes the theme: on Cream and White a draw.io diagram is "drawn as saved", on Dark the
  colours left to the theme are drawn light on dark; an Excalidraw scene is drawn as saved on Cream
  and White and with Excalidraw's dark filter on Dark; both on a transparent background.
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
  `paste`.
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
  `Setting filmed` (every Studio setting at its default, or the theme the answer to Q1 sets),
  `Filmed on` (platform, VS Code version and extension version, "from the Marketplace"), `Stage`;
- one `## <n>. <beat>` per beat, each with its pictures (the key frames of the take) and its table:
  `Time`, `Shot *(filmed)*`, one `Text <n> *(on screen)*` per beat, the one `Zoom` and the `Mark`
  rows (a mark around each drawing, and one around what the file change redraws). No `Badge` row
  unless the scenario presses a key; no "Expected paste" block (the clip pastes nothing);
- "Expected result": the scenario's check in prose (section 4.3);
- "Review notes": what is not filmed (the edit of the file in draw.io or Excalidraw: the scenario
  writes the saved file, section 4.3), the theme filmed and why, the measured render and redraw
  times, what the author did not check (motion, rhythm, the loop as watched).

The on-screen texts name the directives, for example `{drawio}` and `{excalidraw}` with their file
paths, so that A1's "both directives with an external file" reads on screen (how the directive text
shows is Q2).

### 4.2 The stage, `stage/`

Copied to the workspace by the scenario's `stage` map; small, readable at 1280x720 with the zoom,
neutral content (no person, company, place or date that is not invented, no personal data):

- one Markdown document (a neutral name, for example `design-notes.md`) with a heading, a sentence,
  a `{drawio}` directive and an `{excalidraw}` directive, each naming a file under `diagrams/` and
  `:caption:` (draw.io may use `:page:` if the file has several pages), sized (`:width:`) so both
  drawings and their captions are in one view at frame 0;
- `diagrams/flow.drawio`: a flow of a few boxes and arrows, colours that read on the filmed theme;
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

- `stage`, `open` (the document), `settings` (`workbench.editorAssociations` so Studio opens the
  document; the theme setting only if the answer to Q1 asks for one), `checks = { editMode: "off",
  paste: false }`;
- the stage texts exported as constants (for example `STAGE`, `DRAWIO`, `EXCALIDRAW`, `CHANGED`),
  each the stage file character for character, so the tests compare them (section 4.5);
- `setup(t)` off camera: reading mode, the filmed theme checked (`data-sphinx-preview-theme-mode`),
  both drawings at `data-render-state="rendered"` within a deadline, the page at the top, the
  pointer parked off the content;
- `run(t)`: the filmed beats of `clip.md`, every time from `clip.md`'s rows (the scenario holds no
  text or time of its own); the file change is a write of the saved version into `t.workspace`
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
  each exported stage constant equals its shipped stage file, byte for byte. This is what
  `just clip-kit-test` (a step of `just check`) runs on the shipped `clip.md`.
- `docs/demo-video/clip-kit/lib/check.test.mjs`: the new scenario added to "the shipped scenarios
  declare their checks", `{ editMode: "off", paste: false }`.
- `test/site/siteClips.test.ts`: one test per page ("the shipped draw.io page plays the drawio and
  Excalidraw clip as video", and the same for the Excalidraw page) that renders the shipped page and
  finds `<video src="../demo-video/clips/drawio-excalidraw-files/drawio-excalidraw-files.webm"`, and
  checks the WebM, GIF and poster exist; marked `@tests_req SwRS-MDOKFSTUDIO-CORE-095#S1` as its
  siblings. Each check reads the shipped file at the head under test, never a copy.

### 4.6 Docs pages, and what does not change

- `docs/user/drawio.md` and `docs/user/excalidraw.md`: one plain image line each,
  `![<alt>](../demo-video/clips/drawio-excalidraw-files/drawio-excalidraw-files.gif)`, under the
  entry of the feature: in "Three ways to write a diagram" (draw.io) and "Three ways to write a
  drawing" (Excalidraw), right after the directive example "kept in its own file". The alt text
  says what the clip shows. No other text of the pages changes.
- README: unchanged (a clip there is the maintainer's choice, not asked).
- `CHANGELOG.md`: no line. Release-process step 2: only `feat` and `fix` PRs add a `## Unreleased`
  line; `docs`, `test` PRs tick the template's Changelog checkbox with "No user-facing change".
- Release notes: none changed (`docs/releases-notes/`); the next release may carry the clip by the
  owner's choice (release-process step 3, and 7.1 for the MP4 in the GitHub release body).
- Requirements: no SwRS added or changed (constitution section 1 ties an SwRS to a feature or fix);
  the new site tests carry an existing marker. Run `just requirements-update` and commit only what it
  generates, with no hand edit; no `requirements/tiers/log.md` entry unless it changes a requirement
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

1. **Doctor.** The Driver runs `just clip drawio-excalidraw-files doctor` (from the base checkout,
   after `just dev`; with the clip folder of step 2 it is `fnm exec -- node
   docs/demo-video/clip-kit/clip.mjs <work folder>/drawio-excalidraw-files doctor`). A failure on the
   display (or ffmpeg, Node) is a stop: hand back `blocked` with the exact output. No fallback.
2. **Draft, outside the repository, no branch.** In the CR's `work/clip/drawio-excalidraw-files/`
   folder: the Driver writes the `clip.md` draft (4.1); a coder writes `scenario.mjs` and `stage/`
   (4.2, 4.3) there. No file in the code repository changes in this step.
3. **One trial take**, on that work folder with the kit (`setup`, `take`, `render`; no `--vsix`). It
   proves, per "A trial first": (a) the preview webview is in the screencast frames; (b) and (c)
   read here as "the file write reaches the preview and the redraw shows on screen" (the clip has no
   selection and no key press); (d) at least the storyboard's frame rate after retiming. A failure
   of (a) or (c) takes only the guideline's replacements, else stops and is reported. The key frames
   go in the draft as its pictures. The trial's `check.json` gives the extension version.
4. **Hand-back `blocked approval: storyboard`.** The Driver reports the draft's path, its pictures,
   the measured render and redraw times, the version filmed, and what the trial proved. The owner
   edits the *(on screen)* rows and says when done; the Driver brings the rest of the draft in line
   (a changed *(filmed)* row means a new trial take, then the same hand-back).
5. **Branch and take.** Only after the owner's word: the branch from `origin/main`; a coder moves the
   approved files into `docs/demo-video/clips/drawio-excalidraw-files/`, runs `just clip
   drawio-excalidraw-files all` (no `--vsix`), the self-check of the guideline's section 6 (every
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
- A comment on GitHub issue #557 (Q3).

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
- Host matrix (one line per cell; the clip films default settings, so no setting column):

| Host | VS Code | Extension | Expected | Proof |
| --- | --- | --- | --- | --- |
| Windows (the owner's machine) | 1.147.0 (pinned) | Marketplace 1.14.1 | both drawings drawn; the changed file drawn again; `check` passes | the take, `check.json` |
| macOS | 1.147.0 | Marketplace 1.14.1 | the same | not proved (no take there) |
| Linux | 1.147.0 | Marketplace 1.14.1 | the same | not proved (no take there) |

## 9. Questions for the Chief of Staff

1. **Theme.** A1 says "the drawings in the theme's colours". On Cream and White both drawings are
   drawn as saved; the theme's colours show only on Dark (draw.io's theme-left colours drawn light on
   dark, Excalidraw's dark filter). Film in Cream only, in Dark only, or switch Cream to Dark during
   the clip (a few more seconds, still under 15 s to aim for)?
2. **The directive on screen.** A1 says the clip "shows both directives". Studio's reading mode shows
   the drawings, not the directive text. Quote the directives in the captions, show the Markdown
   source next to Studio (a split at 1280x720), or open a block's source editor in edit mode?
3. **Issue #557.** The features came from GitHub issue #557. Post a comment there with the clip
   once merged (an owner-approved text), or nothing?
4. **Version drift.** A2 films the Marketplace. If a version newer than 1.14.1 is on the Marketplace
   at the take, film it (and `Filmed on` says it), or stop and report?
