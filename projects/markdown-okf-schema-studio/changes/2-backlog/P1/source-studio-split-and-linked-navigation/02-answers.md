# Interview answers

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

## Still open

- How the navigation-link control is exposed.
- How additional groups, non-Markdown documents and closing a pane are handled.
- The affected approved requirements and the owner's agreement to change them.
- Final scope, specification approval and batch destination.

No implementation is authorized.
