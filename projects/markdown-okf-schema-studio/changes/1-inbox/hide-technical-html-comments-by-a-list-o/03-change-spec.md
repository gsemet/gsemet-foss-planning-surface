# Hide technical HTML comments by a list of prefixes in settings

issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/828

## Goal

Tools such as MarkSpec write HTML comments as technical markers (`<!-- markspec:begin -->`,
`<!-- markspec:end -->`, `<!-- markspec:end-list -->`). The preview shows each one as a gray
"comment" chip, which reads as review feedback. Turning `preview.showComments` off removes these
chips, but also hides the real feedback.

After this change, the user lists prefixes in a setting. With `markspec:` in the list, the three
markers above show no chip and leave no empty row, and every other comment shows as before.

Destination: the running batch, batch-16.

## Decisions

From the owner, 2026-12-27 (`02-answers.md`):

| # | Decision |
| --- | --- |
| D1 | A setting, not a fixed addition of `markspec:end-list` to the code. |
| D2 | The user gives prefixes: `markspec:` hides `markspec:begin`, `markspec:end`, and so on. |
| D3 | The change is a change request of batch-16; the grill is closed. |
| D4 | The reporter of issue #828 is answered with the choice made. The drafted comment (`work/issue-comment.md`) is approved for publication as written. |

## Behaviour

"Listed" means: the text of the comment, trimmed, starts with an entry of the list.

| Case | Result |
| --- | --- |
| Listed comment, on its own line or inside a paragraph, heading, list item or table cell | No chip, no comment wrapper, no empty row |
| Several comments on one line, one of them listed | Only the listed one is hidden |
| `<!-- see markspec:begin -->` with the entry `markspec:` | Chip: the prefix is not at the start |
| `<!-- MarkSpec:begin -->` with the entry `markspec:` | Chip: the comparison is case-sensitive |
| Entry `markspec:*` | `*` is a plain character: it does not match `markspec:begin` |
| Entry `markspec:end-list` | Hides that marker only; `markspec:begin` and `markspec:end` keep their chip |
| Empty entry | Ignored: it does not hide every comment |
| Empty list (the default) | Same page as today |
| Built-in tool comments (`markdownlint-`, `prettier-ignore`, `toc`, `/toc`, `cspell:`, `vale `) | Hidden as today, whatever the list holds: the list adds to them |
| Comment starting with TODO, or the word TODO in the text, with the entry `TODO` | The green TODO chip stays |
| Review thread (`<!-- THREAD` block, or thread markers stored in the file), with a matching entry | Unchanged |
| Content between two listed markers | Shown |
| Marker in inline code or in a fenced code block | Shown as code |
| Markdown source | Never changed by the list, also after an edit in the visual editor |

## What changes

Line numbers and names are those of `main` at `5f1d5c26`.

### The setting

- `src/core/configuration/settingsRegistry.ts`: one more entry in `PREVIEW_SETTINGS`, a list of
  strings, default `[]`. The intent gives `markdownOkfSchemaStudio.preview.hiddenComments` as a
  working name (question 1); this specification uses it.
- This is the first list setting: `SettingSchema.type` accepts only `boolean`, `number` and `string`.
  It gains the array type, with string items.
- The value is normalized on read: a value that is not a list gives `[]`, and entries that are not
  strings or are empty are dropped.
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

### A change of the setting in an open preview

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

### Requirements and documentation

- `SwRS-MDOKFSTUDIO-REVIEW-024`: the description and the normative text except listed comments, new
  scenarios cover the list and the settings change, S6 stays, and the verification notes name the new
  tests. `@implements_req` and `@tests_req` markers follow. Then `just requirements-update` and a dated entry
  in `requirements/tiers/log.md`.
- `docs/user/settings.md`: an entry for the setting, after `preview.showComments`, with the
  `markspec:` example. It says that a workspace value replaces the user's list, as VS Code does for
  any list.
- `docs/user/review-comments.md`: the paragraph on `showComments` ("also hides the chips of ordinary
  HTML comments") points to the new setting for hiding only some of them.
- `CHANGELOG.md`: one `feat` line under "Unreleased".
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
- The PlantUML condition of `onSettingsChanged`, which has the same active-editor limit today.

## Evidence

Values by host. The first four cells read the setting; the last has none.

| Host | Setting | Expected | Point |
| --- | --- | --- | --- |
| VS Code | Not set (shipped default) | Same page as today | C1 |
| VS Code | `["markspec:"]` | The three markers show no chip | C2 |
| VS Code | Wrong type (`"markspec:"`, `[1, ""]`) | Read as an empty list | C8 |
| VS Code | Changed while a preview is open | The preview follows | C10 |
| Embedded Studio (`src/host-web/webHost.ts`) | Every setting has its default value | Same page as today | C1 |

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
  are not strings or are empty. An empty entry hides no comment.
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
  `test/core/configuration/settingsRegistry.test.ts`) read that file.
- **C16**: `just requirements-lint` and `just requirements-ids-check` pass, and the new scenarios of
  `SwRS-MDOKFSTUDIO-REVIEW-024` have their tests.
- **C17**: The pull request shows the same document before and after, with `markspec:` markers and one
  ordinary comment. No image shows a username or a home folder.
- **C18**: `just check` passes once on the rebased head, and the pull request CI is green at that commit.

## Questions for the Chief of Staff

1. **Name.** Is `markdownOkfSchemaStudio.preview.hiddenComments` final? The intent calls it a working
   name, and the approved issue comment names no setting. Proposal: keep it.
2. **Spaces in an entry.** The comment text is trimmed, but the answers say nothing of the entry:
   untrimmed, `" markspec:"` never matches and an entry of spaces only hides nothing. Proposal: trim
   each entry and drop it if nothing is left.
3. **Where it can be set.** Proposal: as the other preview settings with no declared scope, in the
   user settings and in the workspace settings. The preview settings are read without a document
   address, so a value per folder of a multi-root workspace would need more work.
4. **Stakeholder requirement.** `StRS-MDOKFSTUDIO-REVIEW-004` is approved, and its normative text shows
   every HTML comment as a chip, with "comments used by tools such as linters stay hidden" as a
   constraint. Does that line cover the list, so that the file stays as it is? Proposal: yes. Adding
   the setting to it would need the owner's approval again.
5. **Embedded Studio.** It has no settings, so its pages keep the chips. Is that accepted for this
   change? Proposal: yes.
