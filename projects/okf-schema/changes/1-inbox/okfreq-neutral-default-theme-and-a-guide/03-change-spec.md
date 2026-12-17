# okfreq: neutral default theme and a guide to embedding the chunks

## Goal

The report's default look has no warm tint. Text is black, links and the focus ring are dark
grey `#333`, path 1 of the map is a dark grey, and every other warm default, such as the map
apart colour, becomes a neutral grey. A host such as Markdown OKF Studio then overrides as few
colour variables as possible, and only variables, never a class rule. The `--okfreq-*` names do
not change. The focus ring reads `--okfreq-focus`, so a host's focus setting applies. A host
also gets a how-to guide in `docs/source/` that teaches the whole embedding. The skill's
`references/embedding.md` covers the same tasks, is shipped, and `SKILL.md` routes to it.
okf-schema's own published report (`--html-site`, `--html-single`) and its Read the Docs view
keep working with the new defaults. This CR is part of 0.20.0.

This replaces the CR-118 decision that kept Studio's ink, link and focus colours as the
defaults (studio-share-Q33).

## Decisions carried from `02-answers.md`

- studio-share-Q33: the default theme is neutral. No warm tint, a host overrides as few
  variables as possible, and the `--okfreq-*` names stay.
- studio-share-Q36, answer B: text is black and links and the focus ring are dark grey `#333`.
  Option A (near-black text, blue `#1d4ed8` links and focus) was rejected. Following Q33, every
  other warm default, such as the map apart colour, becomes neutral too.
- studio-share-Q37, answer B: `--okfreq-p1` (`#a14e32` today) becomes a neutral grey, so no warm
  default is left. It stays clearly distinct from `--okfreq-alt` (`#8c8c8c`, dashed optional
  steps), for example `#555555`, and keeps the contrast the map needs. Option A (keep the
  terracotta as a meaning colour) was rejected.
- studio-share-Q38, answer A: this CR wires the focus ring to `--okfreq-focus` (default
  `#333333`), so a host's focus setting applies, as studio-share-Q35 promised.
- studio-share-Q39, answer A: the apart colour is any neutral grey meeting the constraints
  (R = G = B, at least 4.5:1, distinct from the other greys). `#737373` on the light pages and
  a grey such as `#8f8f8f` in the Read the Docs dark mode are fine.
- Dark apart grey (second spec-writer run): the rule of Q39 wins over its example. `#8f8f8f`
  is too close to the dark optional-step grey `#8e8e8e`, so the coder picks a grey that meets
  every constraint, such as `#a6a6a6`.
- studio-share-Q42, answer A: the focus ring of okf-schema's own site header and footer
  (`site.css`, outside `.okfreq-report`) also becomes `#333333`, so the whole page has one
  ring colour.
- A human how-to guide in `docs/source/` covers the chunks, the manifest, the variables and
  classes, and how a host embeds and overrides. The skill's `references/embedding.md` is
  complete, shipped and routed from `SKILL.md`.
- This CR ships in 0.20.0, before the official release. It is the first of the three CRs of
  batch-02.

## What changes

### 1. Default colours (runtime)

On main `48d40f0` five defaults are still warm. The backgrounds and the other greys are already
neutral and do not change.

| Setting | Today | New default |
|---|---|---|
| `--okfreq-ink` | `#2b2a27` | `#000000` (black, Q36 B) |
| `--okfreq-link` | `#a14e32` | `#333333` (Q36 B) |
| `--okfreq-focus` | `#b05a3c` | `#333333` (Q36 B) |
| `--okfreq-p1` | `#a14e32` | `#555555` (Q37 B): R = G = B, clearly distinct from `--okfreq-alt` `#8c8c8c` and from `--okfreq-area-apart`; at least 4.5:1 on `--okfreq-bg`, `--okfreq-paper` and `--okfreq-code-bg`, because `.rule strong` and `.req-diagram .mono` draw text in it (`#555555`: 7.46, 7.14, 6.66:1) |
| `--okfreq-area-apart` | `#78716c` | `#737373` (Q39 A): R = G = B, at least 4.5:1 on `--okfreq-bg` and `--okfreq-paper` (4.74 and 4.54:1), and `--okfreq-kt` (`#ffffff`) on it reaches 4.5:1; distinct from `--okfreq-alt`, `--okfreq-soft`, `--okfreq-p1` and every `--okfreq-area-N` |

Every copy of these values changes with them, so that none is left anywhere the report is drawn:

- `src/okf_schema/okfreq/html_assets/viewer.css`, the `:where(.okfreq-report)` settings rule
  (line 9): `--okfreq-ink`, `--okfreq-link`, `--okfreq-focus`, `--okfreq-p1` and
  `--okfreq-area-apart`.
- `src/okf_schema/okfreq/html_assets/site.css`: the frame's `:root` `--ink:#2b2a27` becomes
  black, and `body.area-apart{--c:#78716c}` takes the new apart grey.
- `src/okf_schema/okfreq/html_model.py`: `APART_COLOUR = "#78716c"` takes the new apart grey.
  It feeds `scopes[].colour` of the manifest and the home page.
- `src/okf_schema/okfreq/html_single.py`: the one-page report's `:root` `--ink:#2b2a27` becomes
  black.
- `src/okf_schema/okfreq/html_pages.py`: `MERMAID_THEME` `"primaryTextColor":"#2b2a27"` becomes
  black.
- The header comment of `viewer.css` ("White palette, light only") also says the palette is
  neutral, and its sentence "the three path colours and the scenario kinds are the only other
  colours" stays true (path 1 is now grey).
- `src/okf_schema/okfreq/html_metro.py` docstring (line 81) still names `--okfreq-p1`; no change
  unless it quotes a value.

The remaining text colour (`--okfreq-soft` `#595959`), the backgrounds, the other greys, the
fonts, the spacing, the rules and their weights do not change. The `manifest.json`
`format_version` stays **1** and the JSON report stays **3**: default values are outside the
format number, as `okfreq-report-formats.md` already says. No setting, class, id or key is added,
removed or renamed, so `tests/fixtures/okfreq_format_names.json` does not change.

### 2. The focus ring reads `--okfreq-focus` (Q38 A)

Today no rule reads `--okfreq-focus`: `viewer.css` line 98,
`:where(.okfreq-report :focus-visible)`, draws `outline:2px solid var(--okfreq-c)`, the scope
colour. That rule becomes `outline:2px solid var(--okfreq-focus)`, with the same weight and
`outline-offset:2px`. The default ring is then `#333333` on every page, whatever the scope, and a
host that sets `--okfreq-focus` on `.okfreq-report` changes it. The search dialog
(`.okfreq-report.search`) carries the same class, so its controls follow too; its `input` keeps
`outline:0` inside the box as today.

Both reference tables already say that `--okfreq-focus` sets "the focus ring"; after this CR that
is true.

The frame of okf-schema's own site follows (Q42 A). In `site.css`, outside `.okfreq-report`,
two rules draw their ring with the scope colour `var(--c)` today: line 26,
`.top :focus-visible,footer :focus-visible`, and line 44,
`.top:has(.hist:focus-visible) .hist-label`. Both draw `outline:2px solid #333333` instead
(written directly or through a frame variable of `site.css`'s `:root`), with the same weight
and `outline-offset:2px`. The header, the footer, the History label and the report body of an
`--html-site` page then show one ring colour, `#333333`, on every scope. The frame is not a
host setting: `--html-chunks` does not ship `site.css`, so no `--okfreq-*` name is added.

In okf-schema's Read the Docs view, `docs/source/_static/okfreq-report.css` already sets
`--okfreq-focus: var(--color-brand-primary)`, so the ring there becomes Furo's brand colour
instead of the scope colour, in light and dark. No change to that line.

### 3. A host overrides variables only

After the change, a host that wants another look sets `--okfreq-*` settings on `.okfreq-report`
(and on `#search`, which also carries that class) and nothing else. A cream look like Studio's
needs only its palette's variables: bg, paper, soft, line, faint, code-bg, quote-bg and alt
(Studio sets these eight today), plus ink, link and focus now that their defaults are neutral,
and p1 if it wants a coloured path 1. It needs no class rule. A host's dark settings come after
its light (cream) block in the stylesheet, so that the dark condition wins on equal weight. The
guide and the skill reference both teach this order.

### 4. Read the Docs view (okf-schema's own)

`docs/source/_static/okfreq-report.css` already maps ink, link and focus to Furo variables, so
these do not change. Its two dark blocks (`body[data-theme="dark"]` and the
`prefers-color-scheme: dark` / `data-theme="auto"` block) carry two warm values, and both blocks
change the same way:

- `--okfreq-area-apart:#938d89` becomes a neutral grey (R = G = B) of at least 4.5:1 on Furo's
  dark background (`#131416`) and secondary background (`#1a1c1e`), with `--okfreq-kt`
  (`#131416`) on it at 4.5:1 or more, and distinct from that block's `--okfreq-alt`
  (`#8e8e8e`) and the new dark p1. Q39's example `#8f8f8f` is one step from the dark
  `--okfreq-alt` `#8e8e8e`, so it fails "distinct from the other greys"; the constraint wins.
  A lighter grey such as `#a6a6a6` (7.57 and 7.02:1) meets every constraint.
- `--okfreq-p1:#bb806b` becomes a neutral grey (Q37 B) of at least 4.5:1 on both dark
  backgrounds, clearly distinct from the dark `--okfreq-alt` and the dark apart grey, for
  example `#c4c4c4` (10.57 and 9.80:1).

The file's header comment stays accurate (no `!important`, every setting named in the
reference), and the dark comment ("the scope, path and scenario colours are lightened") stays
true.

### 5. Human how-to guide (new)

New page `docs/source/how-to/okfreq-embed-report.md`, titled "Embed the okfreq report in
another site", added to the toctree of `docs/source/how-to/index.md` after
`okfreq-build-requirement-base`. It is a task guide that walks through one embedding from
start to finish and links to `reference/okfreq-report-formats.md` for every full list,
instead of copying the tables:

1. Generate the chunks: `okfreq generate-report <bundle> --html-chunks <folder>`, what the
   folder holds (and does not hold: `mermaid.min.js`, JSON Schema), and that the writer never
   deletes.
2. Read `manifest.json` and check the format number first: the exact stop message
   `okfreq report manifest: format 2 is not supported by this site (supported: 1).`, and what
   an addition, a removal or a rename means for the number.
3. Place the pages: `pages[]`, `body`, `title`, `description`, `breadcrumb`, escaping every
   value except `scopes[].description_html`.
4. Load the assets: `viewer.css`, `search-index.js` and `viewer.js`, in order and as classic
   scripts.
5. Place the History and Search controls (the hooks, the storage key, `/` and
   `data-okfreq-slash="off"`), each optional.
6. Restyle with variables: the default neutral values (ink `#000000`, link and focus
   `#333333`, p1 and apart greys), a worked example that sets only variables (a warm cream
   palette given as an example, with ink, link and focus), which settings a brand usually needs
   (ink, link, focus, the backgrounds), and that `--okfreq-focus` sets the focus ring.
7. Restyle with classes, when variables are not enough: a rule naming a class wins in either
   load order without `!important`. List the class groups, linking to the reference table.
8. Light and dark: dark settings under the host's own condition, placed after the light block,
   on `.okfreq-report` and `#search`. Use okf-schema's own `_static/okfreq-report.css` (Furo) as
   a worked example of following a theme button.
9. Diagrams: draw at build time from `diagram`, or with the host's own Mermaid script.
10. What to verify: the checks list (pages against the manifest, links, History, Search, Play,
    diagrams, focus ring, narrow screen, dark mode, console).

Cross-links to the guide:

- From `docs/source/reference/okfreq-report-formats.md` (embeddable report section),
  `docs/source/reference/requirements-report.md`, the `--html-chunks` entry of
  `docs/source/reference/okfreq-cli.md`, and the `--html-chunks` mention of
  `docs/source/tutorials/okfreq-traceability.md`.
- From `README.md`, in the okfreq routes, if README lists okfreq guides at that point.

### 6. Existing human reference text

- `docs/source/reference/okfreq-report-formats.md`, "Default look" table and paragraph:
  `--okfreq-ink` `#000000`, `--okfreq-link` `#333333`. Add rows for `--okfreq-focus` `#333333`,
  `--okfreq-p1` `#555555` and `--okfreq-area-apart` (new grey). Replace "this is how a site keeps
  its own cream" with wording that says the defaults are neutral (no warm tint) and a host's
  look is set with variables only. Replace the sentence "The text, link, focus, path, scenario
  and scope colours ... are the same as before" (line 389), which is no longer true, with one
  that names what did not change (scenario and scope colours, paths 2 and 3, fonts, spacing).
- `docs/source/reference/okfreq-configuration.md`, "Apart" (line 251): the new apart grey
  replaces `#78716c`.

### 7. Skill reference (standalone, shipped)

`skills/okfreq/references/embedding.md`:

- "Default look and values" (line 266): the new ink, link, focus, p1 and apart values, the
  words "neutral, no warm tint", and that `--okfreq-focus` draws the focus ring.
- "Recipes > Colours" (line 306): one example that sets only variables to get a full warm or
  cream look. It adds no class rule and lists ink, link and focus next to the eight background
  and grey settings. The current example's `--okfreq-p1: #c2410c` line may stay as a host's
  choice.
- "Recipes > Dark mode": put the dark block after the light block, and say why.
- It stays complete for the guide's ten tasks (section 5) without the documentation site. It
  is already shipped and routed from `SKILL.md`. That route (the "Embed the report" row of
  the Progressive references table) stays, and `tests/test_skill_resources.py` keeps
  checking that the file is shipped.

`skills/okfreq/SKILL.md`: the route row stays. Its wording may add "default neutral look" to
what the reference covers.

### 8. Requirements (`requirements/`)

Follow `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md` and
`requirements/guidelines/project.guidelines.md`. Keep every identity.

- `SwRS-OKFSCHEMA-OKFREQ-016` scenario S13: add that the default text colour is black, links and
  the focus setting `#333333`, path 1 a dark neutral grey distinct from the optional-step grey,
  the apart colour a neutral grey, that the focus ring is drawn with `--okfreq-focus`, that the
  `--html-site` frame's header, footer and History rings are `#333333` too, and that
  no warm value of the earlier defaults is left (`#2b2a27`, `#a14e32`, `#b05a3c`, `#78716c`) in
  the stylesheet, the frame, the diagram theme or the one-page report.
- `SwRS-OKFSCHEMA-OKFREQ-017` scenario S2: the new apart grey replaces `#78716c`.
- `SwRS-OKFSCHEMA-OKFREQ-019`: add `docs/source/how-to/okfreq-embed-report.md` to
  `documentation_files`. If its S1 wording says what a host must override, state that
  variables alone are enough for a full look and that `--okfreq-focus` sets the ring.
- Run `okfreq lint requirements` to refresh the owned fields and the navigation. Append an
  entry to `requirements/tiers/log.md` for the neutral defaults (Q33, Q36, Q37, Q39), the focus
  wiring (Q38) and the guide.

### 9. Tests

In `tests/test_okfreq_html_report.py`:

- Extend the "no cream left" check
  (`test_no_cream_value_is_left_in_the_stylesheet_the_frame_the_diagram_theme_or_the_single_page`,
  line 1935) to the warm values `2b2a27`, `a14e32`, `b05a3c`, `78716c`, `938d89` and `bb806b`.
  The check reads the shipped `viewer.css` and `site.css`, the written site, `MERMAID_THEME` and
  the one page. Add the shipped `docs/source/_static/okfreq-report.css` to the places checked.
- `test_the_page_is_white_and_stays_white_in_a_dark_system` (line 1961): assert `ink`
  `#000000`, `link` and `focus` `#333333`, and that `p1` and `area-apart` are greys with
  R = G = B.
- New test: ink, link, focus, p1 and area-apart are neutral (R = G = B) in the shipped
  `viewer.css`. The apart grey reaches 4.5:1 on `bg` and `paper`, `kt` reaches 4.5:1 on it, and
  it differs from `alt`, `soft`, `p1` and every `area-N`. `p1` reaches 4.5:1 on `bg`, `paper`
  and `code-bg` and differs from `alt` and `area-apart`.
- New test: the `:focus-visible` rule of the shipped `viewer.css` draws its outline with
  `var(--okfreq-focus)` and no other rule draws a focus outline with `var(--okfreq-c)`.
- New test: in the shipped `site.css`, the `.top :focus-visible,footer :focus-visible` rule
  and the `.hist-label` focus rule draw their outline in `#333333` (directly or through the
  frame variable they read), and no outline in `site.css` reads `var(--c)`.
- New test: in the shipped `docs/source/_static/okfreq-report.css`, both dark blocks set
  `--okfreq-area-apart` and `--okfreq-p1` to greys with R = G = B, each at least 4.5:1 on
  `#131416` and `#1a1c1e`, different from each other and from that block's `--okfreq-alt`; and
  the two dark blocks give the same values.
- `test_every_text_colour_reaches_4_5_to_1_on_the_three_surfaces` (line 1997) keeps passing
  with the new values.
- The three `#78716c` assertions (lines 1280, 1777, 1798) take the new apart grey through
  `APART_COLOUR`, not a second literal.

In `tests/test_okfreq_html_stylesheet.py` or a new test file:

- The default values that the human reference (`okfreq-report-formats.md`), the skill reference
  (`embedding.md`) and the new guide name (`` `--okfreq-x` `` followed by a `` `#hex` ``) equal
  the values of the shipped `viewer.css` at the head under test, read from the file and not
  from a copy.
- The guide `docs/source/how-to/okfreq-embed-report.md` exists, is listed in the how-to
  toctree, links to `../reference/okfreq-report-formats.md`, and gives the exact format-check
  message.

Mark the new and changed tests `@tests_req` against the scenarios above (016#S13, 017#S2,
019#S5 for the documentation agreement).

### 10. Examples, changelog, feature map

- `examples/okfreq-examples`: no checked-in file holds a warm value today (checked on
  `48d40f0`). Run `just refresh-okfreq-examples` and commit any regenerated output.
  `tests/test_okfreq_embeddable_example.py` keeps the checked-in manifest equal to the command.
- `CHANGELOG.md`, Unreleased: one line saying that the default report look is neutral (black
  text, `#333` links and focus, grey path 1, neutral apart grey) and that a host relying on the
  old warm defaults sets them as variables; one line saying that the focus ring now follows
  `--okfreq-focus` instead of the scope colour; one line for the new how-to guide.
- `docs/source/explanation/project-feature-coverage.md`, "Report pages another site can embed
  and restyle" row: add the how-to guide path.

## Out of scope

- The contract changes of `okfreq-close-the-gaps-studio-found-in-it` and the Mermaid-as-SVG
  diagrams of `okfreq-draw-mermaid-diagrams-as-svg-with`. Each documents its own additions in
  this guide afterwards.
- Studio's own stylesheet: it lives in Studio's repository.
- A dark mode for `--html-site` or `--html-single` (both stay light only), and an option to
  pick a look.
- The scope palette `--okfreq-area-1` to `-16`, the path colours `--okfreq-p2`, `-p3`, the
  scenario kinds (`nom`, `bnd`, `ref`), `--okfreq-missing` and `html_single.py`'s `--ok` / `--no`.
  These are colours that carry meaning, not the theme's tint.
- Any format number change, and any rename of a `--okfreq-*` setting.
- The release itself (version bump, release notes file): the release CR of batch-02 does it.

## Evidence

1. `just preflight` passes at the head under test (style-check, lint, requirements lint,
   release notes check, typecheck, test), and its generated diffs are reviewed and committed.
2. The tests of section 9 pass. Each reads the shipped files (`viewer.css`, `site.css`,
   `okfreq-report.css`, the Markdown pages) at the head under test.
3. `git grep -n -i -e 2b2a27 -e a14e32 -e b05a3c -e 78716c -e 938d89 -e bb806b` at the head
   finds nothing outside `CHANGELOG.md`, `requirements/tiers/log.md` and lines that name these
   as the *old* values.
4. `just docs` builds without warnings. The new page shows in the How-To index, and its links
   to the reference page resolve.
5. Screenshots at the head, with no username or home folder visible, compared with the same
   pages on `48d40f0`:
   - `just requirements-report`: the `--html-site` home page and one use case page with a map.
     Text is black, links are dark grey, path 1 and the bold rule words are dark grey and
     distinct from the dashed optional steps. Nothing else moves.
   - Keyboard focus (Tab) on a scope-coloured page: on a link in the report body, on a header
     link, on the History control and on a footer link, the ring is `#333` every time, not the
     scope colour.
   - The Read the Docs view (local `just docs`) of the report, light and dark. Ink, link and
     focus follow Furo; in dark, path 1 and the apart grey are neutral and distinct from the
     optional steps.
   - A scratch host page, outside the repository, that loads the chunks' `viewer.css` and
     sets only the cream recipe variables from the guide, including `--okfreq-focus`. It shows
     the cream look and the host's focus colour with no class rule.
6. The installed skill check (`tests/test_skill_resources.py`) passes: `references/embedding.md`
   is shipped and `SKILL.md` routes to it.
7. Change summary: the six surfaces (runtime, human docs, standalone skill, scaffold guidance,
   requirements, examples, plus tests/packaging), with the reason for each one not affected.
   Scaffold guidance in `src/okf_schema/data/` holds no report colour.

## Questions for the Chief of Staff

None. The two questions of the second run are answered in `02-answers.md` (Q42 A, and the
dark apart grey under the rule of Q39). Both are folded into sections 2, 4, 8 and 9 and the
evidence.
