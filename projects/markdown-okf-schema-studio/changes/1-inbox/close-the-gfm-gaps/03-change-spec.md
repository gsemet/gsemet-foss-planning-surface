# Close the GFM gaps: rendering, slash commands and icons

## Goal

A writer who knows GitHub Flavored Markdown (GFM) sees the same thing in the Studio as the GFM
specification (version 0.29) says:

- a bare e-mail, `mailto:` or `xmpp:` address is a link, and a click opens the mail or chat
  application;
- `~x~` is struck, `~~~x~~~` inside a sentence is not;
- a bare `www.` address opens as `http://`;
- the nine HTML tags that GFM disallows are shown as text, and never run.

The writer also finds in the palette and the `/` menu what was missing to write GFM: Heading 6,
inline code, buttons for the two lists, and one icon per GitHub alert type.

This change comes right after the CFM specification
([annotatable-markdown-flavour-spec](../annotatable-markdown-flavour-spec/)) and CR-623 (GFM spec
examples as evidence), which both list these differences as deviations. It removes them.

## Facts

Read in the Studio at `cb459a03`, before the CFM change and CR-623 landed. The coder checks them
again at the head the work starts from.

| Fact | Where |
| --- | --- |
| Bare addresses: only `http`, `https` and `www.`; `www.` gets `https://` | `src/core/render/mystInlineTransforms.ts` (`BARE_URL`, `bareUrls`, `autolinkBareUrls`) |
| That pass runs only when the source holds `://` or `www.` | `src/core/render/mystRenderer.ts`, pass "bare URLs" |
| Strikethrough is the markdown-it rule: pairs of two tildes, a lone `~` left beside an odd run | `src/core/render/mystEngine.ts` (two parser paths: cached tokenizer when the source has no `{`, MyST's own parser otherwise) |
| Refused raw HTML: `script`, `style`, `iframe`, `textarea`, `title`, `xmp` and others are dropped with their content; `noembed`, `noframes`, `plaintext` are unknown tags, dropped | `src/core/render/mystRawHtml.ts` (`DROPPED_WITH_CONTENT`) |
| Raw HTML tables have their own list of refused tags | `src/core/render/mystTables.ts` (`BLOCKED_HTML_TABLE_TAGS`) |
| The final page passes a second barrier, the HTML sanitizer, which removes refused elements | `src/core/security/html-sanitizer.ts` |
| Link schemes `http`, `https`, `mailto` are listed in several places, the last one just before the operating system | `previewNavigation.ts`, `resource-policy.ts`, `vscodeHost.ts` (`EXTERNAL_URI_SCHEMES`), `linkNavigation.ts`, `cellInlineMarkdown.ts` |
| Comment markers stay outside `http(s)` and `www.` addresses only | `src/core/comments/inFilePlacement.ts`, `inFileSource.ts` |
| Palette: headings 1 to 5; no inline code action; the two lists are `menuOnly`; alert entries have no icon, but admonition entries have five suitable ones | `src/core/palette/paletteActions.ts` (726 lines, limit 800), `paletteIcons.ts` |
| `docs/user/editing.md` already says the palette has inline code; it does not | the palette paragraph |
| StRS-MDOKFSTUDIO-GFM-003 is approved, and says only `http(s)` and `www` addresses become links | `requirements/tiers/strs/` |

## Decisions

| Answer | Decision | Section |
| --- | --- | --- |
| Q1 | All rendering gaps are closed, `www.` as `http://` included (the owner knows these links are not encrypted) | 1, 2, 3 |
| Q2 | Right after the CFM specification, in the same next batch. CFM stays 0.1 if its page is not published yet, otherwise it becomes 0.2 | 6 |
| Q3 | Exactly nine tags are shown as text: `title`, `textarea`, `style`, `xmp`, `iframe`, `noembed`, `noframes`, `script`, `plaintext`. A document with a `<style>` block shows its CSS. Every other refused element or attribute is still removed | 3 |
| Q4 | Heading 6; inline code (button with icon, `/` entry, shortcut, table cells included); buttons for the bulleted and numbered lists; one icon per GitHub alert type in the `/` menu | 4 |
| Q5 | A click on an e-mail address opens the mail application, a click on an `xmpp:` link its associated application. `xmpp:` becomes an allowed link scheme. The owner approves the change of StRS-MDOKFSTUDIO-GFM-003 | 1, 5 |
| Q6 | Grill closed: specification, spec critic, then ready for the next batch, after CFM | none |

Where this text follows a recommendation the owner has not confirmed, it says so with the number of
the question at the end, for example (question 1).

## 1. Addresses that become links

### What is linked

The rules are those of the GFM section "Autolinks (extension)".

| Written | Link target | Shown text |
| --- | --- | --- |
| `www.example.com` | `http://www.example.com` | as written |
| `http://…`, `https://…` | as written | as written (unchanged) |
| `ana@example.com` | `mailto:ana@example.com` | as written |
| `mailto:ana@example.com` | as written | as written |
| `xmpp:ana@example.com`, `xmpp:ana@example.com/room` | as written, with the one optional `/` part | as written |

- **E-mail address:** before the `@`, letters, digits, `.`, `-`, `_`, `+`; after it, letters,
  digits, `-`, `_`, in parts separated by dots, with at least one dot. A dot at the end is not part
  of the address. An address that ends in `-` or `_` is not a link at all.
- **`xmpp:` resource:** letters, digits, `@` and `.`. It stops at a second `/`.
- **Package versions:** a text such as `lodash@4.17.21` is not a link: the last character of the
  address must be a letter (question 1).
- An `@` inside an `http(s)` address belongs to that address: no second link inside it.
- Nothing is linked where bare web addresses are not linked today: code spans and blocks, existing
  links, images, math, roles and directive names, raw HTML attributes.
- Frontmatter values and the source file are not touched.

### Work

- `mystInlineTransforms.ts` recognises the new forms, in one left-to-right reading shared by the
  renderer and the comment code. If the file passes the size limit, the address rules move to a
  file of their own with their `@implements_req` markers.
- `mystRenderer.ts`: the pass also runs when the source holds an `@`.
- The reading stays linear in time: 100 000 characters of `a`, of `@`, or of `a@` take less than a
  second, as GFM-013 already asks for web addresses.

### What a click does

- `xmpp:` joins `http`, `https` and `mailto` in every list of the facts table, and in their comments
  and messages. This also allows `[chat](xmpp:ana@example.com)` and `<xmpp:ana@example.com>`.
- The last check before the operating system (`EXTERNAL_URI_SCHEMES` in `vscodeHost.ts`) accepts
  `xmpp` and still refuses everything else.
- If no application is associated with `xmpp:`, the system decides what to show, as for `mailto:`.
- The HTML export and the embeddable Studio use the same classification, so they follow.
- The temporary display of a table cell (`cellInlineMarkdown.ts`) accepts `xmpp:` too.
- What the paste and link panel recognise as an address does not change (question 5).

### Comments beside an address

An in-file comment marker must never land inside an e-mail, `mailto:` or `xmpp:` address, because it
would break the link. `inFilePlacement.ts` and `inFileSource.ts` treat these addresses as they treat
web addresses. Comments already in a document keep their place.

## 2. Strikethrough

- One or two tildes strike, when the opening and closing runs have the same length.
- Three tildes or more never strike, and stay as written.
- `~x~~` and `~~x~` strike nothing.
- Both parser paths of `mystEngine.ts` apply the same rule: the same sentence gives the same result
  with and without a `{` elsewhere in the document.
- A fenced block opened by `~~~` at the start of a line is still a fence.
- MyST's subscript role (`{sub}`) is not affected.
- The places that read the two-tilde form learn the one-tilde form: `mystSyntaxDetect.ts`,
  `rawCopyInline.ts` (copying a struck part gives back its tildes) and `cellInlineMarkdown.ts`.
- The Strikethrough button still writes `~~x~~`. On a text already struck with `~x~` it removes the
  single tildes instead of adding two more (question 6).

## 3. Disallowed HTML shown as text

### Rule

For the nine tags of Q3, in any letter case, opening or closing, with or without attributes:

- **The tag itself becomes text**, exactly as written, for example `<script src="x.js">`.
- **What is between the tags follows the ordinary rules** (question 3). Text is shown. Allowed HTML is
  drawn. Refused HTML is removed. So `<script>alert(1)</script>` shows
  `<script>alert(1)</script>`, and an `<img onerror=…>` inside it loses its `onerror`.
- A tag that is never closed is still shown as text, and the rest of the document is still drawn.

This is what the GFM section "Disallowed Raw HTML" says: only the first `<` is replaced.

| Case | Result |
| --- | --- |
| A `<style>` block | Its tags and its CSS are shown as a paragraph; no style is applied |
| `<iframe src="…">` | The tag is shown; nothing is loaded |
| One of the nine tags in a cell of a raw HTML table | Shown as text too (question 2) |
| One of the nine tags in a `<details>` body or an included file | Shown as text |
| `<title>` or `<style>` inside a raw `<svg>` picture the Studio draws | Unchanged: part of the picture (question 4) |
| An HTML comment that holds one of the tags | Still a comment, not shown |
| A code span or code block | Unchanged |
| `object`, `embed`, `noscript`, `template`, `math`, `frameset`, `applet`, forms, event attributes, unsafe schemes | Still removed, as today |

### Safety

- The tag enters the page as an **escaped text node**. No step may build it as an HTML string, and no
  element of the nine names is ever created in the page.
- The sanitizer (`html-sanitizer.ts`) does not change. It stays the second barrier: if the first one
  fails, the element is removed, never run.
- Text that is shown must not be read as HTML again by a later step, for example the raw details pass
  that parses a body again, the incremental page update, the HTML export or the find bar.

### Work

- `mystRawHtml.ts`: the nine names leave `DROPPED_WITH_CONTENT` and become text tokens. A raw HTML
  node that holds only such a tag is no longer dropped as empty.
- `mystTables.ts`: the raw HTML table code does the same in a cell. Its HTML parser reads some of
  these elements in a special way (`textarea`, `title`, `xmp`, `plaintext`), so a test covers each of
  the nine, closed and unclosed.
- One list of the nine names, used by both files.
- The text is mapped to its source lines as other raw HTML is, so click, comment and edit work on it.

## 4. Palette and `/` menu

| Addition | Palette | `/` menu | Where it works |
| --- | --- | --- | --- |
| Heading 6 | in the heading list | `/h6`, as `/h1` to `/h5` | text blocks |
| Inline code | a button with a new icon, beside Strikethrough | an entry "Inline code" | text blocks and table cells, in every mode |
| Bulleted list, Numbered list | two buttons in the block group, with their existing icons | unchanged | text blocks, in the same modes as today's `/` entries |
| GitHub alerts | unchanged | one icon each | unchanged |

The place of the buttons is question 7.

### Inline code

- It wraps the selection in backticks, and removes them when the selection is already inline code.
- A selection that holds a backtick gets a longer run of backticks, with spaces where CommonMark needs
  them, so the text stays the same.
- With no selection, it inserts the two backticks and puts the caret between them, as Bold does.
- The shortcut is Ctrl+E, Cmd+E on macOS, as on GitHub (question 8). It follows EDIT-088 like B, I
  and K: the typed letter first, never with Shift or Alt, and it appears in the tooltip. It acts in
  the block text box only.
- VS Code uses Ctrl+E (Quick Open) and Cmd+E (find) itself. In the text box, only the Studio acts; a
  test in a real window proves it.
- The `/` entry must stay distinct from "Code block": `/code` still lists the code block first, and
  the new icon differs from the two code block icons.

### Lists

`bulletList` and `numberedList` lose `menuOnly`. They get no shortcut and stay out of the table cell
menu. If nothing uses `menuOnly` any more, it is removed.

### Alert icons

Each alert type reuses the icon of the admonition with the same name: note, tip, important, warning,
caution. The two families then look alike in the menu.

`paletteActions.ts` is close to the size limit: split it by family if needed, and move the requirement
markers with the code.

## 5. Requirements

The change of StRS-MDOKFSTUDIO-GFM-003 is approved by the owner (Q5). Its new meaning: e-mail and
`xmpp:` addresses become links too; unsafe HTML is shown as text or removed, never run. Its
description, rationale, diagram and options are corrected where they say otherwise.

| Requirement | Change |
| --- | --- |
| SwRS GFM-013 | `www.` opens as `http://`; e-mail, `mailto:`, `xmpp:` linked; refusals and time limit extended |
| SwRS GFM-014 | One or two matching tildes strike, three never; title corrected |
| SwRS GFM-017 | The nine tags in a raw HTML table cell are shown as text (question 2) |
| SwRS PREVIEW-012 | The nine tags are shown as text; the others are still dropped |
| SwRS EDIT-130 | The two lists have buttons; still no shortcut, still not in a table cell |
| SwRS EDIT-081, EDIT-116 | Heading 6; the new `/` entry; the alert icons |
| SwRS EDIT-072, EDIT-129, EDIT-088 | List of buttons; inline code as a marker that toggles; the new shortcut |
| SwRS PREVIEW-056, TRUST-010 | `xmpp` among the allowed schemes |
| StRS PREVIEW-016 | Its option text names the allowed schemes: add `xmpp`. This StRS is still `proposed`, so no approval is needed |

The coder also searches the requirements for the old wording, at least in EDIT-073, EDIT-080, EDIT-118,
TABLE-012, PREVIEW-053, PREVIEW-054, TRUST-005 and TRUST-009, and corrects only what became false.
`just requirements-update` and a dated entry in `requirements/tiers/log.md` close the work.

## 6. Deviations, CFM page, documentation

- **CR-623's list** (`test/core/render/gfm-spec-examples/deviations.json`): remove every entry this
  change closes. Only the `<p>` inside a tight task list item stays. The conformance note in
  `requirements/guidelines/project.guidelines.md` and the site text then name that one difference.
  If an example still differs for another reason, the coder reports it and does not list it alone.
- **CFM page** (`docs/cfm/`): it no longer declares the closed deviations, and its examples and
  expected results follow. Whether the remaining `<p>` is named there is the CFM page's own rule; this
  change does not add it.
- **CFM version:** at the head, the coder checks whether a release was made after the CFM page was
  merged, because a release publishes the site. No release: correct 0.1 in place. A release: write
  0.2 by the CFM page's own version rules, and leave 0.1 as published.
- **User documentation:** `docs/user/editing.md` (palette, shortcuts, `/` menu),
  `docs/security-evidence.md` and `docs/feasibility-authentic-html.md` (allowed schemes).
- **Writing skill** `skills/writing-for-markdown-okf-schema-studio/`: addresses, tildes, and the line
  that lists dropped HTML.
- **Changelog**, "Unreleased": the new links and tildes, the palette additions, and two visible changes
  for existing documents: `www.` links now open as `http://`, and a `<style>` or `<script>` written in
  a document now shows as text.

## Out of scope

- The `<p>` inside a tight task list item: a reader does not see it.
- Any syntax that is not GFM.
- Any other refused HTML element or attribute: still removed.
- The sanitizer's rules.
- An `https://` option for `www.` addresses, or a setting for any of these rules.
- New palette buttons for the alerts.

## Evidence

A test that guards a shipped file (CFM page, deviations list, skill, documentation) reads that file at
the head under test, not a copy. Each behaviour change has a test that fails on the previous code, and
each changed assertion is explained in the pull request.

1. **GFM examples:** CR-623's test passes with the closed entries removed: 491 and 493 (tildes), 622 to
   628 (`www.`), 630 and 633 (e-mail, `mailto:`, `xmpp:`), 657 (disallowed HTML).
2. **CFM examples:** the CFM test passes with the corrected page.
3. **Addresses:** each row of section 1, the refusals, the places that are never linked, and the time
   limit.
4. **Tildes:** each rule of section 2, on both parser paths.
5. **Disallowed HTML, security:** for each of the nine tags, alone in a block, in a sentence, in a raw
   table cell, in `<details>` and in an included file; unclosed, in mixed case, with attributes, and
   nested in one another. Each time, the final page holds the text and no such element, no event
   attribute and no unsafe scheme. The same check runs on the HTML export and after an incremental
   update. 100 000 characters of unclosed tags stay within a second.
6. **Other refused HTML:** the existing tests for `object`, `embed`, forms and event attributes pass
   unchanged.
7. **Clicks:** a click on an e-mail and on an `xmpp:` link sends the right address to the system call,
   and other schemes are still refused. No real mail or chat application is opened by a test.
8. **Comments:** a comment on the words beside or around each new kind of address keeps the link whole.
9. **Palette:** tests for each row of section 4, in a text block and in a table cell, and for inline
   code with backticks in the selection.
10. **Shortcut in a real window:** Ctrl+E (Cmd+E) writes inline code, one undo removes it, and neither
    Quick Open nor the find of VS Code opens. The real-window jobs run on the branch with the manual
    CI dispatch of AGENTS.md before the merge.
11. **Screenshots:** the palette, the `/` menu with the alert icons, and a page with a shown
    `<script>`. Addresses use `example.com`; no user name or home folder is visible.
12. `just preflight` passes, and CI is green on a head that contains `origin/main`.

## Questions for the Chief of Staff

The text above follows each recommendation. The first three change what a reader sees.

1. **`lodash@4.17.21`:** the wording of the GFM specification makes it an e-mail link. As I remember
   GitHub's own parser, it refuses an address that does not end in a letter; I did not check this.
   *Recommended:* do not link it. No GFM example depends on it, and technical documents are full of
   such texts. It is a small departure from the wording, so the CFM page would state the rule.
2. **The nine tags in a raw HTML table cell:** SwRS GFM-017 says they are removed there, and the answers
   do not name that requirement. *Recommended:* show them as text there too, as Q3 says with no
   exception.
3. **What "shown as text" covers:** only the tag, or the whole element with its content literal?
   *Recommended:* only the tag, as GFM says. Formatting inside still applies.
4. **`<svg>` pictures:** *Recommended:* unchanged. A `<title>` or `<style>` inside a drawn picture is
   not shown as text.
5. **Pasting an `xmpp:` address, or selecting one before opening the link panel:** today only `http`,
   `https` and `mailto` (and `tel` in pasted HTML) are recognised. *Recommended:* leave this as it is.
6. **Strikethrough button on `~x~`:** *Recommended:* it removes the single tildes, and still writes two
   when it strikes.
7. **Place of the new buttons:** *Recommended:* inline code beside Strikethrough, the two lists in the
   block group.
8. **Shortcut for inline code:** the answer asks for one without naming it. *Recommended:* Ctrl+E,
   Cmd+E on macOS, as on GitHub. Nothing in the Studio uses it.