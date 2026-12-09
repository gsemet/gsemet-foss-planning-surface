# Interview answers

Short name: `split-link`

## 2026-12-08 - Creating the pair and following documents

### Q1. How should the source/Studio pair be created?

Owner decision: provide a dedicated **Source + Studio** action, with raw Markdown
on the left and Studio on the right. Preserve VS Code's native split behaviour
for independent editor views.

The duplicated Studio views observed after the native split are therefore not
the behaviour to override. The requested change is an explicit paired workflow.

### Q2. What happens when another Markdown document is opened?

Owner decision: the two panes of this pair follow the newly opened document by
default, preserving their source and Studio roles. The user can unlink them.

Document following is distinct from scroll synchronization. How the user
controls and recognizes the navigation link remains to be grilled.

## 2026-12-08 - Navigation entry points and unlinking

### Q3. Which opening paths update both linked panes?

Owner selected the following paths, regardless of which pane is active:

- Clicking a Markdown file in the Explorer.
- Following a Markdown link to another document.
- Back / Forward navigation.

Quick Open (`Cmd+P`) and search results were offered but not selected. They are
not part of the requested linked-navigation scope at this point.

### Q4. What does unlinking change?

Owner decision: unlink document navigation only. Preserve the existing scroll
synchronization setting; do not turn it off as a side effect of unlinking.

## 2026-12-08 - Reusing and relinking the pair

### Q5. What happens when Source + Studio runs again?

Owner decision: reuse the existing pair with the current document instead of
creating another independent pair.

### Q6. What happens when the user relinks different documents?

Owner decision: the document in the active pane becomes the document shown by
both panes. Preserve unsaved changes in the other document; relinking must not
silently discard them.

## 2026-12-09 - Control, edge cases, requirements

(see the numbered answers at the end)

## Still open (before 2026-12-09)

- How the navigation-link control is exposed.
- How additional groups, non-Markdown documents and closing a pane are handled.
- The affected approved requirements and the owner's agreement to change them.
- Final scope, specification approval and batch destination.

No implementation is authorized.

## Answers of 2026-12-09

7. split-link-Q7: **Control of the navigation link.** A boolean setting, no button: "Réglage boolean. Le lien de navigation et de défilement sont liés." The document-navigation link and the scroll synchronization are one link, governed by one boolean setting. This supersedes Q4: unlinking turns both off together (the existing scroll synchronization setting is the one boolean, or is replaced by it; the specification names which and keeps the existing setting working).
8. split-link-Q8: **Edge cases.** B, a non-Markdown document opened in a pane of the pair is ignored: the pair stays linked on the last Markdown document. Several groups and closing a pane are not discussed: the specification follows the pair's own two panes only, and a closed pane ends the pair (the writer proposes; the user reviews the specification).
9. split-link-Q9: **Approved requirements.** A, yes, the change may modify approved StRS/SwRS; the specification lists each changed requirement and the user re-approves them before a Driver starts.
Spec critic: yes, it changes what the user sees and decides and approved requirements (the user may flip it).
Destination: running batch batch-13.
10. split-link-Q10: **Anchor button.** A, it also toggles document following: one link, one setting.
11. split-link-Q11: **Quick Open, search results, links from the raw source.** A, acceptable: any Markdown document that becomes active makes the pair follow.
12. split-link-Q12: **Window reload.** B, the pair is restored after a reload (the specification defines how: the roles of the two panes and the linked state).
13. split-link-Q13: **How the pair is born.** A, a creation command (palette and editor title "..." menu) creates the pair once; afterwards the pair lives on its own: it follows Markdown documents, is restored on reload, and resumes when the user comes back to a Markdown document after a non-Markdown one (Q8 B). The native split is unchanged (Q1). The user asked why a command is needed; the answer is that the native split opens two Studio views, so one gesture must say "source left, Studio right".
14. split-link-Q14: **Delivery** (Chief of Staff's decision, routine gap): a release-notes line, no feature clip.
15. split-link-Q15: **The anchor button.** A, it cuts or restores only the link of the pair (scroll and following), without changing the user's global setting; other previews keep their own anchor. `scrollEditorWithPreview` stays out of scope (Chief of Staff's decision).
16. split-link-Q16: **End of the pair.** A, it ends when one of its two groups closes or when a pane has no tab left in its role; a third group never joins; the other pane becomes a normal editor.
17. split-link-Q17: **How the pair is born (supersedes Q13 and the "dedicated Source + Studio action" of Q1).** The user, 2026-12-09: no creation command; "laisse VS Code la créer telle qu'actuellement", and keep it simple ("ne sur-complique pas"). The use case to build and test in real VS Code: the user opens a Markdown file (Studio view), clicks VS Code's Split; the raw text appears on the left and Studio stays on the right; the two are linked for scrolling when the option in the Studio bar is active. If, in the Markdown, the user clicks a link to another Markdown document, or clicks another Markdown file in the file explorer, the pair is replaced by that new document (both panes show it, roles kept). The specification drops the "Open Source + Studio" command and its menu entries; the split of a Studio tab itself yields text left and Studio right (today it yields two Studio views). It must be tested in a real VS Code window with exactly this scenario. Keep the rest as simple as the earlier answers allow; the restore on reload (Q12 B) stays only as far as it stays simple, and the specification says what it does.
18. split-link-Q18: **Split while a pair already exists** (Chief of Staff's decision, keeps it simple): VS Code's split works as today (two Studio views), the existing pair is unchanged.
19. split-link-Q19: **Changing `scrollPreviewWithEditor` while a pair exists** (Chief of Staff's decision, keeps it simple): the setting is only the starting link of a new pair; it does not flip an existing pair, as every panel behaves today.
20. split-link-Q20: **"Open to the Side" / "Open With" beside on the same file.** B, they must stay two Studio views; the specification is final only once a probe proves the extension can tell them from a split (the specification says what the probe records and what the coder does if they cannot be told apart: stop and report, never guess).
21. split-link-Q21: **Tab kind when the pair follows an Explorer click.** A, each pane keeps VS Code's kind: a preview tab stays a preview tab in both panes and is replaced by the next one.
22. split-link-Q22: **"Open as Text" in the Studio pane, "Open in Studio" in the source pane, inside the pair.** B, the command works and the pair stays while another tab of the role remains in that pane.
23. split-link-Q23: **Restore after reload.** B, one CR as specified.

Spec critic fixes (the Chief of Staff's, to apply in the specification; the critic ran once, no second run): (1) add the Q18 and Q19 rows to the Decisions table, cite them in sections 1 and 3, delete the two open questions; (2) Evidence 1: clicking a row of the Explorer is a new harness capability this CR builds (Explorer view shown, row clicked), with no fallback to `vscode.open`; (3) glossary: "pairing" and "paired" already mean "a text editor shows the page's file" in the code and in SwRS-MDOKFSTUDIO-TOOLBAR-120; define both senses, move the glossary bullet out of the "Unchanged" section, reword Evidence 4 as "enabled while no text editor shows the page's file"; (4) add `docs/user/settings.md` and `docs/user/toolbar.md` to "What changes", with the split and the two effects of the anchor; (5) resolve the tab-kind (Q21), the Open as Text / Open in Studio (Q22) and the Open to the Side (Q20) points as recorded above.
24. split-link-Q24: **When the Q20 probe runs** (Chief of Staff's decision, routine): as the first step of the CR (Evidence 0), run by the Driver's coder, with the stop-and-report rule if no signal tells a split from Open to the Side; no probe outside the batch.

25. split-link-Q25: **Q20 revised after the probe** (owner, 2026-12-09): the probe found no signal telling a split from Open to the Side / Open With beside, so Q20 B is dropped: they also make the pair (text left, Studio right). No dedicated command, no extra rule.
