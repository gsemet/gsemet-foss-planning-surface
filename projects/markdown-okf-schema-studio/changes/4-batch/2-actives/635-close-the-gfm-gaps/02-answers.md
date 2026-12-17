# Answers

Short name: `gfm-gaps`

## Series 1 (2026-12-16, the owner)

1. gfm-gaps-Q1, which deviations to close: "Tous, www compris": all of them: bare e-mail, `mailto:` and `xmpp:` linked; `~x~` struck; `~~~x~~~` not struck; disallowed HTML shown as text, never run; and `www.` opened as `http://`, as GFM says. The owner was told that this gives unencrypted links and chose it over the recommended `https://`.
2. gfm-gaps-Q2, order and version: "Juste après, même batch (Recommended)": right after the CFM specification, in the same next batch. CFM stays 0.1 and its list of deviations shrinks if the page is not published yet; otherwise this is CFM 0.2.

## Series 2 (2026-12-16, the owner)

3. gfm-gaps-Q3, disallowed HTML: "Les neuf balises GFM (Recommended)": exactly the nine tags GFM disallows (`title`, `textarea`, `style`, `xmp`, `iframe`, `noembed`, `noframes`, `script`, `plaintext`) are shown as text, never run. Accepted consequence: a document with a `<style>` block shows its CSS. Every other refused element or attribute is still removed.
4. gfm-gaps-Q4, palette and `/` menu: all four: Heading 6 (heading list and `/h6`); inline code (button with icon, `/` entry, shortcut, table cells included); palette buttons for the bulleted and numbered lists (this reverses the "no palette button" of SwRS-MDOKFSTUDIO-EDIT-130); one icon per GitHub alert type in the `/` menu.
5. gfm-gaps-Q5: "Oui, les deux (Recommended)": a click on an e-mail address opens the mail application and an `xmpp:` link opens its associated application, so `xmpp:` becomes an allowed link scheme; and the owner approves the change of StRS-MDOKFSTUDIO-GFM-003: e-mail and `xmpp:` addresses become links too, and unsafe HTML is shown as text or removed, never run.

## Series 3 (2026-12-16, the owner)

6. gfm-gaps-Q6, grilled enough after a full restatement: "Oui, prochain batch (Recommended)": specification, then critic, then ready for the next batch, after CFM.

Destination: next batch (3-ready).

Spec critic: yes; it changes what the Studio does with unsafe HTML, so a mistake would be a security one.

## Series 4 (2026-12-17, the owner; recorded after the CR had joined batch-15)

7. gfm-gaps-Q7, e-mail autolink before a version number (spec question 1): "Plus prudent": stricter than GitHub. No e-mail link when the address does not end in a letter, and also never when a version number follows the `@`: `lodash@4.17.21`, `react@19.0.0-rc` and `pkg@1.x` all stay text. A declared deviation from GitHub, written in the CFM page.
8. gfm-gaps-Q8, single tildes inside words (spec question 6 area): "Non, garder ces plages": a tilde glued between two characters does not strike, so "5~10 and 20~30" stays as written, while `~x~` is struck. A declared deviation from GFM, written in the CFM page.

Settled by the Griller on the recommendations (no behaviour choice left to the owner): the inline code shortcut also works in a table cell; one of the nine tags inside a removed container goes with its container; one of the nine tags directly in a raw `<table>`, outside any cell, shows its text above the table; the specification's questions 2 to 6 and 8 follow their recommendations (Ctrl+E / Cmd+E).

The spec critic's first pass (11 findings) is in `work/spec-critique-1.md`; the specification was not rewritten for it nor for answers 7 and 8 before the CR joined the batch.
