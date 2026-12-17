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
