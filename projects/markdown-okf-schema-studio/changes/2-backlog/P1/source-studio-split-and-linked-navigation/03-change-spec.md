# Split a Studio tab into a linked source/Studio pair

Short name: `split-link`. Product revision read: `970f3d09` (main). Destination: batch-13
(`02-answers.md`, Q9).

## Goal, in the owner's terms

Markdown OKF-Schema Studio is the default editor for Markdown files. The owner opens a Markdown
file (a Studio tab) and clicks VS Code's **Split** button: the raw text must appear on the left and
Studio stay on the right, and the two scroll together while the anchor button of the Studio bar is
on. When the owner then clicks a link to another Markdown document, or another Markdown file in the
Explorer, both panes move to that document, each keeping its role: text on the left, Studio on the
right (Q17).

Today the split gives two Studio views, and opening another file moves only the active pane
(reproduced live and by the API probe of this CR, `work/host-probe-result.json`,
`bugReproduced: true`). No new command, no new button: "laisse VS Code la créer telle
qu'actuellement", and "ne sur-complique pas" (Q17).

One link governs the pair: the anchor button of the Studio pane. On, the panes scroll together
**and** follow documents together; off, they do neither (Q7, Q10, Q15).

## Decisions of `02-answers.md`, carried into this specification

| Answer | Decision | Where it lands |
| --- | --- | --- |
| Q1 | A dedicated Source + Studio action; the native split unchanged. **Superseded by Q17**: no action; the split of a Studio tab itself gives text + Studio. Splits of other tabs stay native. | §1, §7 |
| Q2 | Both panes follow a newly opened Markdown document by default, each keeping its role; the user can unlink them. | §2, §3 |
| Q3 | Explorer click, a followed Markdown link, Back / Forward update both panes, whichever pane is active; **widened by Q11**. | §2 |
| Q4 | Unlink navigation only, keep scroll. **Superseded by Q7, Q10, Q15**: one link. Recorded so it is not read as live. | §3 |
| Q5 | Reuse the existing pair instead of creating another independent pair: at most one pair per window. Without a command (Q17), a split while a pair exists is the native split (see question 1). | §1 |
| Q6 | Relinking: the document of the active pane becomes the document of both panes; unsaved changes of the other document are kept. | §3, §4 |
| Q7 | One boolean, no new button: navigation link and scroll link are one link. The existing `scrollPreviewWithEditor` setting is that boolean (its starting value); its name and default are kept. | §3 |
| Q8 | B: a non-Markdown document in a pane of the pair is ignored; the pair stays on its last Markdown document. Only the pair's two panes take part. | §2, §6 |
| Q9 | The change may modify approved requirements; each changed requirement is listed and the owner re-approves the list before a Driver starts. | Requirements |
| Q10 | The anchor button also toggles document following: one link. | §3 |
| Q11 | Quick Open, search results and links from the raw source follow too: any Markdown document that becomes active in a pane of the pair. | §2 |
| Q12 | B: the pair is restored after a window reload, **as far as it stays simple (Q17)**: what it does is in §5. | §5 |
| Q13 | A creation command. **Superseded by Q17**: no command, no menu entry. Its "afterwards the pair lives on its own (follows, restored, resumes after a non-Markdown document)" stays. | §2, §5 |
| Q14 | Delivery: a release-notes line, no feature clip. | §8 |
| Q15 | A: the anchor button cuts or restores only the pair's link (scroll and following), without changing the user's setting; other previews keep their own anchor. `scrollEditorWithPreview` is out of scope. | §3 |
| Q16 | A: the pair ends when one of its two groups closes or a pane has no tab left in its role; a third group never joins; the other pane becomes a normal editor. | §6 |
| Q17 | No creation command; the split of a Studio tab gives text left and Studio right; links and Explorer clicks replace the pair's document, roles kept; tested in a real VS Code window with exactly this scenario; restore on reload only as far as it stays simple. | §1, §2, §5, Evidence |

## What changes

The pair logic lives in a new host file `src/host-vscode/sourceStudioPair.ts`, started from
`StudioActivation.start` (`src/host-vscode/activation.ts:101`, 534 lines today; the 800-line
ratchet of constitution §2 holds). Decisions that need no `vscode` (is this a split, which pane is
which, follow or ignore, restore or drop, does the pair end) go to a pure module in `src/session/`
(or `src/core/` if it needs no port), so they are unit-tested without a window; no new
dependency-cruiser exception.

### 1. The split makes the pair (Q17, Q1, Q5)

- **What counts as a split.** VS Code opens a new editor group whose only tab is a Studio tab
  (view type `markdown-okf-schema-studio.editor`) of a Markdown document D, while the group that
  was active just before has a Studio tab of D as its active tab. This is what the title-bar
  **Split Editor** button (`workbench.action.splitEditor`) and Split Editor Right / Left / Up /
  Down do. It is seen through `vscode.window.tabGroups.onDidChangeTabGroups` and
  `onDidChangeTabs` (today only `groupLock.ts:33`, `previewPanel.ts:30` and the diff follower at
  `activation.ts:173` listen to them).
- **What the extension does.** Of the two groups, the one with the lower `viewColumn` (left, or top
  for a vertical split) becomes the **source pane**: its Studio tab of D is replaced by the text
  editor of D, at the line shown at the top of that Studio page when known, exactly as Open as Text
  does (`StudioActivation.openAsText`, `activation.ts:273`, SwRS-MDOKFSTUDIO-LIFE-177; the shared
  part is factored, not copied). The other group keeps its Studio tab: the **Studio pane**. The
  extension does not move the focus.
- **The link starts** from the Studio pane's anchor mode, which starts as every page's does today
  (saved panel state, else `scrollPreviewWithEditor`, SwRS-MDOKFSTUDIO-LIFE-170).
- **Not a split, unchanged**: a split of a text tab (two text editors, as today), Split in Group,
  moving a tab to another group, an Open With into another group, groups restored by a window
  reload (§5), and a split while a pair already exists (at most one pair per window, Q5; Q16: a
  third group never joins): that split stays native and gives two Studio views (question 1).

### 2. Document following (Q2, Q3, Q8, Q11, Q17)

While the pair is linked (§3), when a **Markdown** document E other than the pair's document
becomes the active tab of one of the pair's two panes, by any path, the extension:

- keeps E in that pane's role: in the source pane, a Studio tab of E that the default-editor
  association opened there is replaced by the text editor of E (the Open as Text step of §1); in
  the Studio pane, a text tab of E opened there is replaced by a Studio tab of E;
- shows E in the other pane in that pane's role, in that pane's own group, without moving the
  focus;
- makes E the pair's document (the document of the Studio pane's active Studio tab).

The rule is "a Markdown document became active in a pane of the pair", watched on the tab events,
not one hook per path. So every path follows:

- an Explorer click on a Markdown file (it opens in the active group, as a Studio tab by default);
- Quick Open and search results (Q11);
- a Markdown link followed from the source pane (VS Code's own link opening, Q11);
- a Markdown link followed from the Studio pane (`src/session/features/links.ts`, through
  `host.navigation.showDocument` → `StudioLines.openFromStudioTab`,
  `src/host-vscode/studioTabs.ts:88`). Today it reveals a Studio tab of the target already open in
  **any** group (`openStudioAt`, `studioTabs.ts:57`): the cause of the live observation "the
  existing tab became active on the left". From the pair's Studio pane the target opens **in the
  Studio pane**, its line or `#heading` still reaches it (SwRS-MDOKFSTUDIO-LIFE-196), and the
  source pane follows. Outside the pair, `openFromStudioTab` is unchanged;
- Studio's Back / Next in the Studio pane (`src/session/features/history.ts`) and VS Code's Go
  Back / Go Forward (`workbench.action.navigateBack` / `navigateForward`) when they make another
  Markdown document active in a pane of the pair.

Tabs already open stay open: following opens or activates a tab in each pane, as any VS Code open
does. The only tab the extension closes is one it replaces by the other view of the **same** file
(Studio ↔ text), whose text document stays open in the other view (§4).

Ignored, the pair stays on its last Markdown document (Q8 B): a non-Markdown document (`.txt`,
`.json`, an image, the settings editor), a diff editor, anything in a group outside the pair, and
the pair's own document. When a Markdown document becomes active again in a pane after a
non-Markdown one, the pair follows it by the same rule (Q13 "resumes").

### 3. One link: the anchor button of the Studio pane (Q7, Q10, Q15, Q6)

- **The pair's link is the anchor mode of its Studio pane**: the page's `scrollPreviewWithEditor`
  value that the anchor button switches (`src/page/features/anchorMode.ts`, message
  `previewAnchorModeChanged`, handled in `src/session/features/scrollSync.ts:82`). No other state.
  It is already per panel and kept in the panel's saved state, not written to the workspace or the
  user setting (SwRS-MDOKFSTUDIO-LIFE-169, its "Anchor mode" row): Q15 holds as is, and every
  preview outside the pair keeps its own anchor.
- **Off** stops scrolling together (as today) and document following. **On** restores both.
- **The button stays enabled in the pair's Studio pane while the pair exists**, even when the
  source pane shows another document or a non-Markdown file. Today it is disabled while no text
  editor shows the page's file (SwRS-MDOKFSTUDIO-TOOLBAR-120, `anchorMode.ts:63`); without this
  exception an unlinked pair could never be relinked.
- **Relink** (Q6): turning the link on while the source pane does not show the Studio pane's
  document makes the source pane show it as text (the active pane is the Studio pane, where the
  button is). The source pane's other document stays in its still-open tab with its unsaved
  changes.
- **Tooltips in the pair's Studio pane** say both effects (proposed text): on, "Source and Studio
  scroll together and follow the same document"; off, "Source and Studio scroll and navigate
  independently". Outside the pair the button's look and tooltips are unchanged.
- **The setting** `markdownOkfSchemaStudio.preview.scrollPreviewWithEditor` (default `true`,
  `src/core/configuration/settingsRegistry.ts:159`, generated into `package.json` by
  `just generate-settings`) keeps its name, default and startup behaviour: it is the starting
  value of every new page's anchor mode, so of a new pair's link. Only its `markdownDescription`
  changes, to say both effects, for example: "Makes the preview follow the editor: scrolling the
  source editor scrolls the preview to the same place, and when a Studio tab is split into source
  and Studio, the two panes also follow the Markdown document opened in either of them. **On**:
  they follow. **Off**: the preview stays where it is and each pane keeps its own document. The
  toolbar anchor button in each preview panel overrides this setting for that panel." A change of
  the setting while a pair exists does not flip it live, as for every panel today (question 2).
- `scrollEditorWithPreview` is unchanged (Q15). It already acts only while the anchor mode is on
  (`src/page/features/scrollCore.ts:381`, `:534`).

### 4. Unsaved changes (Q6)

No step discards an unsaved change: no `tabGroups.close` of a tab of another document, and the
Studio ↔ text replacement of the same file closes the replaced tab while the document stays open
in the other view. A test proves it with a dirty document in each pane (Evidence 1).

### 5. Restore after a window reload (Q12 B, kept simple by Q17)

What it does, and nothing more:

- The host keeps one record in the workspace state (`context.workspaceState`, as
  `manager.choices.load` uses it at `activation.ts:105`), key
  `markdownOkfSchemaStudio.sourceStudioPair`, value `{ sourceViewColumn, studioViewColumn }`.
  Written when the pair is made, removed when it ends (§6).
- After a reload, once the extension is active (the restored Studio tab or text editor already
  activates it), the host restores the pair when the group at `sourceViewColumn` holds a Markdown
  text tab and the group at `studioViewColumn` holds a Studio tab. The link comes back by itself:
  it is the Studio page's anchor mode, restored from its saved panel state (LIFE-170).
- Otherwise (a group is gone, VS Code did not restore a tab, the record is malformed or cannot be
  read) the record is removed and there is no pair.
- Restoring never opens, moves or closes a tab and shows no message; the restored groups are not
  read as a split (§1).

### 6. End of the pair (Q16, Q8)

- The pair ends when one of its two groups closes, or when a pane has no tab left in its role (the
  source pane no Markdown text tab, the Studio pane no Studio tab). A non-Markdown tab shown in a
  pane does not end it (§2).
- When it ends, the extension closes and reopens nothing; the remaining pane is an ordinary group,
  and the record of §5 is removed. A new split of a Studio tab makes a new pair.
- Only the pair's two groups take part; a third group never joins and is never touched.

### 7. Unchanged

- The default-editor association of `*.md`; the split of a text tab and of a Studio tab while a
  pair exists (native).
- The side preview (`markdown-okf-schema-studio.openPreview`, SwRS-MDOKFSTUDIO-LIFE-026, LIFE-151)
  and the anchor button of every panel outside the pair.
- Open as Text and Open in Studio at This Line, outside the pair.
- `package.json` commands and menus: no command, no menu entry is added (Q17).
- The writing skill `skills/writing-for-markdown-okf-schema-studio/`: no rendered syntax changes.
- New glossary terms in `.agents/glossary/common.md`: **source/Studio pair** (the two groups made
  by splitting a Studio tab), **source pane**, **Studio pane**, **document following**, **pair
  link** (scrolling together and document following, one anchor button).

### 8. Delivery (Q14)

- A release-notes line for the next release's
  `docs/releases-notes/<date>-v<version>/release-notes.md` (written by the release; this CR's pull
  request body carries it), for example: "**Split into source and Studio**: splitting a Studio tab
  now puts the raw Markdown on the left and Studio on the right; while the anchor button is on,
  the two panes scroll together and follow the Markdown document you open from a link or the
  Explorer, and they come back after a window reload."
- No feature clip.

## Out of scope

- A creation command, menu entry, new button, title-bar icon or status bar item (Q17).
- More than one pair per window; a pair over more than two groups.
- A pair made by splitting a text tab.
- Changing `scrollEditorWithPreview` (Q15) or the default-editor association.

## Requirements (Q9: listed for the owner's re-approval before a Driver starts)

Every requirement named below is `req_lifecycle: proposed` at `970f3d09`; none is `approved`, so
Q9's permission is not used, and the owner still re-approves the list. New IDs come from
`okfreq new` only, run as `uv run --no-sync --group requirements okfreq`.

New (scope `lifecycle-sync`):

- StRS: "A writer splits a Studio tab into source and Studio, and both panes follow the next
  Markdown document": the need of the goal above (making the pair, following, the one link,
  relinking, restoring after a reload, the end of the pair).
- SwRS, derived from it:
  1. Splitting a Studio tab of a Markdown document makes the pair: text in the lower column, Studio
     in the other, at most one pair; the other splits stay native (§1).
  2. The linked pair follows any Markdown document that becomes active in either pane, each pane
     in its role; a link from the Studio pane opens in the Studio pane; non-Markdown documents,
     diffs and other groups are ignored, and following resumes on the next Markdown document (§2).
  3. The anchor button of the Studio pane switches scrolling together and document following at
     once, stays enabled while the pair exists, and relinks on the Studio pane's document without
     discarding unsaved changes (§3, §4).
  4. The pair is stored for the workspace and restored after a reload when its two groups still
     hold their roles; otherwise dropped without touching a tab (§5).
  5. The pair ends when a group closes or a pane loses its role (§6).

Changed (re-approval by the owner):

- StRS-MDOKFSTUDIO-LIFE-001 "A writer opens previews beside the editor or as tabs…": adds the
  split of a Studio tab into source and Studio.
- StRS-MDOKFSTUDIO-LIFE-010 "The panes scroll together…": the link that makes the panes scroll
  together also makes the pair follow documents.
- StRS-MDOKFSTUDIO-TOOLBAR-013 "The reader decides how the panes scroll together…": in the pair,
  the anchor button decides document following too (Q10).
- SwRS-MDOKFSTUDIO-TOOLBAR-120 "The Anchor button switches whether the preview follows the
  editor": in the pair's Studio pane it stays enabled, also switches document following, relinks,
  and shows the pair tooltips.
- SwRS-MDOKFSTUDIO-LIFE-196 "A link, Back or Next from a Studio tab opens the target…": its
  reveal of a Studio tab of the target open in any group gets the exception of the pair's Studio
  pane.
- Checked by the coder, changed only if needed: SwRS-MDOKFSTUDIO-LIFE-177 (Open as Text, whose
  step the split reuses), LIFE-197 (history of a link from a Studio tab), LIFE-156 (the settings
  editor's table, if it checks the `scrollPreviewWithEditor` description), StRS-MDOKFSTUDIO-LIFE-023
  ("…gets the raw text on request").
- Unchanged and relied on: SwRS-MDOKFSTUDIO-LIFE-169 and LIFE-170 (the anchor mode is per panel,
  kept in the saved panel state), LIFE-100.

After the change: `just requirements-update`, a dated entry in `requirements/tiers/log.md`, and
`@implements_req` / `@tests_req` markers at the code and each test (project guideline "During a
change").

## Evidence

Each check runs at the head under test, on the shipped files (`package.json`, the `out/` bundle),
not on copies. Each new test fails on the previous code (constitution §3).

1. **The owner's scenario, in a real VS Code window, by real input** (Q17): a real-input scenario
   `test/integration/realInput/sourceStudioPair.ts`, registered in
   `test/integration/realInput/run.ts` like the scenarios of `previewWindow.ts` (which already
   clicks the editor title bar, `.editor-actions`), with the `*.md` association to Studio:
   - open `source.md` (a Studio tab), click the title-bar **Split Editor** button: group 1 is the
     text editor of `source.md`, group 2 its Studio tab; scrolling the text editor scrolls Studio
     (anchor on);
   - in the Studio pane, click a link to `other.md`: group 1 text `other.md`, group 2 Studio
     `other.md`;
   - click `third.md` in the Explorer: group 1 text `third.md`, group 2 Studio `third.md`;
   - each step snapshots `vscode.window.tabGroups` (as `work/reproduce-host.cjs` does) and saves
     a screenshot of the window as evidence (no username or home folder in it).
2. **Integration test** `test/integration/sourceStudioPair.test.ts`, registered in
   `test/integration/trusted-suite.ts` and `test/shared/e2eGroups.ts` (group `lifecycle-sync`) as
   `openAtLineStudio.test.ts` is; commands instead of clicks, each step with `@tests_req`:
   - `workbench.action.splitEditor` on a Studio tab makes the pair; `splitEditorDown` too (text on
     top); a split of a text tab gives two text tabs; a split while a pair exists gives two Studio
     tabs and leaves the pair as it was;
   - the source pane active, `vscode.open` of `third.md` (Explorer, Quick Open and search open
     this way, Q11): text in group 1 (never Studio), Studio in group 2; the same with the Studio
     pane active. Both fail on the current code (the probe's snapshots 3 and 4);
   - a link followed in the Studio pane to a file whose Studio tab is open in a third group: the
     target opens in the Studio pane at its `#heading`, the source pane follows, the third group
     is unchanged;
   - Studio Back in the Studio pane, and `workbench.action.navigateBack`: both panes return to the
     previous document;
   - a `.txt` and a `.json` opened in the source pane: the Studio pane stays; then a Markdown file
     in the source pane: both follow;
   - the anchor turned off in the Studio pane (through `previewAnchorModeChanged`, as the toolbar
     tests drive it): opening `other.md` changes only the active pane, the button stays enabled,
     the user setting is unchanged, a preview outside the pair keeps its anchor; turned on: the
     source pane shows the Studio pane's document;
   - a dirty document in each pane, then a following and a relink: both still dirty with their
     edits;
   - closing the Studio pane's group ends the pair: opening another file changes only the active
     group, and the workspace-state record is gone; same when the source pane's last Markdown text
     tab closes.
3. **Reload**: steps in `test/integration/reload-suite.ts` (the suite that reloads a real window):
   make the pair by the split, reload: the pair is back on the same groups, linked, no tab opened,
   moved or closed, not read as a new split, and opening `other.md` makes both panes follow; turn
   the anchor off, reload: still unlinked; close the Studio group, reload: no pair.
4. **Unit tests** (`test/session/` or `test/core/`, as the code lands) of the pure decisions:
   split or not, which pane is which, follow or ignore, resume, relink target, restore or drop
   (malformed record included), end of pair. A page unit test (`test/page/`) of the button in the
   pair's Studio pane: enabled while unpaired, pair tooltips.
5. **Package contract** `test/security/package-contract.test.ts`, read from `package.json` at the
   head: no command or menu entry added by this CR; the `scrollPreviewWithEditor` description is
   the new one. `just generate-settings` leaves `package.json` unchanged (the check in
   `just check`).
6. `just check`, `just requirements-lint`, `just requirements-ids-check`, and `just preflight`
   (constitution §4; on Windows its static and security stages, CI the rest). The pull request
   runs the heavy jobs, where the real-window tests run:
   `gh workflow run ci.yml --ref <branch> -f heavy=true`.
7. The pull request body carries the release-notes line of §8; no feature clip (Q14).

## Questions for the Chief of Staff

1. **A split while a pair exists.** From Q5 (no second pair) and Q16 (a third group never joins),
   this specification keeps that split native: two Studio views, the pair unchanged. The other
   reading is that the new split replaces the pair (the old one ends). Which one does the owner
   want?
2. **The setting while a pair exists.** `scrollPreviewWithEditor` stays a startup setting: it
   gives the starting link of a new pair, and changing it does not flip a pair already made (as
   for every panel today). Is that enough for Q7's "one boolean setting", or must a change of the
   setting also switch the live pair's link?
