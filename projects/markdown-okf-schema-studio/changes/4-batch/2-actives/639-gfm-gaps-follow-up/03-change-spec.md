# Finish the GFM gaps: version numbers after @, glued tildes, docs

## Goal

CR-635 (PR 736) closed the gaps between the Studio and GitHub Flavored Markdown (GFM), but it merged
before two owner answers and the spec critic's first pass reached its specification. This change
finishes the work. It ships in batch-15, before the 1.18.0 release.

A writer of technical documents sees:

- `react@19.0.0-rc`, `pkg@1.x` and `lodash@4.17.21` as plain text, never as an e-mail link;
- "5~10 and 20~30" exactly as written, while `~x~` is still struck;
- both rules declared on the CFM 0.1 page as differences from GitHub and GFM;
- a CFM page, a changelog and requirements that say what the Studio does.

The other points CR-635 left open were checked one by one against `origin/main` at `1e4a54f4`. A point
main already meets is recorded as met, with its proof, and nothing changes for it.

## Decisions

| Answer | Decision | Section |
| --- | --- | --- |
| 1 (CR-635 Q7) | No e-mail link when a version number follows the `@`, in addition to the rule "the address ends in a letter". Stricter than GitHub, declared on the CFM page | 1, 4 |
| 2 (CR-635 Q8) | A single tilde glued between two characters does not strike: "5~10 and 20~30" stays as written; `~x~` is still struck. A difference from GFM, declared on the CFM page | 2, 4 |
| 3 | Batch-15, below the 1.18.0 release CR. CFM stays 0.1: the page was never published in a release, and a version never published may change under its number | 4 |
| 4 | One of the nine disallowed tags inside a container that is removed with its content goes with that container | 3 |
| 5 | One of the nine directly in a raw `<table>`, outside any cell, shows its text above the table | 3 |
| 6 | The inline code shortcut (Ctrl+E, Cmd+E on macOS) also works in a table cell | 3 |
| 7 | Each critic finding is checked against main first. A finding main already meets is recorded as met, with its proof, and changes nothing | 5 |
| 8 | "A version number follows the `@`" means: the part after the `@` starts with a digit. The rule is checked against GitHub's own refusals and stated with examples | 1 |

Answer 3 is confirmed at `1e4a54f4`: the last release tag is `v1.17.0` (2026-12-13), and the CFM page was
merged after it (`3cc4a4c8`, 2026-12-17). The coder checks again at the head the work starts from. If a
release tag came after `3cc4a4c8`, the coder stops and reports it, because the page would then be
published.

## 1. Addresses with a version number after the `@`

### What GitHub does

GitHub's parser (cmark-gfm, `extensions/autolink.c`) refuses an e-mail address only when its last
character is not a letter, when its domain has no dot, or when it holds a second `@`. Nothing in it looks
at the first character after the `@`. So GitHub links `react@19.0.0-rc`, `pkg@1.x` and `ana@163.com`,
and refuses `lodash@4.17.21`. Main does the same today (`src/core/render/bareAddresses.ts`, `domainEnd`:
only the last letter is checked).

### The rule

An e-mail address is a link only if both are true:

- its last character is a letter (unchanged);
- the first character after its `@` is not a digit (`0` to `9`). This is new, and it is stricter than
  GitHub.

| Written | Today on main | After |
| --- | --- | --- |
| `ana@example.com` | link | link |
| `lodash@4.17.21` | text (ends in a digit) | text |
| `react@19.0.0-rc` | link | text |
| `pkg@1.x` | link | text |
| `ana@163.com`, `x@1password.com` | link | text (see "Consequence" below) |
| `pkg@v2.x` | link | link: the part after the `@` starts with a letter, so the rule does not apply |
| `mailto:pkg@1.x`, `xmpp:pkg@1.x` (bare) | link | text: the bare `mailto:` and `xmpp:` forms read the same domain |
| `xmpp:ana@example.com/laptop2` | link | link: the rule is on the domain, and the `/` resource after it is unchanged |
| `[x](mailto:pkg@1.x)`, `<mailto:pkg@1.x>` | link | link: a link written as a link is not a bare address |

**Consequence.** A real address whose domain starts with a digit is not linked either: `ana@163.com`,
`x@1password.com`. Answer 8 defines the rule this way, so this specification follows it. The question
section gives this to the Chief of Staff to pass on; it does not block the work.

### Work

- `src/core/render/bareAddresses.ts`, `domainEnd` (or `emailEnd`, which every form calls): return -1 when
  the character after the `@` is an ASCII digit. The file comment and the comment of `domainEnd` state
  both rules. The reading stays one pass, left to right, and linear in time.
- The comment code (`src/core/comments/inFileSource.ts`) uses the same `bareAddresses`, so a comment
  marker is placed as the renderer links. Nothing else changes there.
- The temporary display of a table cell (`src/page/modules/cellInlineMarkdown.ts`) does not link bare
  addresses today; this change does not add that.

## 2. A single tilde between two letters or digits

### What main does today

The patched markdown-it rule (`scripts/myst-patches.mjs`, `STRIKE_PATCHED`) strikes one or two tildes
between runs of the same length, as GFM does. With that patch applied, `5~10 and 20~30` gives
`5<s>10 and 20</s>30`, and `a~b~c` gives `a<s>b</s>c`. Answer 2 is not met.

### The rule

A run of exactly **one** tilde with a letter or a digit (any script, `\p{L}` or `\p{N}`) right before it
and right after it is plain text. It neither opens nor closes a strike.

| Written | After |
| --- | --- |
| `5~10 and 20~30` | as written, no strike |
| `a~b~c`, `H~2~O` | as written (GitHub strikes `b` and `2`) |
| `5~10 and ~x~` | "5~10 and " as written, `x` struck |
| `~x~`, `This ~x~ text`, `(~x~)`, `**~x~**`, `~*y*~` | struck, as today |
| `a~~b~~c` | struck, as today: the rule is about a single tilde, and two tildes keep the GFM rule |
| `~~~x~~~`, `~x~~`, code spans, `~~~` fences | unchanged |

**Why letters and digits, not "any character".** Answer 2 says "glued between two characters" and keeps
`~x~` struck. If punctuation counted, `(~x~)` and `**~x~**` (both struck today and in the GFM examples
kept by CR-635) would stop striking, because their tildes touch `(` or `*` on one side. Letters and
digits cover every case the answer names ("5~10 and 20~30") and keep `~x~` struck wherever it stands.
This is the same idea as the CommonMark rule that keeps an `_` inside a word from opening emphasis.

### Work

Every place that reads strikethrough applies the same rule:

- `scripts/myst-patches.mjs`, `STRIKE_PATCHED`, `strikethrough_tokenize`: a run of one tilde whose
  characters before and after are letters or digits is pushed as text, with no delimiter. Both parser
  paths of `src/core/render/mystEngine.ts` use this rule, so they give the same result. The comment at the
  top of the file says so. The patch still checks the markdown-it version and content as today.
- `src/page/modules/cellInlineMarkdown.ts` (`closingTilde`, `appendCellInline`): a glued single tilde
  neither opens nor closes.
- `src/core/mapping/rawCopyInline.ts` (`matchEmphasis`): a glued single tilde is not a strike delimiter,
  so copying part of "5~10 and 20~30" gives the text back as written.
- `src/page/modules/inlineEditActions.ts`, `toggleStrikethrough`: the button removes single tildes only
  when they strike under this rule. With the caret in "10" of "5~10~20" it adds `~~`; it does not remove
  the tildes of the range.
- `src/core/render/mystSyntaxDetect.ts` only notes that a strike may be present. A false "may be present"
  costs nothing, so it does not change.

## 3. Settled points and the critic's findings on the tags and the palette

| Point | State on main at `1e4a54f4` | This change |
| --- | --- | --- |
| Answer 4: one of the nine inside a removed container | Met in the code. In `src/core/render/mystRawHtml.ts`, `tokenize` reads an opening tag of `DROPPED_WITH_CONTENT` (`object`, `embed`, `noscript`, `template`, `svg`, `math`, `frameset`, `applet`) and skips to its closing tag before it reads anything inside. In a raw table, `rawHtmlChildren` of `src/core/render/mystTables.ts` returns nothing for a `BLOCKED_HTML_TABLE_TAGS` element (`embed`, `form`, `object`, `svg`). No test proves either | A test, no code change unless it fails |
| Answer 5: one of the nine directly in `<table>`, outside any cell | Met in the code: `neutraliseDisallowedHtml` turns the tag into text before parse5 reads the table, and parse5 moves text found directly in a table in front of the table ("foster parenting"). `rawHtmlChildren` keeps that text. No test proves it | A test, no code change unless it fails |
| Answer 6: Ctrl+E (Cmd+E) in a table cell | Met in the code: `src/page/features/tableCellEditor.ts:585` calls `paletteShortcut` (`src/page/features/textControls.ts:224`), which runs an action whose scopes include `cell`, and `inlineCode` has `scopes: ["block", "cell"]` (`src/core/palette/paletteActions.ts`). `test/page/modules/inlineCodeAction.test.ts` proves the shortcut and the edit in a cell, but not the key pressed in an open cell editor. Scenario S3 of SwRS-MDOKFSTUDIO-TABLE-012 names B, I and K only | Add a row to TABLE-012 S3 and a test of the key in a cell editor |
| Critic 3: tables matched by rank, with a table inside one of the nine | Open. `collectTableAlignments` counts the tables of a raw block from its stored value, and `applyTableAlignments` matches the tables of the written page by rank. Since CR-635 a table written inside `<textarea>`, `<xmp>` or `<script>` is drawn instead of being dropped. No test checks that the tables after it keep their alignment | A test (below). If the ranks differ, `collectTableAlignments` counts the tables that are drawn, so each table gets its own alignment |

For critic 3, the test document has a raw block `<textarea><table><tr><td>in</td></tr></table></textarea>`,
then a pipe table with a centred column (`| :-: |`), then a raw `<table>`, a `<script><table>…</table></script>`
in a raw block, then a second aligned pipe table. Each pipe table keeps its own alignment, and the
tables shown as text carry no alignment that belongs to another table. The same check covers `<xmp>`
and `<plaintext>`, which parse5 reads in a special way.

## 4. CFM page, changelog, writing skill, requirements

### CFM page (`docs/cfm/0.1/index.md`)

The version stays 0.1 (answer 3).

- **"Where CFM 0.1 differs from GFM"** (line 124): the table has three rows.
  - Addresses: `react@19.0.0-rc`, `pkg@1.x`, `lodash@4.17.21`. GFM: GitHub links the first two, and the
    wording of the specification links all three. CFM 0.1: text, because an address is a link only if
    its last character is a letter and the part after its `@` does not start with a digit.
  - Tildes: `5~10 and 20~30`. GFM: "10 and 20" is struck. CFM 0.1: as written, because a single tilde
    between two letters or digits neither opens nor closes a strike.
  - The unclosed `<strong>` or `<em>` row, unchanged.
- **Line 30:** "with the two differences" becomes "with the three differences".
- **Line 131:** "one or two tildes strike, three or more do not" gets the exception of the single tilde
  between letters or digits. Its address part names both refusals.
- **Raw HTML** (line 51): "removes everything else, in particular scripts and event handlers" is false
  since CR-635. It becomes: the tool removes the other elements and attributes, in particular event
  handlers, and shows the nine tags that GFM disallows as text, as stated below.
- **Where the markers go** (line 241): "a web address" becomes "a web, e-mail, `mailto:` or `xmpp:`
  address", as `src/core/comments/inFileSource.ts` does since CR-635.
- **Examples:** new examples would renumber the rest of the page, so examples 9 and 11 are extended in
  place instead:
  - Example 9: `Write to ada@example.com today, but not to lodash@4.17.21, react@19.0.0-rc or pkg@1.x.`
    Result: only "ada@example.com" is a link.
  - Example 11: `This is ~x~ here, from 5~10 and 20~30.` Result: the letter "x" is struck, without its
    tildes, and "5~10 and 20~30" is shown as written.
  - `test/core/render/cfm-spec-examples/0.1.json`: the checks of examples 9 and 11 follow: one link only
    in 9; in 11 one `del` holding "x", and the paragraph text holding "5~10 and 20~30".

### GFM examples of CR-623

`test/core/render/gfm-spec-examples/deviations.json` does not change. None of the 18 examples that CR-623
recorded has a digit after an `@` or a single tilde between letters or digits. A search of
`examples.json` at `1e4a54f4` found none, so neither new rule changes their result. The conformance
note in `requirements/guidelines/project.guidelines.md` lists only what that file lists, so it does not
change either.

### Changelog (`CHANGELOG.md`, "Unreleased")

CR-635's first entry is corrected in place, because 1.18.0 is not released yet:

- the parenthesis on `lodash@4.17.21` names both refusals with `react@19.0.0-rc` and `pkg@1.x`, and says
  that GitHub links those two;
- the tilde sentence adds: a single tilde between two letters or digits does not strike, so
  `5~10 and 20~30` stays as written;
- the visible changes for existing documents add: in `git@github.com:org/repo.git`, the part
  `git@github.com` is now an e-mail link, as on GitHub. A code span keeps it as text.

### Writing skill (`skills/writing-for-markdown-okf-schema-studio/SKILL.md`, line 37)

The GFM row says that `lodash@4.17.21`, `react@19.0.0-rc` and `pkg@1.x` are not links, and that a single
tilde between letters or digits (`5~10`) does not strike. The skill test
(`test/core/render/writingSkill.test.ts`) passes on the edited file.

### Requirements

| Requirement | Lifecycle | Change |
| --- | --- | --- |
| SwRS-MDOKFSTUDIO-GFM-013 | proposed | S4: rows `react@19.0.0-rc`, `pkg@1.x`, `ana@163.com` (no link) and `pkg@v2.x` (link); a row for the bare `mailto:` and `xmpp:` forms. Verification notes name the new tests |
| SwRS-MDOKFSTUDIO-GFM-014 | proposed | Normative statement: the single tilde between two letters or digits stays literal (60 words at most). S3: rows `5~10 and 20~30`, `a~b~c`, `(~x~)`, `a~~b~~c`. Criteria follow |
| SwRS-MDOKFSTUDIO-PREVIEW-012 | proposed | A scenario row: one of the nine inside a container removed with its content goes with it |
| SwRS-MDOKFSTUDIO-GFM-017 | proposed | Rows: one of the nine directly in `<table>` shows its text above the table; one inside a blocked table element goes with it |
| SwRS-MDOKFSTUDIO-GFM-020 | proposed | A row: a table inside one of the nine tags does not shift the alignment of the tables after it |
| SwRS-MDOKFSTUDIO-TABLE-012 | proposed | S3: a row "Text selected in a cell and Cmd+E (Ctrl+E on other platforms): the text becomes inline code, the key is stopped" |
| StRS-MDOKFSTUDIO-GFM-003 | **approved** | Path S1 option line "Option SwRS-MDOKFSTUDIO-GFM-014 (boundary): a single tilde pair and tildes in code stay literal" is false since CR-635. It becomes "three or more tildes, a single tilde between letters or digits, and tildes in code stay literal". **Only with the owner's agreement** (question 1); without it, GFM-003 is not touched and the PR names the stale line |

The description of GFM-003 ("show them as GitHub would") does not change. The two differences are
boundary cases carried by the SwRS and declared on the CFM page.

`just requirements-update` runs after the change, and `requirements/tiers/log.md` gets a dated entry
that names answers 1 and 2 and the critic findings closed. If GFM-003 changes, its `approved_by` and
`approved_at` are set from the recorded agreement, and the PR body lists it under "Approved requirements
changed".

## 5. The critic's findings, one by one

| # | Finding | State on main at `1e4a54f4` | Proof or section |
| --- | --- | --- | --- |
| 1 | `title` and `textarea` are allowed by the sanitizer, so the second barrier covers seven of the nine | **Met.** The first barrier handles all nine by name: `DISALLOWED_HTML_TAGS` in `src/core/render/disallowedHtml.ts:15` holds `title` and `textarea`, and `tokenize` (`mystRawHtml.ts`) and `neutraliseDisallowedHtml` (tables) turn them into text. `test/core/render/disallowedHtml.test.ts` (`assertSafe` on the rendered HTML and on the final page, for each of the nine) proves that no such element is left | none |
| 2 | "No HTML string" cannot be met; state the observable result | **Met in behaviour**: the tests check what can be observed (no element of the nine in the rendered page, the final page, the HTML export or after an incremental update). But the comment of `src/core/render/disallowedHtml.ts` (lines 7 and 8) still says "no step builds it as an HTML string", which `neutraliseDisallowedHtml` does for tables | The comment is corrected to the observable rule. A wrong security statement misleads the next reader; this is the only change for this finding |
| 3 | Table alignments matched by rank | Open | Section 3 |
| 4 | Nine tags in a removed container | Met in the code, not tested | Section 3 |
| 5 | A nine tag directly in `<table>` | Met in the code, not tested | Section 3 |
| 6 | Inline code shortcut in a cell; TABLE-012 S1, S3, S5 | S1 and S5 **met** (commit `2e4f9b8b`); S3 open | Section 3 |
| 7 | Package versions after the `@`; `xmpp:` affected too | Open | Section 1 (the bare `xmpp:` domain follows the rule, its resource does not) |
| 8 | CFM page: rule on `@` addresses, marker placement, "removed" | Open | Section 4 |
| 9 | `docs/user/slash-menu.md` line 9 | **Met.** Commit `2e4f9b8b` changed it to "Bulleted and Numbered list are also palette buttons; `/h6` gives Heading 6, `/backtick` inline code, and the five alert entries show the icons of their admonitions" | none |
| 10 | Evidence covers every relevant CR-623 GFM example (631, 632, 634, 635) | **Met.** `examples.json` holds 18 examples; in this area they are 491 to 493, 622 to 624, 629, 630, 633 and 657. Examples 631, 632, 634 and 635 are not among them. `test/core/render/gfmSpecExamples.test.ts` runs every recorded example and fails on any mismatch that `deviations.json` does not list. That file lists only 279, 280 and 657 | none; section 4 checks that the new rules change no recorded example |
| 11 | Changelog names `5~10 and 20~30` and `git@github.com:org/repo.git` | Open | Section 4 |

## Out of scope

- Any other address rule: `www.`, `http(s)`, trailing punctuation, the paste and link panel recognition.
- Linking addresses in the temporary display of a table cell.
- A setting for either new rule.
- Two tildes glued between characters (`a~~b~~c`): they strike, as in GFM.
- The visual fixture `test/visual/fixtures/108-gfm-closed-gaps.md` and its baselines: what they show
  stays true.
- New CFM examples (they would renumber the page) and a CFM 0.2.
- The sanitizer's rules, and the list of the nine tags.

## Evidence

A test that guards a shipped file (CFM page, changelog, skill) reads that file at the head under test,
not a copy. Each behaviour change has a test that fails on `1e4a54f4`, and each changed assertion is
explained in the pull request.

1. **Addresses:** `test/core/render/bareAddresses.test.ts` and `test/core/render/bareUrlAutolink.test.ts`
   cover every row of the table in section 1, the bare `mailto:` and `xmpp:` forms, the resource, and the
   written links. The 100 000-character cases of `a`, `@`, `a@` and `a@1` stay under the bound of
   SwRS-MDOKFSTUDIO-GFM-013.
2. **Comments:** `test/core/comments/inFileAddresses.test.ts`: a comment on the words around
   `react@19.0.0-rc` places its markers as around plain text, and around `ana@example.com` it keeps the
   link whole (unchanged).
3. **Tildes:** `test/core/render/strikethrough.test.ts` covers every row of the table in section 2, on both
   parser paths. `test/build/mystStrikethroughPatch.test.ts` proves the patched rule.
   `test/page/cellInlineMarkdown.test.ts`, a raw copy test (`test/core/mapping/rawCopyTildes.test.ts`) and
   `test/page/modules/toggleStrikethrough.test.ts` cover the other readers and the button.
4. **Removed containers:** for each of the nine tags, inside each element of `DROPPED_WITH_CONTENT` in a raw
   block and inside each element of `BLOCKED_HTML_TABLE_TAGS` in a raw table cell: neither the tag nor its
   text is in the page, and the text after the container is.
5. **Outside a cell:** for each of the nine, `<table><script>T</script><tr><td>a</td></tr></table>`: the
   text `<script>T</script>` is shown before the table, the table keeps its cell, and the page holds no
   such element.
6. **Alignments:** the test of section 3, for `textarea`, `xmp`, `plaintext` and `script`.
7. **Ctrl+E in a cell:** a runtime test opens a table cell editor, selects a word and sends Ctrl+E
   (Cmd+E on macOS). The cell text gets backticks, and the event is stopped and its default is prevented.
   TABLE-012 S3 carries the marker.
8. **CFM:** `test/core/render/cfmSpecExamples.test.ts` passes on the edited page and `0.1.json`. A reader of
   the page finds both new differences in the table, and no sentence that says scripts are removed.
9. **GFM examples:** `test/core/render/gfmSpecExamples.test.ts` passes with `deviations.json` unchanged.
10. **Requirements:** `just requirements-lint` and `just requirements-update` pass; the log entry is
    there.
11. `just preflight` passes, and CI is green on a head that contains `origin/main`. No real-window job is
    needed: nothing changes in the host or in a VS Code key binding.

## Questions for the Chief of Staff

1. **StRS-MDOKFSTUDIO-GFM-003 (approved).** Its option line "a single tilde pair and tildes in code stay
   literal" has been false since CR-635, and this change adds a second exception to it. Changing an
   approved requirement needs the owner's recorded agreement (project guidelines, "Approved
   requirements"). *Recommended:* yes, replace the line with "three or more tildes, a single tilde
   between letters or digits, and tildes in code stay literal", and leave the description and the rest
   unchanged. Without a yes, the coder does not touch GFM-003 and names the stale line in the PR.
2. **To pass on, not blocking:** answer 8's rule also keeps real addresses whose domain starts with a
   digit from becoming links (`ana@163.com`, `x@1password.com`), where GitHub links them. The
   specification follows answer 8 as written. If the owner wants those linked, the rule would need
   another form, and none was asked for. As it stands, no version-number case can be told apart from
   `163.com` by its shape.
