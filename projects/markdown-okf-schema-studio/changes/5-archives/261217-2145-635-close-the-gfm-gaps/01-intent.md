# Close the GFM gaps: rendering, slash commands and icons

Make the Studio render GitHub Flavored Markdown as its specification says, and complete the palette and the `/` menu for writing it. Why: CFM 0.1 is built on GFM and declares where the Studio differs; the owner wants those gaps closed right after, not left as a list.

- **Rendering:** bare e-mail, `mailto:` and `xmpp:` addresses become links that open on a click; `~x~` is struck; `~~~x~~~` inside a sentence is not; `www.` addresses open as `http://`; the nine tags GFM disallows are shown as text, never run. Every other refused HTML is still removed.
- **Palette and `/` menu:** Heading 6; inline code (button, icon, `/` entry, shortcut, table cells included); buttons for the bulleted and numbered lists; one icon per GitHub alert type in the `/` menu.
- **What already shipped is corrected here:** the requirements merged in batch-15 that state a gap as wanted (SwRS GFM-013, GFM-014, PREVIEW-012, EDIT-130, and StRS GFM-003, whose change the owner approved).
- **Evidence:** the closed gaps leave the list of deviations of CR-623, and the CFM page no longer declares them. CFM stays 0.1 if its page is not published yet, otherwise it becomes 0.2.
- **Left out:** the `<p>` inside a tight task list item (invisible to the reader), any syntax that is not GFM.

Order: after `annotatable-markdown-flavour-spec` (CFM) and CR-623 (GFM spec examples as evidence).

Known limits: `http://` links are not encrypted, chosen by the owner for conformity; a document with a `<style>` block shows its CSS.
