# Hide technical HTML comments by a list of prefixes in settings

issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/828

## Goal

Tools such as MarkSpec write HTML comments as technical markers (`<!-- markspec:begin -->`,
`<!-- markspec:end -->`, `<!-- markspec:end-list -->`). The preview shows each one as a gray
"comment" chip, which reads as review feedback. Turning `preview.showComments` off removes these
chips, but also hides the real feedback.

After this change, the user lists prefixes in a setting. With `markspec:` in the list, the three
markers above show no chip and leave no empty row, and every other comment shows as before. A web
application that embeds the Studio has no settings: it passes the same list to `createStudio`, and
can change it later without creating the Studio again.

Destination: the running batch, batch-16.

## Decisions

From `02-answers.md`, 2026-12-27:

| # | Decision | By |
| --- | --- | --- |
| D1 | A setting, not a fixed addition of `markspec:end-list` to the code. | Owner |
| D2 | The user gives prefixes: `markspec:` hides `markspec:begin`, `markspec:end`, and so on. | Owner |
| D3 | The change is a change request of batch-16; the grill is closed. | Owner |
| D4 | The reporter of issue #828 is answered with the choice made. The drafted comment (`work/issue-comment.md`) is approved for publication as written. | Owner |
| D5 | The setting is named `markdownOkfSchemaStudio.preview.hiddenComments`. | Owner |
| D6 | Each entry is trimmed, and dropped if nothing is left. | Griller, told to the owner |
| D7 | The setting is read from the user and workspace settings, not per folder. | Owner |
| D8 | `StRS-MDOKFSTUDIO-REVIEW-004` stays unchanged. | Griller, told to the owner |
| D9 | The web application that embeds the Studio can pass the list too, in this change. | Owner |
| D10 | In the embedded Studio, the list can change after creation: the option in `createStudio`, plus a method that changes the list without creating the Studio again. | Owner |
| D11 | The Copilot canvas stays without a list in this change. | Owner |

## Behaviour

"Listed" means: the text of the comment, trimmed, starts with an entry of the list, trimmed. The
table holds for the VS Code setting and for the list an embedding application passes.

| Case | Result |
| --- | --- |
| Listed comment, on its own line or inside a paragraph, heading, list item or table cell | No chip, no comment wrapper, no empty row |
| Several comments on one line, one of them listed | Only the listed one is hidden |
| `<!-- see markspec:begin -->` with the entry `markspec:` | Chip: the prefix is not at the start |
| `<!-- MarkSpec:begin -->` with the entry `markspec:` | Chip: the comparison is case-sensitive |
| Entry `markspec:*` | `*` is a plain character: it does not match `markspec:begin` |
| Entry `markspec:end-list` | Hides that marker only; `markspec:begin` and `markspec:end` keep their chip |
| Entry `" markspec: "`, with spaces around it | Same as `markspec:`. A trailing space does not count either: `"note "` also hides `<!-- notebook -->` |
| Empty entry, or an entry of spaces only | Ignored: it does not hide every comment |
| Empty list (the default) | Same page as today |
| Built-in tool comments (`markdownlint-`, `prettier-ignore`, `toc`, `/toc`, `cspell:`, `vale `) | Hidden as today, whatever the list holds: the list adds to them |
| Comment starting with TODO, or the word TODO in the text, with the entry `TODO` | The green TODO chip stays |
| Review thread (`<!-- THREAD` block, or thread markers stored in the file), with a matching entry | Unchanged |
| Content between two listed markers | Shown |
| Marker in inline code or in a fenced code block | Shown as code |
| Markdown source | Never changed by the list, also after an edit in the visual editor |

## What changes

File and function names are those of `main` at `1b846272`.

### The setting

- `src/core/configuration/settingsRegistry.ts`: one more entry in `PREVIEW_SETTINGS`,
  `hiddenComments`, a list of strings, default `[]`. Its full name is
  `markdownOkfSchemaStudio.preview.hiddenComments` (D5).
- This is the first list setting: `SettingSchema.type` accepts only `boolean`, `number` and `string`.
  It gains the array type, with string items.
- The value is normalized on read: a value that is not a list gives `[]`, entries that are not
  strings are dropped, each entry is trimmed, and an entry with nothing left is dropped (D6). The
  result is a new list.
- The entry declares no `scope`, as `showComments`: VS Code then reads the user and workspace
  settings, and no value per folder (D7).
- The page does not need the value, so the entry has no `boot`.
- Its `markdownDescription` (700 characters at most, checked by a test) says: prefixes, compared with
  the start of the comment, case-sensitive, no wildcard, an example with `markspec:`, and that TODO
  chips and review threads are not affected. Its `order` is unique; 27 is free, after the other
  preview settings of that group.
- `package.json` is generated with `just generate-settings`, never edited by hand.

### The renderer

- `src/core/render/commentMarkers.ts`: `convertCommentMarkers` receives the list. A listed comment
  takes the path of the tool comments: it stays a plain `html` node, so there is no chip and no
  `okf-comment` wrapper. Both places that call `isToolComment` (a node of several comments, and a
  single comment) apply the list.
- `commentNode` recognizes a thread block first, then TODO. The list must not hide either, so it
  applies only to a comment that would otherwise become a gray chip.
- `src/core/render/mystRenderer.ts` (pass "comment markers") passes the list from the render context.
  Included files go through the same pass, so their comments follow the list too.

### The list as a render input

The chips are written when the page is rendered, so the list travels with the render, as
`enabledMystExtensions` does today:

- `RenderOptions`, `SourceRenderInput` and `RenderStage` in `src/core/render/renderPipeline.ts`,
  `MystRenderContext` in `src/core/render/mystTypes.ts`, and
  `src/core/render/mystRenderContext.ts`. It is plain data: `SourceRenderInput` crosses to the render
  worker.
- Every key that identifies a render includes it, else old chips come back from a cache:
  - the chunk cache key in `src/core/render/incrementalRender.ts` (beside `extensionsKey`);
  - `pageKey` in `src/core/comments/inFilePlacement.ts`;
  - `SharedRenderKey` in `src/session/sharedRenders.ts`.
- Every render of a session uses it:
  - the preview itself, `src/session/sessionFactory.ts`;
  - the baseline of the comparison with an earlier text, `src/session/features/baselineDiff.ts`;
  - the placement check of a new review comment, `src/session/features/placementContext.ts`, which
    takes the list the shown render used (kept on the stage), not the current setting.

### A change of the list in an open preview

`onSettingsChanged` in `src/session/hostEvents.ts` reads the preview settings again but shows the last
render again: only a PlantUML change, or an outdated page, renders the document.

- When the normalized list differs from the previous one, each open preview renders its document
  again and the chips follow. A hidden preview does so when it is shown, as for its other renders.
- When the list is the same, nothing changes: the other preview settings, `showComments` included,
  still cause no render.
- Trap: the method takes the document of the active editor first, and renders only if it is the one
  of the preview. A user who edits `settings.json` has that file as active editor, so the PlantUML
  condition copied as is would render nothing. The render must use the preview's own document in that
  case.
- With a block editor open in the preview, the render waits until that editor closes, so the text being
  typed is kept. The model is the render after a theme change (`notifyTheme` in
  `src/session/features/viewState.ts`): `deferWhileEditing` with a key of its own, then
  `refreshPreviewDocument`. Trap: `refreshOpenDocument` without its dependency flag skips a document
  whose revision did not change, which is the case here.

### The embedded Studio

The application passes the list when it creates the Studio, and changes it with a method (D9, D10).
`hiddenComments` and `setHiddenComments` are the names used in the question put to the owner; they
follow the setting and `setTheme`.

The option:

- `src/host-web/types.ts`: `StudioOptions` gains the optional `hiddenComments`, a list of strings. Its
  doc comment, which is the contract of the API, says: prefixes, compared with the start of the
  comment, case-sensitive, no wildcard; TODO chips and review threads are not affected; absent or
  empty, every ordinary comment has its chip; `setHiddenComments` changes it later.
- `src/host-web/webStudio.ts`: `assertOptions` refuses a value that is given and is not a list of
  strings, with a `TypeError` that names `hiddenComments`, as for the other options that are not valid
  (`SwRS-MDOKFSTUDIO-EMBED-009`, S4). An empty string is a string: it is dropped, not refused (D6).

The method:

- `src/host-web/types.ts`: `Studio` gains `setHiddenComments`, which takes a list of strings and
  returns nothing, as `setTheme`. The list given replaces the previous one; it is not added to it. An
  empty list shows every ordinary comment again. The doc comment says so.
- `src/host-web/webStudio.ts`: the method changes the list the web host holds, then calls
  `manager.events.onSettingsChanged` for the preview section, as `setTheme` changes the theme object
  and calls `onThemeChanged`. The rules of "A change of the list in an open preview" then apply, with
  no second path.
- The change is made in place: the page is not created again, and the text, the undo history, the mode
  and the theme stay. `onChange` is not called, since the text does not change. The method works in the
  three modes, as it writes nothing.
- After `dispose()` resolved, the method does nothing, as every other method.
- A value that is not a list of strings is question 1. This specification follows its proposal.

Both:

- `src/host-web/webHost.ts`: `WebHostOptions` takes the list in a form `webStudio.ts` can change later,
  as it does for `theme`. `settings.section` answers it for the key `hiddenComments` of the preview
  section. Every other key keeps its default value. The session then reads and normalizes the list as
  in VS Code. The header comment of the file ("no setting") follows.
- The list is copied into a new plain array when the application gives it, at creation and in the
  method. A later change of the application's own array has no effect, and the list crosses to the
  render worker even when the application's array cannot be cloned (a reactive proxy, for example).
- Two Studios in one page each keep their own list, and changing one leaves the other as it is. They
  share one render worker, so the list comes with each render, never from a state of the worker.
- `docs/embed/api.d.ts`: the committed copy of the public API, updated in the same pull request from
  the file `just embed-api-check` builds.
- `docs/embed/README.md`: the option and the method in the "Use" example, and their rule in
  "Preferences and comments".
- `examples/embed-vite/`: the sample application takes the list from its address, as `httpFiles` and
  `expired`, and passes it to `createStudio`. A control of its page calls `setHiddenComments`, as the
  other methods have theirs. A new fixture holds the three markers and one ordinary comment, so the
  existing scenarios keep their documents. `OpenOptions` and `queryOf` in
  `test/embed/sampleHarness.ts` follow, and so does the count of scenarios in `docs/embed/README.md`
  when one is added.
- `src/host-web/canvasClient.ts` does not change: the Copilot canvas creates its Studio without the
  option and never calls the method (D11).
- The release that ships this change needs a section "Embedding API" in its notes, since
  `docs/embed/api.d.ts` differs from the previous tag (`SwRS-MDOKFSTUDIO-DELIV-028`). The addition
  breaks nothing. The section is written with the release, not in this pull request.

### Requirements and documentation

- `SwRS-MDOKFSTUDIO-REVIEW-024`: the description and the normative text except listed comments, new
  scenarios cover the list and the settings change, S6 stays, and the verification notes name the new
  tests. `@implements_req` and `@tests_req` markers follow.
- `SwRS-MDOKFSTUDIO-EMBED-009`: a new scenario covers a Studio created with a list, and S4 names a
  list that is not valid.
- `SwRS-MDOKFSTUDIO-EMBED-011` (what the application changes in place: files, theme, mode): the
  description and the normative text also name the list of hidden comments, a new scenario covers its
  change after creation, and S4 covers a list that is not valid (question 1).
- `StRS-MDOKFSTUDIO-REVIEW-004` stays unchanged (D8).
- Then `just requirements-update` and a dated entry in `requirements/tiers/log.md`.
- `docs/user/settings.md`: an entry for the setting, after `preview.showComments`, with the
  `markspec:` example. It says that a workspace value replaces the user's list, as VS Code does for
  any list.
- `docs/user/review-comments.md`: the paragraph on `showComments` ("also hides the chips of ordinary
  HTML comments") points to the new setting for hiding only some of them.
- `CHANGELOG.md`: one `feat` line under "Unreleased", which names the setting, and the option and the
  method of the embedded Studio.
- The writing skill and the CFM specification do not change: no syntax is added, and neither
  describes tool comments.

### The issue

The Summary of the pull request ends with `Fixes #828`. This line links the pull request on the issue,
as the approved comment promises, and closes the issue at the merge. Only the agent that talks to the
owner posts on the issue, and any text other than the approved one needs its own approval.

## Out of scope

- A fixed addition of MarkSpec markers to the built-in tool comments (D1).
- Wildcards, regular expressions, or case-insensitive prefixes.
- Hiding the content between two markers.
- Hiding TODO chips or review threads by the list; any change of `preview.showComments` or of the
  Comments button.
- Changing which comments are built-in tool comments.
- A value of the setting per folder of a multi-root workspace (D7).
- Any other setting for the embedded Studio, and a control in its page to edit the list.
- A list for the Copilot canvas (D11).
- The PlantUML condition of `onSettingsChanged`, which has the same active-editor limit today.

## Evidence

Values by host. VS Code reads the setting; the embedded Studio reads the option of `createStudio`, then
what `setHiddenComments` gives.

| Host | List | Expected | Point |
| --- | --- | --- | --- |
| VS Code | Not set (shipped default) | Same page as today | C1 |
| VS Code | `["markspec:"]` | The three markers show no chip | C2 |
| VS Code | Wrong type (`"markspec:"`, `[1, ""]`) | Read as an empty list | C8 |
| VS Code | Changed while a preview is open | The preview follows | C10, C24 |
| Embedded Studio | Option absent (shipped default) or `[]` | Same page as today | C19 |
| Embedded Studio | `["markspec:"]` | The three markers show no chip | C19, C22 |
| Embedded Studio | Not a list of strings (`"markspec:"`, `[1]`), at creation | `createStudio` rejects with a `TypeError` | C20 |
| Embedded Studio | Changed with `setHiddenComments` | The page follows, in place | C22, C23, C24 |
| Embedded Studio | Not a list of strings, in `setHiddenComments` | Nothing changes (question 1) | C25 |
| Copilot canvas | None passed | Same page as today | C26 |

- **C1**: With an empty list, the rendered HTML of a document holding `markspec:` markers, ordinary
  comments, TODO comments, tool comments and a thread is the same as with no list given, and each
  `markspec:` marker has its gray chip.
- **C2**: With `markspec:`, the render of `markspec:begin`, `markspec:end` and `markspec:end-list`
  holds no chip and no `okf-comment` element, for a comment on its own line, inside a paragraph, and
  beside an ordinary comment on the same line, which keeps its chip. The paragraph between two markers
  is present.
- **C3**: No empty row: the same document with its markers replaced by built-in tool comments of the
  same number of lines renders the same visible elements and the same source lines, in reading mode
  and in edit mode.
- **C4**: With `markspec:`, `see markspec:begin` and `MarkSpec:begin` keep their chip. With
  `markspec:*`, `markspec:begin` keeps its chip. With `markspec:end-list`, only that marker is hidden.
- **C5**: With the entries `TODO`, `THREAD` and `COMMENT:`, a TODO comment, the word TODO, a thread
  block and a thread stored in the file render as with an empty list.
- **C6**: With `markspec:`, the built-in tool comments stay hidden, and the existing test
  `tool comments stay hidden` passes unchanged.
- **C7**: With `markspec:`, a marker in inline code and in a fenced code block is shown, and a marker
  in an included file is hidden.
- **C8**: The configuration test covers the default `[]`, a value that is not a list, and entries that
  are not strings, are empty, hold only spaces, or have spaces around the prefix. An empty entry and an
  entry of spaces hide no comment; `" markspec: "` hides what `markspec:` hides.
- **C9**: Rendering the same text twice in one process, with a list and then without it, on a document
  large enough for the chunk cache, gives the chips of the second list. The placement `pageKey` and
  the shared render key differ for two different lists. Each test fails when the list is taken out of
  its key.
- **C10**: On a change of the list, an open preview renders again and its chips follow, with the
  document as active editor and with another document (`settings.json`) as active editor. A hidden
  preview renders when shown.
- **C11**: A change of `showComments`, or a settings event that leaves the list the same, causes no
  render.
- **C12**: With a list set, the baseline comparison of a document that holds listed markers renders
  both sides without their chips, and adding a review comment beside a hidden marker works as beside a
  tool comment.
- **C13**: After an edit of a block next to hidden markers in the visual editor, the file differs only
  by the edited block: the markers are byte for byte the same.
- **C14**: The render worker applies the list: one test renders through the worker, not in process.
- **C15**: `just check-settings` passes on the `package.json` of the head under test, and the contract
  tests of the settings (`test/security/package-contract.test.ts`,
  `test/core/configuration/settingsRegistry.test.ts`) read that file. The entry has the name of D5 and
  no `scope`.
- **C16**: `just requirements-lint` and `just requirements-ids-check` pass, the new scenarios of
  `SwRS-MDOKFSTUDIO-REVIEW-024`, `SwRS-MDOKFSTUDIO-EMBED-009` and `SwRS-MDOKFSTUDIO-EMBED-011` have
  their tests, and `StRS-MDOKFSTUDIO-REVIEW-004` has no change in the pull request, generated blocks
  aside.
- **C17**: The pull request shows the same document before and after, with `markspec:` markers and one
  ordinary comment. No image shows a username or a home folder.
- **C18**: `just check` passes once on the rebased head, and the pull request CI is green at that commit.
- **C19**: In the tests of the web host (`test/host-web/`), a Studio created with `["markspec:"]` shows
  no chip for the three markers and keeps the chip of an ordinary comment. A Studio created with no
  list, or with `[]`, shows the page of today. The list still holds after `setText` and `refresh()`,
  and after the application changes its own array. Two Studios with different lists each follow their
  own. The host answers the default value for every other setting.
- **C20**: `createStudio` with `hiddenComments` set to a string, or to a list holding a number, rejects
  with a `TypeError` that names the option, and reads nothing from the application. The cases join the
  list of refused options in `test/host-web/entry.test.ts`. `["", " "]` is accepted and hides nothing.
- **C21**: `just embed-api-check` passes with the option and the method in `docs/embed/api.d.ts`, at the
  head under test.
- **C22**: `just ci-embed` passes: in Chromium, the sample application built against the packed package
  shows the fixture without the chips of its markers when it passes `markspec:`, and with them when it
  passes no list. On one same Studio, `setHiddenComments` hides the chips, then an empty list shows them
  again. These renders go through the package's own render worker.
- **C23**: In the tests of the web host, on a Studio created with no list, `setHiddenComments` with
  `["markspec:"]` removes the chips of the three markers and keeps the chip of an ordinary comment.
  Another list then replaces the first one, and `[]` shows every chip again. The page is not created
  again, `onChange` is not called, and the text, the undo history, the mode and the theme stay. The new
  list holds after `setText` and `refresh()`, and after the application changes its own array. A list
  that is the same once normalized causes no render. A second Studio keeps its own list. The method
  works in `readonly` and `limited` too.
- **C24**: With a block editor open and text typed in it, a change of the list, by the setting and by
  `setHiddenComments`, keeps the editor and the typed text. The chips follow once the editor closes,
  whether the block changed or not.
- **C25**: `setHiddenComments` with a string, or with a list holding a number, throws nothing, causes no
  render and keeps the previous list (question 1). After `dispose()` resolved, a valid list does nothing
  either.
- **C26**: `src/host-web/canvasClient.ts` has no change in the pull request, and the tests of the canvas
  (`test/embed/copilotCanvas.test.ts`, `test/embed/copilotCanvasWalks.test.ts`) pass unchanged.

## Questions for the Chief of Staff

1. **A list that is not valid, given to `setHiddenComments`.** The answers do not say what happens. The
   two closest methods differ: `setTheme` ignores an unknown theme, and `setMode` rejects with a
   `TypeError`. Proposal: ignore the value and keep the previous list, as `setTheme`, which returns
   nothing either. The alternative is to throw a `TypeError`, as `createStudio` rejects the same value:
   the developer sees the mistake at once, but no method of the Studio that returns nothing throws
   today.
