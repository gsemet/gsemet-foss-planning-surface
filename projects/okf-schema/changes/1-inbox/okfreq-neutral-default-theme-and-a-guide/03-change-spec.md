# okfreq: neutral default theme and a guide to embedding the chunks

## Goal

The report's default look has no warm tint. Text is black, links and the focus ring are dark
grey `#333`, and every other warm default, such as the map apart colour, becomes neutral. A host
such as Markdown OKF Studio then overrides as few colour variables as possible, and only variables,
never a class rule. The `--okfreq-*` names do not change. A host also gets a how-to guide in
`docs/source/` that teaches the whole embedding. The skill's `references/embedding.md` covers the
same tasks, is shipped, and `SKILL.md` routes to it. okf-schema's own published report
(`--html-site`, `--html-single`) and its Read the Docs view keep working with the new defaults.
This CR is part of 0.20.0.

This replaces the CR-118 decision that kept Studio's ink, link and focus colours as the
defaults (studio-share-Q33).

## Decisions carried from `02-answers.md`

- studio-share-Q33: the default theme is neutral. No warm tint, a host overrides as few
  variables as possible, and the `--okfreq-*` names stay.
- studio-share-Q36, answer B: text is black and links and the focus ring are dark grey `#333`.
  Option A (near-black text, blue `#1d4ed8` links and focus) was rejected.
- Following Q33, every other warm default, such as the map apart colour, becomes neutral too.
- A human how-to guide in `docs/source/` covers the chunks, the manifest, the variables and
  classes, and how a host embeds and overrides. The skill's `references/embedding.md` is
  complete, shipped and routed from `SKILL.md`.
- This CR ships in 0.20.0, before the official release. It is the first of the three CRs of
  batch-02.

## What changes

### 1. Default colours (runtime)

On main `48d40f0` four defaults are still warm. The backgrounds and greys are already neutral
and do not change.

| Setting | Today | New default |
|---|---|---|
| `--okfreq-ink` | `#2b2a27` | `#000000` (black, Q36 B) |
| `--okfreq-link` | `#a14e32` | `#333333` (Q36 B) |
| `--okfreq-focus` | `#b05a3c` | `#333333` (Q36 B) |
| `--okfreq-area-apart` | `#78716c` | a neutral grey: R = G = B, at least 4.5:1 on `--okfreq-bg` and `--okfreq-paper`, different from `--okfreq-alt`, `--okfreq-soft` and every `--okfreq-area-N`. `#737373` meets this (4.74:1 on `#ffffff`, 4.54:1 on `#fafafa`) |

Every copy of these values changes with them, so that none is left anywhere the report is drawn:

- `src/okf_schema/okfreq/html_assets/viewer.css`, the `:where(.okfreq-report)` settings rule
  (line 9): `--okfreq-ink`, `--okfreq-link`, `--okfreq-focus` and `--okfreq-area-apart`.
- `src/okf_schema/okfreq/html_assets/site.css`: the frame's `:root` `--ink:#2b2a27` becomes
  black, and `body.area-apart{--c:#78716c}` takes the new apart grey.
- `src/okf_schema/okfreq/html_model.py`: `APART_COLOUR = "#78716c"` takes the new apart grey.
  It feeds `scopes[].colour` of the manifest and the home page test in `html_pages.py` (line 129).
- `src/okf_schema/okfreq/html_single.py`: the one-page report's `:root` `--ink:#2b2a27` becomes
  black.
- `src/okf_schema/okfreq/html_pages.py`: `MERMAID_THEME` `"primaryTextColor":"#2b2a27"` becomes
  black.
- The header comment of `viewer.css` ("White palette, light only") also says the palette is
  neutral.

The remaining text colours (`--okfreq-soft` `#595959`), the backgrounds, the greys, the
fonts, the spacing, the rules and their weights do not change. The `manifest.json`
`format_version` stays **1** and the JSON report stays **3**: default values are outside the
format number, as `okfreq-report-formats.md` already says. No setting, class, id or key is added,
removed or renamed, so `tests/fixtures/okfreq_format_names.json` does not change.

Q1 and Q2 below ask about two related points: path 1's colour, which is the old link
terracotta, and the focus setting that no rule reads. Until they are answered, this
specification changes neither.

### 2. A host overrides variables only

After the change, a host that wants another look sets `--okfreq-*` settings on `.okfreq-report`
(and on `#search`, which also carries that class) and nothing else. A cream look like Studio's
needs only its palette's variables: bg, paper, soft, line, faint, code-bg, quote-bg and alt
(Studio sets these eight today), plus ink, link and focus now that their defaults are neutral.
It needs no class rule. A host's dark settings come after its light (cream) block in the
stylesheet, so that the dark condition wins on equal weight. The guide and the skill reference
both teach this order.

### 3. Read the Docs view (okf-schema's own)

`docs/source/_static/okfreq-report.css` already maps ink, link and focus to Furo variables, so
these do not change. Its two dark blocks (`body[data-theme="dark"]` and the
`prefers-color-scheme: dark` / `data-theme="auto"` block) set `--okfreq-area-apart:#938d89`,
a warm lightened version of the old apart colour. Both take a neutral grey (R = G = B) that
reaches 4.5:1 on Furo's dark background. The file's header comment stays accurate (no
`!important`, every setting named in the reference).

### 4. Human how-to guide (new)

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
6. Restyle with variables: the default neutral values, a worked example that sets only
   variables (a warm cream palette given as an example), and which settings a brand usually
   needs (ink, link, focus, the backgrounds).
7. Restyle with classes, when variables are not enough: a rule naming a class wins in either
   load order without `!important`. List the class groups, linking to the reference table.
8. Light and dark: dark settings under the host's own condition, placed after the light block,
   on `.okfreq-report` and `#search`. Use okf-schema's own `_static/okfreq-report.css` (Furo) as
   a worked example of following a theme button.
9. Diagrams: draw at build time from `diagram`, or with the host's own Mermaid script.
10. What to verify: the checks list (pages against the manifest, links, History, Search, Play,
    diagrams, narrow screen, dark mode, console).

Cross-links to the guide:

- From `docs/source/reference/okfreq-report-formats.md` (embeddable report section),
  `docs/source/reference/requirements-report.md`, the `--html-chunks` entry of
  `docs/source/reference/okfreq-cli.md`, and the `--html-chunks` mention of
  `docs/source/tutorials/okfreq-traceability.md`.
- From `README.md`, in the okfreq routes, if README lists okfreq guides at that point.

### 5. Existing human reference text

- `docs/source/reference/okfreq-report-formats.md`, "Default look" table and paragraph:
  `--okfreq-ink` `#000000`, `--okfreq-link` `#333333`. Add rows for `--okfreq-focus` `#333333` and
  `--okfreq-area-apart` (new grey). Replace "this is how a site keeps its own cream" with
  wording that says the defaults are neutral (no warm tint) and a host's look is set with
  variables only. Remove the sentence "The text, link, focus ... are the same as before", which
  is no longer true.
- `docs/source/reference/okfreq-configuration.md`, "Apart" (line 251): the new apart grey
  replaces `#78716c`.

### 6. Skill reference (standalone, shipped)

`skills/okfreq/references/embedding.md`:

- "Default look and values" (line 266): the new ink, link, focus and apart values, and the words
  "neutral, no warm tint".
- "Recipes > Colours": one example that sets only variables to get a full warm or cream
  look. It adds no class rule and lists ink, link and focus next to the eight background and
  grey settings.
- "Recipes > Dark mode": put the dark block after the light block, and say why.
- It stays complete for the guide's ten tasks (section 4) without the documentation site. It
  is already shipped and routed from `SKILL.md`. That route (the "Embed the report" row of
  the Progressive references table) stays, and `tests/test_skill_resources.py` keeps
  checking that the file is shipped.

`skills/okfreq/SKILL.md`: the route row stays. Its wording may add "default neutral look" to
what the reference covers.

### 7. Requirements (`requirements/`)

Follow `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md` and
`requirements/guidelines/project.guidelines.md`. Keep every identity.

- `SwRS-OKFSCHEMA-OKFREQ-016` scenario S13: add that the default text colour is black, links and
  the focus setting `#333333`, the apart colour a neutral grey, and that no warm value of the
  earlier defaults is left (`#2b2a27`, `#a14e32` as the link and focus colour, `#b05a3c`,
  `#78716c`) in the stylesheet, the frame, the diagram theme or the one-page report.
- `SwRS-OKFSCHEMA-OKFREQ-017` scenario S2: the new apart grey replaces `#78716c`.
- `SwRS-OKFSCHEMA-OKFREQ-019`: add `docs/source/how-to/okfreq-embed-report.md` to
  `documentation_files`. If its S1 wording says what a host must override, state that
  variables alone are enough for a full look.
- Run `okfreq lint requirements` to refresh the owned fields and the navigation. Append an
  entry to `requirements/tiers/log.md` for the neutral defaults (Q33, Q36) and the guide.

### 8. Tests

In `tests/test_okfreq_html_report.py`:

- Extend the "no cream left" check
  (`test_no_cream_value_is_left_in_the_stylesheet_the_frame_the_diagram_theme_or_the_single_page`)
  to the warm values `2b2a27`, `b05a3c` and `78716c`, plus `a14e32` if Q1 makes path 1 neutral
  (otherwise check that `--okfreq-link` and `--okfreq-focus` are not `#a14e32`). The check
  reads the shipped `viewer.css` and `site.css`, the written site, `MERMAID_THEME` and the one
  page. Add the shipped `docs/source/_static/okfreq-report.css` to the places checked.
- `test_the_page_is_white_and_stays_white_in_a_dark_system`: assert `ink` `#000000`, `link`
  and `focus` `#333333`, and that `area-apart` is a grey with R = G = B.
- New test: ink, link, focus and area-apart are neutral (R = G = B) in the shipped
  `viewer.css`. The apart grey reaches 4.5:1 on `bg` and `paper` and differs from `alt`,
  `soft` and every `area-N`.
- `test_every_text_colour_reaches_4_5_to_1_on_the_three_surfaces` keeps passing with the new
  values.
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

### 9. Examples, changelog, feature map

- `examples/okfreq-examples`: no checked-in file holds a warm value today (checked on
  `48d40f0`). Run `just refresh-okfreq-examples` and commit any regenerated output.
  `tests/test_okfreq_embeddable_example.py` keeps the checked-in manifest equal to the command.
- `CHANGELOG.md`, Unreleased: one line saying that the default report look is neutral
  (black text, `#333` links and focus, neutral apart grey) and that a host relying on the old
  warm defaults sets them as variables. Add one line for the new how-to guide.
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
  These are colours that carry meaning, not the theme's tint. `--okfreq-p1` waits for Q1.
- Any format number change, and any rename of a `--okfreq-*` setting.
- The release itself (version bump, release notes file): the release CR of batch-02 does it.

## Evidence

1. `just preflight` passes at the head under test (style-check, lint, requirements lint,
   release notes check, typecheck, test), and its generated diffs are reviewed and committed.
2. The tests of section 8 pass. Each reads the shipped files (`viewer.css`, `site.css`,
   `okfreq-report.css`, the Markdown pages) at the head under test.
3. `git grep -n -i -e 2b2a27 -e b05a3c -e 78716c -e 938d89` at the head finds nothing outside
   `CHANGELOG.md`, `requirements/tiers/log.md` and lines that name these as the *old* values.
   `git grep -n -i a14e32` finds only `--okfreq-p1` (unless Q1 changes it).
4. `just docs` builds without warnings. The new page shows in the How-To index, and its links
   to the reference page resolve.
5. Screenshots at the head, light only, with no username or home folder visible, compared with
   the same pages on `48d40f0`:
   - `just requirements-report`: the `--html-site` home page and one use case page. Text is
     black and links are dark grey. Nothing else moves.
   - The Read the Docs view (local `just docs`) of the report, light and dark. Ink, link and
     focus follow Furo as before, and the apart grey is neutral in dark.
   - A scratch host page, outside the repository, that loads the chunks' `viewer.css` and
     sets only the cream recipe variables from the guide. It shows the cream look with no
     class rule.
6. The installed skill check (`tests/test_skill_resources.py`) passes: `references/embedding.md`
   is shipped and `SKILL.md` routes to it.
7. Change summary: the six surfaces (runtime, human docs, standalone skill, scaffold guidance,
   requirements, examples, plus tests/packaging), with the reason for each one not affected.
   Scaffold guidance in `src/okf_schema/data/` holds no report colour.

## Questions for the Chief of Staff

- Q1. `--okfreq-p1` (path 1 of the map) is `#a14e32`, the same terracotta as the old link
  colour. Is it a "warm default" that Q33 makes neutral, or a meaning colour like `p2`, `p3`
  and the scope palette, which stays? A grey path 1 would be close to `--okfreq-alt`
  (`#8c8c8c`, the optional steps). As written, it stays.
- Q2. No rule of `viewer.css` reads `--okfreq-focus`: the focus ring is drawn with the scope
  colour (`outline:2px solid var(--okfreq-c)`), yet both references say the setting sets
  "the focus ring". Should this CR wire the ring to `--okfreq-focus` (the default ring
  becomes `#333` grey instead of the scope colour, and Studio's focus setting starts to
  apply), or only change the default value and leave the wiring to
  `okfreq-close-the-gaps-studio-found-in-it`? As written, only the value changes.
- Q3. Is `#737373` acceptable as the neutral apart grey (Read the Docs dark: a neutral grey of
  4.5:1 on Furo's dark background, such as `#8f8f8f`)? The specification only requires the
  constraint, so the coder can pick another value that meets it.
