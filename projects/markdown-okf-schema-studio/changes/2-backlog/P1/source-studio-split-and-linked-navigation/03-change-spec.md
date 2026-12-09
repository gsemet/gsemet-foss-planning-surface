# Source + Studio: a linked source/Studio pair that follows documents

Short name: `split-link`. Product revision read: `970f3d09` (main). Destination: batch-13
(`02-answers.md`, Q9).

## Goal, in the owner's terms

Markdown OKF-Schema Studio is the default editor for Markdown files. The owner wants, in one
action, the raw Markdown on the left and the Studio view of the same file on the right, and wants
both panes to move together to the next Markdown document that becomes active in either of them,
each pane keeping its role: the left stays raw text, the right stays Studio. Once made, the pair
lives on its own: it follows Markdown documents, waits on its last Markdown document while a
non-Markdown file is shown, and comes back after a window reload.

Today the native **Split Editor Right** gives two Studio views, and opening another file moves
only the active pane (reproduced live and with the API probe of this CR,
`work/host-probe-result.json`, `bugReproduced: true`). The native split stays as it is: a
command is needed because the native split opens two Studio views, so one gesture must say
"source left, Studio right" (Q13).

One link governs the pair: when it is on, the panes scroll together **and** follow documents
together; when it is off, they do neither. It is driven by one boolean setting and by the existing
anchor button of the Studio pane. No new button.

## Decisions of `02-answers.md`, carried into this specification

| Answer | Decision | Where it lands |
| --- | --- | --- |
| Q1 | A dedicated **Source + Studio** action: raw Markdown left, Studio right. VS Code's native split is not changed and still gives independent views. | §1, §8 |
| Q2 | The two panes follow a newly opened Markdown document by default, each keeping its role; the user can unlink them. Document following is described apart from scroll synchronization. | §2, §3 |
| Q3 | Explorer click, a followed Markdown link, Back / Forward update both panes, whichever pane is active. Quick Open and search were not selected then; **widened by Q11**. | §2 |
| Q4 | Unlinking was first "navigation only, keep the scroll setting". **Superseded by Q7 and Q10**: one link. Recorded so it is not read as live. | §3 |
| Q5 | Running Source + Studio again reuses the existing pair with the current document; never a second pair. | §1 |
| Q6 | Relinking: the document of the active pane becomes the document of both panes; unsaved changes of the other document are kept, never discarded. | §3, §4 |
| Q7 | A boolean setting, no button: navigation link and scroll link are one link. The specification names the setting and keeps the existing one working. | §3 |
| Q8 | A non-Markdown document opened in a pane of the pair is ignored: the pair stays linked on its last Markdown document. The pair is its own two panes only; a closed pane ends the pair (writer's proposal, for the owner's review). | §2, §6 |
| Q9 | The change may modify approved requirements; each changed requirement is listed and the owner re-approves the list before a Driver starts. | Requirements |
| Q10 | The anchor button also toggles document following: one link, one setting. | §3 |
| Q11 | Quick Open, search results and links from the raw source follow too: any Markdown document that becomes active in a pane of the pair makes the pair follow. | §2 |
| Q12 | The pair is restored after a window reload; the specification defines how (the roles of the two panes and the linked state). | §5 |
| Q13 | A creation command, in the command palette and the editor title "..." menu, makes the pair once; then it follows, is restored on reload, and resumes when the user comes back to a Markdown document after a non-Markdown one. | §1, §2, §5 |
| Q14 | Delivery: a release-notes line, no feature clip. | §9 |

## What changes

### 1. The Open Source + Studio command (new, Q1, Q5, Q13)

- New command `markdown-okf-schema-studio.openSourceAndStudio`, title **Open Source + Studio**,
  category "Markdown OKF-Schema Studio", declared in `package.json` `contributes.commands`.
- Shown in two places only (Q13), both with the condition
  `activeCustomEditorId == 'markdown-okf-schema-studio.editor' || (resourceExtname == .md && !activeCustomEditorId)`:
  - the command palette (`contributes.menus.commandPalette`);
  - the editor title "..." overflow menu (`contributes.menus.editor/title`, group `1_markdown`,
    after Open as Text and Open in Studio at This Line, today `1_markdown@1` and `@2`).
  Not in the Explorer context menu, not as a title-bar icon.
- Registered in `src/host-vscode/activation.ts` next to `OPEN_AS_TEXT_COMMAND_ID`
  (`activation.ts:60`, `:129`), with its `@implements_req` marker. The pair logic lives in a new
  host file `src/host-vscode/sourceStudioPair.ts` (`activation.ts` is 534 lines; the 800-line
  ratchet of the constitution §2 holds). Decision logic that needs no `vscode` (which pane, which
  role, ignore or follow, restore or drop) goes to `src/session/` behind the existing ports, so
  it is unit-tested without a window; no new dependency-cruiser exception.
- Run on a Studio tab or a Markdown text editor of document D, in group G:
  - G becomes the **source pane**: it shows D in the text editor, at the line shown at the top of
    the Studio page when known; a Studio tab of D in G is replaced by the text editor, as Open as
    Text does (SwRS-MDOKFSTUDIO-LIFE-177).
  - The group on the right of G becomes the **Studio pane** (created when there is none, as
    `ViewColumn.Beside` does): it shows D in a Studio tab (`vscode.openWith`, view type
    `markdown-okf-schema-studio.editor`) opened **in that group**, even when a Studio tab of D is
    open in another group. `StudioLines.openStudioAt` / `openFromStudioTab`
    (`src/host-vscode/studioTabs.ts:57`, `:88`) reveal an existing Studio tab in its own group;
    the pair must not use that path for its Studio pane.
  - Focus stays on the source pane.
  - The pair starts linked or unlinked from the setting of §3.
- Run when a pair already exists (Q5): no second pair. The pair's two panes switch to the current
  document (the document of the active text editor or Studio tab) by the steps of §2, and the
  link is left as it is.
- Run with no Markdown document active: the information message
  "Open a Markdown file to open it as Source + Studio." and nothing else.
- At most one pair per window (follows from Q5).

### 2. Document following (Q2, Q3, Q8, Q11, Q13)

While the pair is linked (§3), when a **Markdown** document E different from the pair's document
becomes the active tab of one of the pair's two panes, by any path, the extension:

- keeps E in that pane's role: in the source pane, a Studio tab of E that the default-editor
  association opened there is replaced by the text editor of E (as Open as Text does); in the
  Studio pane, a text tab of E opened there is replaced by a Studio tab of E;
- opens E in the other pane in that pane's role (text in the source pane, Studio in the Studio
  pane), in the pair's own group, without moving the focus away from the pane where E appeared;
- makes E the pair's document.

The detection is "a Markdown document became active in a pane of the pair"
(`vscode.window.tabGroups.onDidChangeTabs` / `onDidChangeTabGroups`, the active tab of each pane),
not a per-path hook. Every path follows (Q3 and Q11):

- an Explorer click on a Markdown file (it opens in the active group, by default as a Studio tab);
- Quick Open and search results;
- a Markdown link followed from the raw source pane (VS Code's own link opening);
- a Markdown link followed from the Studio pane (`src/session/features/links.ts`, today through
  `host.navigation.showDocument` → `StudioLines.openFromStudioTab`, which reveals a Studio tab of
  the target in **any** group: the cause of the live observation "the existing tab became active
  on the left"). For the pair's Studio pane, the target opens **in the Studio pane** and the
  source pane follows; the link's line or anchor still reaches the Studio tab
  (SwRS-MDOKFSTUDIO-LIFE-196). Outside a pair, `openFromStudioTab` is unchanged;
- Studio's Back / Next in the Studio pane (`src/session/features/history.ts`) and VS Code's
  Go Back / Go Forward (`workbench.action.navigateBack` / `navigateForward`) when they make
  another Markdown document active in a pane of the pair.

Tabs already open stay open: following adds or activates a tab in each pane, as VS Code does for
any open. The only tab the pair closes is a tab it replaces by the other view of the **same** file
(Studio ↔ text); one text document backs both views, so its unsaved changes stay (§4).

Ignored, the pair stays on its last Markdown document (Q8 B): a non-Markdown document (a `.txt`,
`.json`, an image, a settings editor), a diff editor, a document in a group outside the pair, and
a Markdown document equal to the pair's document. Groups other than the pair's two panes are never
touched. When a Markdown document becomes active again in a pane after a non-Markdown one, the
pair follows it by the same rule (Q13 "resumes"); coming back to the pair's own document changes
nothing.

### 3. One link: the setting and the anchor button (Q7, Q10, superseding Q4)

- **The setting.** The one boolean is the existing
  `markdownOkfSchemaStudio.preview.scrollPreviewWithEditor` (default `true`), declared in
  `src/core/configuration/settingsRegistry.ts` (`PREVIEW_SETTINGS.scrollPreviewWithEditor`,
  line 159) and generated into `package.json` by `just generate-settings`. Its name and default
  are unchanged, so every existing user value keeps working. Its `markdownDescription` changes to
  say both effects, for example: "Links the source editor and the preview: scrolling the source
  editor scrolls the preview to the same place, and the two panes of Open Source + Studio follow
  the Markdown document opened in either of them. **On**: linked. **Off**: the preview stays
  where it is and each pane of the pair keeps its own document. The toolbar anchor button in each
  preview panel overrides this setting for that panel; in the Studio pane of the pair it links or
  unlinks the pair."
- **The pair's link state** is one boolean held by the host for the pair. It starts from the
  setting when the pair is made, and it is the anchor mode of the pair's Studio pane: the two are
  kept equal.
- **The anchor button** (`src/page/features/anchorMode.ts`, message `previewAnchorModeChanged`
  handled in `src/session/features/scrollSync.ts:82`) keeps its look, its tooltips and its
  per-panel scope for every panel outside the pair. In the pair's Studio pane, pressing it also
  sets the pair's link state: off stops scrolling together and document following; on relinks
  (below). Its tooltips there say both: "Source and Studio scroll together and follow the same
  document" / "Source and Studio scroll and navigate independently" (proposed text).
- **A change of the setting** while a pair exists sets the pair's link state to the new value and
  the Studio pane's anchor mode with it (the host sends the mode to that page; today the setting
  is a startup setting read by a page when it starts, so this push to the pair's Studio page is
  new). Other panels keep today's behaviour.
- **Off**: document following does nothing and the preview stops following the editor's scroll,
  as today. The pair itself stays (its two panes are still known), so turning the link on again
  relinks it.
- **Relink** (Q6): turning the link on (setting or button) while the pair's panes show different
  documents makes the document of the pair's last active pane the document of both panes, by the
  steps of §2; the other document's unsaved changes stay in its still-open tab.
- The anchor button is disabled when no text editor shows the Studio pane's file (TOOLBAR-120),
  for example while the source pane shows a non-Markdown file; the pair's link state is then
  unchanged, and the setting still switches it.
- `markdownOkfSchemaStudio.preview.scrollEditorWithPreview` (preview → editor direction) is not
  changed (see question 2). It already acts only while the anchor mode is on
  (`src/page/features/scrollCore.ts:381`, `:534`), so turning the link off already stops both
  scroll directions.

### 4. Unsaved changes (Q6)

No step of §1–§5 discards an unsaved change: no `tabGroups.close` on a tab of another document,
and the Studio ↔ text replacement of the same file closes the replaced tab with the document still
open in the other view. A test (Evidence 1) proves it with a dirty document in each pane.

### 5. Restore after a window reload (Q12)

- The host stores the pair in the workspace state (`context.workspaceState`, through the
  `KeyValueStore` port already used by `manager.choices.load`, `activation.ts:105`), under one key
  `markdownOkfSchemaStudio.sourceStudioPair`, as one normalized object:
  `{ sourceViewColumn, studioViewColumn, sourceUri, studioUri, linked }` (`sourceUri` and
  `studioUri` are equal while linked; they differ after an unlinked navigation). Written on every
  change of the pair; removed when the pair ends (§6).
- After a reload, on activation (the restored Studio tab activates the extension through
  `onCustomEditor:markdown-okf-schema-studio.editor`, and the text editor through
  `onLanguage:markdown`, both already in `activationEvents`) and again on the first tab change
  while the record is not yet matched, the host restores the pair when the group at
  `sourceViewColumn` holds a text tab of `sourceUri` and the group at `studioViewColumn` holds a
  Studio tab of `studioUri`. It then restores `linked`, and sets the Studio pane's anchor mode to
  it.
- When the groups do not match (the user closed a group, VS Code did not restore a tab, the
  record is malformed), the record is removed and there is no pair. Restoring never opens, moves
  or closes a tab, and never shows a message.
- A record that cannot be read or written (storage missing or rejecting the write) leaves the pair
  working for the session and not restored after the next reload; no error to the user.

### 6. End of the pair (Q8, writer's proposal for the owner's review)

- The pair ends when either of its two panes is closed (its group closes), or when a pane no longer
  holds any tab of its role for a Markdown document (the source pane has no Markdown text tab left,
  or the Studio pane no Studio tab). A non-Markdown tab shown in a pane does not end it (§2).
- When the pair ends, nothing else is closed or reopened; the remaining pane is an ordinary group,
  and the record of §5 is removed. Open Source + Studio makes a new pair.
- Several groups: only the pair's two panes take part; a third group is never touched and never
  joins the pair.

### 7. Messages and terms

- New message: "Open a Markdown file to open it as Source + Studio." (§1).
- New anchor tooltips in the pair's Studio pane (§3).
- New glossary terms in `.agents/glossary/common.md`: **Source + Studio pair** (the source pane
  and the Studio pane made by Open Source + Studio), **source pane**, **Studio pane**,
  **document following**, **pair link** (scrolling together and document following, one switch).

### 8. Unchanged

- VS Code's native Split Editor Right and Split Editor, and the Studio tab's behaviour outside a
  pair (Q1): two Studio views after a native split stay the expected result.
- The default-editor association of `*.md`.
- The side preview (`markdown-okf-schema-studio.openPreview`, SwRS-MDOKFSTUDIO-LIFE-026 and
  LIFE-151) and the anchor button of every panel outside the pair.
- Open as Text and Open in Studio at This Line, outside a pair.
- The writing skill `skills/writing-for-markdown-okf-schema-studio/`: no rendered syntax changes.

### 9. Delivery (Q14)

- A release-notes line for the next release's `docs/releases-notes/<date>-v<version>/release-notes.md`
  (written by the release; this CR's pull request body carries the proposed line), for example:
  "**Open Source + Studio**: one command puts the raw Markdown on the left and Studio on the right;
  the two panes then follow the Markdown document you open in either of them, scroll together,
  and come back after a window reload. The anchor button or the setting *Scroll Preview With
  Editor* unlinks them."
- No feature clip.

## Out of scope

- More than one pair per window; a pair spanning more than two groups.
- A new toolbar button, title-bar icon, Explorer context-menu entry or status bar item.
- Changing the native split or the default-editor association.
- Changing `scrollEditorWithPreview` (question 2).

## Requirements (Q9: listed for the owner's re-approval before a Driver starts)

Every requirement named below is `req_lifecycle: proposed` today (checked at `970f3d09`); the CR
touches no `approved` requirement, so Q9's permission is not needed for them, and the owner still
re-approves this list. New IDs come from `okfreq new` only (never hand-allocated), run as
`uv run --no-sync --group requirements okfreq`.

New (scope `lifecycle-sync`):

- StRS, new: "A writer opens a file as Source + Studio and both panes follow the next Markdown
  document": the user need of the goal above; creating the pair, following, the one link
  (setting and anchor button), relinking, restoring after a reload, and the end of the pair.
- SwRS, new, derived from it:
  1. Open Source + Studio makes the pair (§1), in the palette and the editor title "..." menu,
     reuses it (Q5), and shows its message when no Markdown document is active.
  2. The pair follows any Markdown document that becomes active in either pane, each pane in its
     role (§2); a link from the Studio pane opens in the Studio pane; non-Markdown, diffs and
     other groups are ignored, and following resumes on the next Markdown document.
  3. The pair link: setting and the Studio pane's anchor button switch scrolling together and
     document following at once; relink on the last active pane's document without discarding
     unsaved changes (§3, §4).
  4. The pair is stored for the workspace and restored after a reload when its groups still match;
     otherwise dropped without a change to any tab (§5).
  5. The pair ends when a pane closes or loses its role (§6).

Changed (re-approval by the owner):

- StRS-MDOKFSTUDIO-LIFE-001 "A writer opens previews beside the editor or as tabs…": adds the
  Source + Studio pair as a way to open Studio (description and user need).
- StRS-MDOKFSTUDIO-LIFE-010 "The panes scroll together…": the link that makes the panes scroll
  together also makes the pair follow documents.
- StRS-MDOKFSTUDIO-LIFE-023 "…gets the raw text on request": the source pane of a pair is a way to
  get the raw text that follows documents.
- StRS-MDOKFSTUDIO-TOOLBAR-013 "The reader decides how the panes scroll together…": in the pair,
  the anchor button decides document following too (Q10).
- SwRS-MDOKFSTUDIO-TOOLBAR-120 "The Anchor button switches whether the preview follows the
  editor": in the pair's Studio pane it also sets the pair's link and shows the pair tooltips.
- SwRS-MDOKFSTUDIO-LIFE-170 "A new page starts each view choice from the panel, stored or
  default": the anchor mode of the pair's Studio page is the pair's link state (§3, §5).
- SwRS-MDOKFSTUDIO-LIFE-169 "A view choice made on the page is stored for the workspace": checked
  by the coder; changes only if the anchor row's handling must name the pair.
- SwRS-MDOKFSTUDIO-LIFE-196 "A link, Back or Next from a Studio tab opens the target…": its "reveal
  a Studio tab of the target already open in any group" gets the exception of the pair's Studio
  pane (the target opens in that pane).
- SwRS-MDOKFSTUDIO-LIFE-197 "The history of a link followed from a Studio tab": checked by the
  coder; changes only if the pair's link opens a new Studio tab whose history must be shared.
- SwRS-MDOKFSTUDIO-LIFE-100 "Scrolling the text editor scrolls the preview to the same line":
  unchanged in behaviour; its text changes only if it must say the setting is now the pair link.
- SwRS-MDOKFSTUDIO-LIFE-156 "The settings editor lists the Studio settings in titled groups":
  its scenario table checks the default of `scrollPreviewWithEditor`, not the description; it
  changes only if the coder adds a check of the new description there.

After the change: `just requirements-update`, a dated entry in `requirements/tiers/log.md`, and
`@implements_req` / `@tests_req` markers at the code and each test (project guideline "During a
change").

## Evidence

Each check runs at the head under test, on the shipped files (`package.json`, the `out/` bundle),
not on copies.

1. **Real-window integration test** `test/integration/sourceStudioPair.test.ts`, registered in
   `test/shared/e2eGroups.ts` (group `lifecycle-sync`) and in the integration runner the way
   `test/integration/openAtLine.test.ts` is, with the `*.md` association to Studio (as
   `openAtLine.test.ts` seeds it). It snapshots `vscode.window.tabGroups` as
   `work/reproduce-host.cjs` does and checks, each step with `@tests_req`:
   - Open Source + Studio on a Studio tab of `source.md`: group 1 = text `source.md`, group 2 =
     Studio `source.md`, no Studio tab of `source.md` created in another group.
   - Studio pane active, `vscode.open` of `other.md` (as the Explorer opens it): group 1 = text
     `other.md`, group 2 = Studio `other.md`. Source pane active, `third.md`: group 1 = text
     `third.md` (never Studio), group 2 = Studio `third.md`. Both steps fail on the current code
     (the probe's snapshots 3 and 4).
   - `workbench.action.quickOpen` is not driven; Quick Open and search open through the same
     `vscode.open` into the active group, so the step above covers them (Q11); a link opened from
     the source pane by `vscode.open` of its target in group 1 covers the raw-source link.
   - A Markdown link followed in the Studio pane to a file whose Studio tab is already open in a
     third group: the target opens in the pair's Studio pane, the source pane follows, the third
     group is unchanged.
   - Studio Back in the Studio pane, and `workbench.action.navigateBack`: both panes return to the
     previous document.
   - A `.txt` or `.json` file opened in the source pane: the Studio pane stays on the last Markdown
     document; then a Markdown file opened in the source pane: both panes follow (Q13 resume).
   - The command run again from a fourth Markdown file: the same two groups, no new group.
   - Link off by the setting (`scrollPreviewWithEditor` = `false`): opening `other.md` changes only
     the active pane; back to `true` with the Studio pane last active: the source pane shows the
     Studio pane's document.
   - Link off by the anchor button of the Studio pane (through the page's
     `previewAnchorModeChanged`, as the toolbar tests drive it): same result as the setting; on
     again relinks.
   - A dirty document in each pane, then a following and a relink: both documents still dirty with
     their edits, no tab of either document closed.
   - Closing the Studio pane's group ends the pair: opening another file then changes only the
     active group, and the workspace-state record is gone.
   - The native `workbench.action.splitEditorRight` on a Studio tab outside a pair still gives two
     Studio tabs (Q1 guard).
2. **Reload**: a step in the reload campaign `test/integration/reload-suite.ts` (the suite that
   already reloads a real window): make a pair; reload; the pair is restored on the same two
   groups, linked, and opening `other.md` makes both panes follow. Then unlink it with the anchor
   button and reload: the pair is restored unlinked (opening a file changes only the active pane),
   and the button turns it on again. A last step closes the Studio group before the reload: after
   it, no pair, and no tab opened or closed by the extension.
3. **Unit tests** (`test/session/`, `test/host/` as the code lands) of the pair's decision logic:
   which pane, which role, ignored cases, resume, relink choice, restore or drop from a record and a
   tab snapshot (malformed record included), end of pair; each fails on the previous code
   (constitution §3). A page unit test (`test/page/`) of the pair tooltips of the anchor button.
4. **Package contract** `test/security/package-contract.test.ts`: the new command is declared with
   its title, its `commandPalette` and `editor/title` entries (group `1_markdown`) and their
   conditions, and has no Explorer context-menu entry, read from `package.json` at the head.
5. **Settings**: `just generate-settings` leaves `package.json` unchanged after the registry edit
   (the check in `just check`), and the new `scrollPreviewWithEditor` description is the one in
   `package.json`.
6. `just check`, `just requirements-lint`, `just requirements-ids-check`, and `just preflight`
   (constitution §4; on Windows its static and security stages, CI runs the rest, including the
   integration jobs where the new test and the reload step run; the pull request triggers the heavy
   jobs with `gh workflow run ci.yml --ref <branch> -f heavy=true`).
7. The pull request body carries the release-notes line of §9; no feature clip (Q14).

## Questions for the Chief of Staff

1. **What the anchor button writes (Q10).** This specification makes the button in the pair's
   Studio pane switch the pair's link (scroll and document following) and keeps the setting as the
   starting value, pushed live to the pair when it changes. The button does not write the user
   setting `scrollPreviewWithEditor`, so panels outside the pair keep their own anchor mode. Is
   that the owner's "one link, one setting", or must the button write the setting itself (a change
   for every preview panel, and of TOOLBAR-120 and LIFE-169/170 beyond the pair)?
2. **The other scroll setting.** `scrollEditorWithPreview` (preview → editor) is left unchanged:
   it already stops when the link is off. Should it be folded into the one link, or stay as a
   finer choice within a linked pair?
3. **End of the pair (Q8, writer's proposal).** The pair ends when a pane's group closes or a pane
   has no tab of its role left; a third group never joins. Does the owner accept this?
