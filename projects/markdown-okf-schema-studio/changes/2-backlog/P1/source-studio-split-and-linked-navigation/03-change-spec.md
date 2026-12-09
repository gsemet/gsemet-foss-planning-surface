# Source + Studio: a linked source/Studio pair that follows documents

Short name: `split-link`. Product revision read: `970f3d09` (main).

## Goal, in the owner's terms

Markdown OKF-Schema Studio is the default editor for Markdown files. The owner wants, in one
action, the raw Markdown on the left and the Studio view of the same file on the right, and wants
both panes to move together to the next Markdown document they open (Explorer click, a Markdown
link, Back / Forward), each pane keeping its role: the left stays raw text, the right stays
Studio. Today the native **Split Editor Right** gives two Studio views, and opening another file
moves only the active pane (reproduced live and with the API probe of this CR,
`work/host-probe-result.json`, `bugReproduced: true`).

One boolean setting governs the link: when it is on, the panes scroll together **and** follow
documents together; when it is off, they do neither. No new button.

## Decisions of `02-answers.md`, carried into this specification

| Answer | Decision | Where it lands |
| --- | --- | --- |
| Q1 | A dedicated **Source + Studio** action: raw Markdown left, Studio right. VS Code's native split is not changed and still gives independent views. | §1, §7 |
| Q2 | The two panes follow a newly opened Markdown document by default, each keeping its role; the user can unlink them. Document following is described apart from scroll synchronization. | §2, §3 |
| Q3 | The paths that update both panes, whichever pane is active: an Explorer click on a Markdown file, a followed Markdown link to another document, Back / Forward. Quick Open and search results were not selected. | §2 (and open question 2) |
| Q4 | Unlinking was first "navigation only, keep the scroll setting". **Superseded by Q7**: one link, one boolean. Recorded here so it is not read as live. | §3 |
| Q5 | Running Source + Studio again reuses the existing pair with the current document; it never creates a second pair. | §1 |
| Q6 | Relinking: the document of the active pane becomes the document of both panes; unsaved changes of the other document are kept, never discarded. | §3, §4 |
| Q7 | A boolean setting, no button: navigation link and scroll link are one link. The specification names the setting and keeps the existing one working. | §3 |
| Q8 | A non-Markdown document opened in a pane of the pair is ignored: the pair stays linked on its last Markdown document. Several groups and closing a pane were not discussed: the pair is its own two panes only, and a closed pane ends the pair (writer's proposal, for the owner's review). | §2, §5 |
| Q9 | The change may modify approved requirements; each changed requirement is listed (§8) and the owner re-approves them before a Driver starts. | §8 |

## What changes

### 1. The Source + Studio command (new)

- New command `markdown-okf-schema-studio.openSourceAndStudio`, title **Open Source + Studio**,
  category "Markdown OKF-Schema Studio". Declared in `package.json` `contributes.commands`;
  shown in the command palette when `activeCustomEditorId == 'markdown-okf-schema-studio.editor'`
  or `resourceExtname == .md && !activeCustomEditorId`, and in the `editor/title` overflow menu in
  group `1_markdown` (beside Open as Text and Open in Studio at This Line), with the same
  conditions. Writer's proposal on placement (palette + editor title overflow, not the Explorer
  context menu): see open question 4.
- Registered in `src/host-vscode/activation.ts` next to `OPEN_AS_TEXT_COMMAND_ID`, with its
  `@implements_req` marker. The pair logic lives in a new host file
  `src/host-vscode/sourceStudioPair.ts` (activation.ts is 534 lines; the 800-line ratchet of the
  constitution §2 holds). Only the decision of "what to open where" that does not need `vscode`
  goes to `src/session/` or `src/core/` behind the existing ports, if any is needed; no new
  dependency-cruiser exception.
- Run on a Studio tab or on a Markdown text editor of document D, in group G:
  - G becomes the **source pane**: it shows D in the text editor, at the line shown at the top of
    the Studio page when known (as Open as Text does, SwRS-MDOKFSTUDIO-LIFE-177); a Studio tab of
    D in G is replaced by the text editor, like Open as Text.
  - The group on the right of G becomes the **Studio pane** (created when there is none, as
    `ViewColumn.Beside` does): it shows D in a Studio tab (`vscode.openWith`, view type
    `markdown-okf-schema-studio.editor`), opened **in that group**, even when a Studio tab of D is
    open in another group (unlike `StudioLines.openStudioAt` in `src/host-vscode/studioTabs.ts`,
    which reveals the existing tab in its own group: the pair must not use that path).
  - Focus stays on the source pane.
- Run when a pair already exists (Q5): no second pair. The pair's two panes switch to the
  current document (the document of the active editor or Studio tab), as in §2.
- Run on anything else (no Markdown document active): the information message
  "Open a Markdown file to open it as Source + Studio." and nothing else.
- At most one pair per window (follows from Q5).

### 2. Document following

While the link is on (§3), when a **Markdown** document E different from the pair's document
becomes the active tab of one of the pair's two panes, the extension:

- in the pane where E appeared, keeps E in that pane's role: in the source pane, a Studio tab of
  E that the default-editor association opened there is replaced by the text editor of E (as Open
  as Text does); in the Studio pane, a text tab of E opened there is replaced by a Studio tab of E;
- opens E in the other pane in that pane's role (text in the source pane, Studio in the Studio
  pane), in the pair's own group, without moving the focus away from the pane where E appeared;
- makes E the pair's document.

This covers the three paths of Q3, whichever pane is active:

- an Explorer click on a Markdown file (it opens in the active group, by default as a Studio tab);
- a Markdown link followed from the Studio pane (`src/session/features/links.ts`, today through
  `host.navigation.showDocument` → `StudioLines.openFromStudioTab`, which reveals a Studio tab of
  the target in **any** group, the cause of the live observation "the existing tab became active
  on the left"): for the pair's Studio pane, the target opens in the Studio pane and the source
  pane follows; the link's line or anchor still reaches the Studio tab (SwRS-MDOKFSTUDIO-LIFE-196);
- Studio's Back / Next in the Studio pane (`src/session/features/history.ts`), and VS Code's Go
  Back / Go Forward when they make another Markdown document active in a pane of the pair.

Tabs already open stay open: following adds or activates a tab in each pane, as VS Code does for
any open; it never closes a tab that holds a document with unsaved changes. The only tab the pair
closes is a tab it replaces by the other view of the **same** file (Studio ↔ text), which keeps
the document and its unsaved changes (one text document backs both views).

Ignored (the pair stays on its last Markdown document, Q8): a non-Markdown document, a diff, a
document in a group outside the pair, and a Markdown document that does not change the pair's
document. Groups other than the pair's two panes are never touched.

Not part of this change: following from the raw source pane's own Markdown links (VS Code's
text-editor link opening is an ordinary open; it is covered only because it makes a document
active in the source pane, see open question 2).

### 3. The one link setting (Q7, superseding Q4)

- The one boolean is the existing setting `markdownOkfSchemaStudio.preview.scrollPreviewWithEditor`
  (default `true`), declared in `src/core/configuration/settingsRegistry.ts`
  (`PREVIEW_SETTINGS.scrollPreviewWithEditor`) and generated into `package.json` by
  `just generate-settings`. Its name and default are unchanged, so every existing user value keeps
  working. Its `markdownDescription` changes to say both effects, for example: "Links the source
  editor and the preview: scrolling the source editor scrolls the preview to the same place, and
  the panes of Open Source + Studio follow the Markdown document opened in either of them. **On**:
  linked. **Off**: the preview stays where it is and each pane of the pair keeps its own document.
  The toolbar anchor button in each preview panel overrides the scrolling for that panel."
- Off: the pair stops following (§2 does nothing) and the preview stops following the editor's
  scroll (as today). The pair itself stays (its two panes are still known), so that turning the
  setting on again relinks it.
- Turning it on again while the pair's panes show different documents (Q6): the document of the
  last active pane of the pair becomes the document of both panes, by the steps of §2; the other
  document's unsaved changes stay in its still-open tab.
- `markdownOkfSchemaStudio.preview.scrollEditorWithPreview` (preview → editor direction) is not
  changed by this CR (open question 1).
- The toolbar anchor button (`src/page/features/anchorMode.ts`, `src/core/preview/previewToolbar.ts`)
  is not changed by this CR: it still switches scrolling for its panel only and does not unlink
  document following (open question 1). No new button, no new status bar item.

### 4. Unsaved changes (Q6)

No step of §1–§3 discards an unsaved change: no `tabGroups.close` on a tab of another document,
and the Studio ↔ text replacement of the same file closes the replaced tab with the document still
open in the other view. A test (§9) proves it with a dirty document in each pane.

### 5. End of the pair (Q8, writer's proposal)

- The pair ends when either of its two panes is closed (the group closes) or no longer holds any
  tab of the pair's role (the source pane has no text tab left, or the Studio pane no Studio tab).
- When the pair ends, nothing else is closed or reopened; the remaining pane is an ordinary group.
- The pair does not survive a window reload (open question 3); after a reload, Open Source +
  Studio makes it again.

### 6. Messages and terms

- New message: "Open a Markdown file to open it as Source + Studio." (§1).
- New glossary terms in `.agents/glossary/common.md`: **Source + Studio pair** (the source pane
  and the Studio pane made by Open Source + Studio), **source pane**, **Studio pane**,
  **document following**.

### 7. Unchanged

- VS Code's native Split Editor Right, Split Editor and the Studio tab's behaviour outside a pair
  (Q1): two Studio views after a native split stay the expected result.
- The side preview (`markdown-okf-schema-studio.openPreview`, the webview panel that follows the
  active text editor and locks its group, SwRS-MDOKFSTUDIO-LIFE-026 and LIFE-151).
- Open as Text and Open in Studio at This Line, outside a pair.
- The writing skill `skills/writing-for-markdown-okf-schema-studio/`: no rendered syntax changes.

## Out of scope

- Quick Open and search results as explicit paths (Q3: not selected); see open question 2 for the
  side effect of §2.
- More than one pair per window; a pair spanning more than two groups.
- Restoring the pair after a window reload (open question 3).
- A new toolbar button or status bar control for the link (Q7: no button).
- Changing the native split or the default-editor association.

## Requirements (Q9: listed for the owner's re-approval before a Driver starts)

Every requirement below is `req_lifecycle: proposed` today, in scope `lifecycle-sync` unless
noted; the CR touches no `approved` requirement. New IDs come from `okfreq new` only (never
hand-allocated), run as `uv run --no-sync --group requirements okfreq`.

New:

- StRS (lifecycle-sync), new: "A writer opens a file as Source + Studio and both panes follow
  the next Markdown document", with the user need of the goal above, paths for creating the pair,
  following, unlinking with the setting and relinking, and the end of the pair.
- SwRS (lifecycle-sync), new, derived from it:
  1. Open Source + Studio makes the pair (§1), reuses it (Q5), and its message when no Markdown
     document is active.
  2. The pair follows a Markdown document that becomes active in either pane, each pane in its
     role (§2), Explorer, link, Back / Next and Go Back / Go Forward; ignores non-Markdown and
     other groups (Q8).
  3. The link setting turns following off and on, relinking on the last active pane's document
     without discarding unsaved changes (§3, §4).
  4. The pair ends when a pane closes or loses its role (§5).

Changed (re-approval by the owner):

- StRS-MDOKFSTUDIO-LIFE-001 "A writer opens previews beside the editor or as tabs…": adds the
  Source + Studio pair as a third way (description and user need).
- StRS-MDOKFSTUDIO-LIFE-010 "The panes scroll together…": the setting that governs scrolling also
  governs document following of the pair.
- StRS-MDOKFSTUDIO-LIFE-023 "…gets the raw text on request": the source pane of a pair is a way to
  get the raw text that follows documents.
- SwRS-MDOKFSTUDIO-LIFE-156 "The settings editor lists the Studio settings in titled groups":
  its scenario table checks only the default of `scrollPreviewWithEditor` (line 84), not the
  description, so it changes only if the coder adds a check of the new description there.
- SwRS-MDOKFSTUDIO-LIFE-196 "A link, Back or Next from a Studio tab opens the target…": its "reveal
  a Studio tab of the target already open in any group" gets the exception of the pair's Studio
  pane (the target opens in that pane).
- SwRS-MDOKFSTUDIO-LIFE-197 "The history of a link followed from a Studio tab": checked by the
  coder; changes only if the pair's link opens a new Studio tab whose history must be shared (the
  SwRS text then names the Studio pane).
- SwRS-MDOKFSTUDIO-LIFE-100 "Scrolling the text editor scrolls the preview to the same line":
  unchanged in behaviour; its text names the setting by its role, and changes only if that text
  must say the setting is now the pair's link too.

Not changed: StRS-MDOKFSTUDIO-TOOLBAR-013 and SwRS-MDOKFSTUDIO-TOOLBAR-120 (the anchor button),
unless open question 1 is answered "the button unlinks too".

After the change: `just requirements-update`, a dated entry in `requirements/tiers/log.md`, and
`@implements_req` / `@tests_req` markers at the code and each test (project guideline "During a
change").

## Evidence

Each check runs at the head under test, on the shipped files (`package.json`, `out/` bundle), not
on copies.

1. **Real-window integration test** `test/integration/sourceStudioPair.test.ts`, registered in
   `test/shared/e2eGroups.ts` (group `lifecycle-sync`) and in the integration runner the way
   `openAtLine.test.ts` is, run with the `*.md` association to Studio (as `openAtLine.test.ts`
   seeds it). It snapshots `vscode.window.tabGroups` as `work/reproduce-host.cjs` does and checks,
   each step with `@tests_req`:
   - Open Source + Studio on a Studio tab of `source.md`: group 1 = text `source.md`, group 2 =
     Studio `source.md`, no other Studio tab of `source.md` created elsewhere.
   - With the Studio pane active, `vscode.open` of `other.md` (as the Explorer opens it): group 1 =
     text `other.md`, group 2 = Studio `other.md`. With the source pane active, `third.md`: group 1 =
     text `third.md` (never Studio), group 2 = Studio `third.md`. These two steps fail on the
     current code (the probe's snapshots 3 and 4).
   - A Markdown link followed in the Studio pane to a file whose Studio tab is already open in a
     third group: the target opens in the pair's Studio pane and the source pane follows; the third
     group is unchanged.
   - Studio Back in the Studio pane, and `workbench.action.navigateBack`: both panes return to the
     previous document.
   - A `.txt` or `.json` file opened in the source pane: the Studio pane stays on the last Markdown
     document.
   - Run the command again from a fourth Markdown file: the same two groups, no third group of the
     pair.
   - Setting `scrollPreviewWithEditor` to `false`: opening `other.md` changes only the active pane;
     setting it back to `true` with the Studio pane last active brings the source pane to the Studio
     pane's document.
   - A dirty document in each pane (an unsaved edit), then a following and a relink: both documents
     still dirty, with their edits, no tab of either document closed.
   - Closing the Studio pane's group ends the pair: opening another file then changes only the
     active group.
   - The native `workbench.action.splitEditorRight` on a Studio tab outside a pair still gives two
     Studio tabs (Q1 guard).
2. **Unit tests** (`test/host/` or `test/session/`, as the code lands) of the pair's decision
   logic: which pane, which role, ignored cases, relink choice, end of pair; each fails on the
   previous code (constitution §3).
3. **Package contract** `test/security/package-contract.test.ts`: the new command is declared with
   its title, palette and `editor/title` conditions, read from `package.json` at the head.
4. **Settings**: `just generate-settings` leaves `package.json` unchanged after the registry edit
   (the check in `just check`), and the new `scrollPreviewWithEditor` description is the one in
   `package.json`.
5. `just check`, `just requirements-lint`, `just requirements-ids-check`, and `just preflight`
   (constitution §4; on Windows its static and security stages, CI runs the rest, including the
   integration jobs where the new test runs).
6. A feature clip is not required by this specification (open question 5).

## Questions for the Chief of Staff

1. **Anchor button and the other scroll setting.** Q7 makes navigation and scroll one link, by a
   setting, with no button. This specification uses `scrollPreviewWithEditor` as that boolean and
   leaves the per-panel anchor button scroll-only (it does not unlink document following) and
   `scrollEditorWithPreview` unchanged. Should the anchor button in the pair's Studio pane also
   unlink / relink document following for the pair (one link everywhere), and should
   `scrollEditorWithPreview` be folded into the same boolean?
2. **Quick Open, search and source-pane links.** §2 follows any Markdown document that becomes
   active in a pane of the pair, which is how the Explorer, links and Back / Forward can be
   detected; Quick Open, search results and links opened from the raw source then follow too, as a
   side effect. Q3 did not select them. Is that side effect acceptable, or must those paths be
   excluded (which needs per-path detection and may not be reliable for the Explorer)?
3. **Window reload.** Should the pair survive a window reload (restored on its two groups), or
   end with it as proposed in §5?
4. **Where the action shows.** Proposed: command palette and the editor title overflow menu of a
   Studio tab and of a Markdown text editor. Also a title-bar icon, or the Explorer context menu?
5. **Feature clip / release note.** Should this CR ship a feature clip of the pair, or only the
   release-notes line of the next release?
