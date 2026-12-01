# CR-525: does the PlantUML engine mark its error picture in its SVG?

## Verdict: none

No candidate passes R2 to R6 with R1 holding for any of the specification's four kinds: banner,
unsupported, JSON/YAML and EBNF. This record counts JSON and YAML apart, so it speaks of five.

For each of the five, the SVG of one drawn diagram (a "twin") equals the SVG of a reference
failure (`base_<kind>`), in the light and the dark mode, in everything outside the `plantuml-src`
processing instruction and the text of `<text>`:

| kind | drawn twin | what differs from `base_<kind>` | elements | does a drawing of C-drawn carry every mark that all failures of the kind share? |
| --- | --- | --- | --- | --- |
| banner | `twin_banner` (mind map) | the instruction and the text of `<text>` | 11 / 11 | none does |
| unsupported | `twin_unsupported` (boxless mind map node) | the instruction and the text of `<text>` | 18 / 18 | none does |
| JSON | `twin_json` (creole) | the instruction only | 4 / 4 | yes: `k149_function_twice_json` |
| YAML | `twin_yaml` (creole) | the instruction only | 4 / 4 | yes: `k149_function_twice_yaml` |
| EBNF | `twin_ebnf` (creole) | the instruction only | 4 / 4 | yes: `chtdrawn_00` |

The argument. A signal may not read the text of `<text>` (the specification), and may not decide
from the content of the instruction, which, where it is not empty, is text taken from the source
(R3, R6). A signal of a
kind must hold on every failure of the kind (R1), so on `base_<kind>` (for JSON/YAML, on
`base_json` and on `base_yaml`). Whatever else it reads there, the twin has too, so it also holds
on a drawn diagram, and fails R3. This covers single marks, sets of marks and absences alike.
"signal" and "partial" are both excluded.

The twins are not cases of C-drawn. The last column of the table says what C-drawn alone does
with the marks that all failures of a kind share (R2). The mark-by-mark examination below agrees:
of 1935 kind and mark pairs, none is left unrefuted.

## What was read

- Engine: `@plantuml/core` **1.2026.9**, `node_modules/@plantuml/core/plantuml.js`, 3 359 666
  bytes, sha256 `21c049ce47d087eff61ae0836f9c62a2b0c0d2528a5f16c2247057544228fae7`.
- Commit of the worktree: **`e9223d00f41b53b715ccad61ad6372981fde107f`**, the head that was read
  of CR-524's branch `chantier/batch-11/cr-524-correct-swrs-diag-032-after-cr-521-s-mer`:
  `011f0f5e` of `main` plus two files of `requirements/`. During this CR, CR-524 (PR #559)
  merged as `860e9424` on `main`, with a tree identical to that of `e9223d00`.
- DIAG-032's S8 rows and Known issues were read from this commit
  (`requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-032.md`, lines 120 to 150).

## Run it again

On a worktree of the commit above, after `just dev`, from the worktree root. `<CR>` is this CR's
folder.

```bash
bash "<CR>/work/coder/probe/run.sh"
```

It type checks and bundles the probe into the git-ignored `out/cr525/`, runs it twice
(`out/cr525/results`, `out/cr525/results-b`; each run draws the corpus twice), and compares eleven
result files with each other and with `work/coder/out/`. Expected:

- `type check of the probe: exit 0`;
- two lines `probe into out/cr525/<folder>: exit 0 (cases 1421; renders per run 2842; differ between
  runs 84; export pictures differing 0; mismatches 14)`, with `results` and `results-b` as
  `<folder>`;
- `both invocations: same <file>` and `against the record: same <file>` for `results.json`,
  `analysis.json`, `summary.txt`, `counts.json`, `coverage.json`, `mismatches.txt`, `twins.txt`,
  `outside.json`, `repeat-and-export.json`, `candidates.tsv`, `pictures.jsonl.gz`;
- the candidate totals per kind and verdict, with no `NOT REFUTED` line;
- no line from `git status --porcelain`.

More sources (format as in `work/coder/probe/extra-example.json`; `group` is `fail` or `drawn`,
`kind` is one of `banner`, `unsupported`, `json`, `yaml`, `ebnf` for a failure):

```bash
bash "<CR>/work/coder/probe/run.sh" --extra "<absolute path of the file.json>"
```

Their case ids are `extra_<id>`. Read `out/cr525/results/results.json`,
`renders["extra_<id>@light"]` and `@dark` (`state` is the page's answer, `truth` is what the engine
drew), the first run's pictures in `out/cr525/results/pictures.jsonl.gz`, and
`out/cr525/results/candidates.tsv`. With `--extra` there is no comparison with the record.

The `@start` kinds, and what each of their draws showed outside the SVG:

```bash
A="<CR>/work/coder/analysis"
python -I -B "$A/start-kinds.py" sources out/cr525/kinds.json
node "$A/explore.mjs" out/cr525/kinds.json out/cr525/kinds
python -I -B "$A/start-kinds.py" summary out/cr525/kinds out/cr525/start-kinds.txt
cmp out/cr525/start-kinds.txt "<CR>/work/coder/out/start-kinds.txt"
cmp out/cr525/kinds/outside.json "<CR>/work/coder/out/start-kinds-outside.json"
```

To check this record against `work/coder/out/`, the probe's scripts, the engine and the worktree
(its pinned statements; last line `failed checks 0`):

```bash
python -I -B "<CR>/work/coder/analysis/check-record.py"
```

Files under `work/coder/`:

| path | content |
| --- | --- |
| `probe/corpus.ts` | the sources of the corpus and their tags |
| `probe/probe.ts`, `probe/run.sh` | the probe and its wrapper |
| `out/results.json` | each case (id, group, tags, source lines) and each render (page state, what the engine drew, SHA-256 of the SVG) |
| `out/pictures.jsonl.gz` | the 2842 SVG strings of the first run, one JSON line per `<case>@<mode>` |
| `out/candidates.tsv` | the candidate marks per kind, with the criterion each fails and a case |
| `out/analysis.json`, `out/summary.txt` | the analysis behind the table |
| `out/coverage.json`, `out/counts.json` | tags to case ids; counts |
| `out/mismatches.txt`, `out/twins.txt`, `out/outside.json`, `out/repeat-and-export.json` | the reports used below |
| `out/svg/` | sample pictures: the references and twins, and both runs of two renders that differ between runs |
| `out/start-kinds.txt`, `out/start-kinds-outside.json` | the start kinds run: the answer to each source; what each draw showed outside the SVG |
| `analysis/start-kinds.py`, `analysis/explore.mjs` | the sources and the drawing of the start kinds run |
| `analysis/bundle.py` | reads the minified engine without printing it whole |

## Method

- The probe draws the sources in the real preview page, through `openPreviewPage` of
  `test/page/chartPage.ts` in headless Chromium, as `test/page/plantumlErrorPicture.test.ts` does.
  It reads each SVG from the `data:` URL of the figure's image, which the page builds from the
  string the engine passed to `onSuccess`, whatever the page's state.
- Each source runs in the light and the dark mode. In each invocation the corpus is drawn twice,
  the second time with the cases and the modes in reverse order (the 18 include cases keep their
  order). For each batch the HTML export is built and its SVGs compared with the preview's; the
  include cases are not.
- The SVGs of the first run are parsed. Marks read: element names; parent and child pairs;
  attribute names and values, on the root and on the other elements; style declarations; attribute
  sets; comments, processing instruction targets and CDATA sections, with their parent; text
  outside `<text>` (that of `<title>` for example), with its parent; the content of `<defs>`;
  childless elements; first and last child; runs of two and three children; child and element
  counts; group depth.
- Not read as marks: the text of `<text>` (the specification) and the content of the
  `plantuml-src` instruction (see R6). Attribute order and other details of how the string is
  written are not marks of their own; the twins of the verdict are compared as whole strings.
- A candidate of a kind is a mark that some failure of the kind carries. It fails R1 if a failure
  of the kind lacks it, R2 if a drawing of C-drawn carries it, R3 if a twin or an R3 source
  carries it.
- The words a picture writes are used to check that each case of C-fail and C-drawn drew what its
  set expects (an error picture, or a drawing; the drawing of a source that writes the JSON, YAML
  or EBNF message may hold that message), and to give their kind to the 97 failures taken from the
  repository.

## Corpus

1421 cases, 2842 renders per run. Counts are per mode; light and dark have the same counts.

| set | cases per mode |
| --- | --- |
| C-fail | **641**: banner 110, unsupported 138, JSON 159, YAML 102, EBNF 132 |
| C-drawn | **752**, by start word: uml 306 (3 of them `uml5`), ebnf 163 (3 `ebnf2`), json 120 (3 `json5`), yaml 104, salt 11 (3 `salt5`), creole 10, mindmap 10, wbs 8, yamlx 3; chart, gantt, nwdiag, packetdiag, project, regex 1 each; 11 `explain<word>` forms 1 each |
| twins | 5 |
| R3 sources | 23, one of them the control of the pragma case |

JSON and YAML together are one kind of the specification (JSON/YAML: 261 failed cases per mode).

In both modes of the first run, each case of C-fail was answered with an error picture of its
kind, and each case of C-drawn with a drawing.

**Sources taken from the repository.** The fixture
`test/page/modules/plantuml-fixtures/syntax-error-pictures.json`: 77 entries (`fix_00` to
`fix_76`; 49 failed, 28 drawn). `test/page/plantumlErrorPicture.test.ts`: 48 failed
(`chtfail_00` to `chtfail_47`) and 26 drawn (`chtdrawn_00` to `chtdrawn_25`).

### Themes

The 44 bundled themes: `_none_`, amiga, aws-orange, black-knight, bluegray, blueprint,
carbon-gray, cerulean, cerulean-outline, cloudscape-design, crt-amber, crt-green, cyborg,
cyborg-outline, hacker, lightgray, mars, materia, materia-outline, metal, mimeograph, minty, mono,
plain, reddress-darkblue, reddress-darkgreen, reddress-darkorange, reddress-darkred,
reddress-lightblue, reddress-lightgreen, reddress-lightorange, reddress-lightred, sandstone,
silver, sketchy, sketchy-outline, spacelab, spacelab-white, sunlust, superhero, superhero-outline,
toy, united, vibrant.

| per theme and per mode | banner failed | unsupported failed | JSON failed | YAML failed | EBNF failed | drawn |
| --- | --- | --- | --- | --- | --- | --- |
| each of 43 themes | 1 | 2 | 1 | 1 | 1 | 10 (`@startuml`, JSON, YAML, EBNF, empty `@startuml`, five that write a message) |
| `_none_` | 2 (with the empty `@startuml`) | 2 | 1 | 1 | 1 | 9 |

Ids: `theme_<theme>_fail_<kind>`, `theme_<theme>_inside_unsupported`,
`theme_<theme>_drawn_{uml,json,yaml,ebnf}` (they write no message), `theme_<theme>_writes_<kind>`
(they write the message of the kind), `theme_<theme>_empty`.

Where `!theme` stands, and what it changed:

- `theme_<theme>_fail_<kind>` puts `!theme <theme>` after the `@start` line for banner, JSON, YAML
  and EBNF, and before `@startmath` for unsupported. `theme_<theme>_inside_unsupported` puts it
  after `@startmath`.
- The 94 unsupported failures of the corpus whose source holds `!theme` (those two forms,
  `chtfail_32`, `fix_50`,
  `s8_unsupported_{before_theme,blueprint,sketchy_shapes,title_header_legend_blueprint}`) each
  give, in both modes, the SVG of `base_unsupported` of the same mode but for the `plantuml-src`
  instruction. No unsupported source tried shows a theme acting on that picture.
- For the other kinds, `theme_<theme>_fail_<kind>` differs from `base_<kind>` outside the
  instruction and the text of `<text>`, in each mode, under 43 themes for banner (all but
  `_none_`), 6 for JSON and 6 for YAML (amiga, blueprint, crt-amber, crt-green, mimeograph,
  sunlust), and 38 for EBNF (all but `_none_`, reddress-lightblue, reddress-lightgreen,
  reddress-lightorange, reddress-lightred, vibrant).

R1 is computed over the C-fail cases of a kind, the themed ones among them.

### S8 rows of DIAG-032

`<kind>` is each of banner, unsupported, json, yaml, ebnf.

| S8 row (file line) | case ids |
| --- | --- |
| 123, banner, drawn plain or by hand | `base_banner`, `s1_{class_body,empty,sketchy_outline,option_handwritten,skinparam_handwritten}`, `s1_explain_regex` |
| 124, unsupported kind | `base_unsupported` (`@startmath`), `s2_{board,bpm,chen,chronology,crash,def,dot,files,flow,git,gitgraph,hcl,latex,sprites,wire}`, `s2_explain_math` |
| 125, JSON or YAML that does not parse | `base_json`, `base_yaml`, `s3_{json5,jsonc,yaml5,yamlc}` |
| 126, EBNF rule that cannot be read | `base_ebnf`, `s4_{ebnf2,ebnfx}` |
| 127, characters before `@start` | `s5_char_U0001` to `s5_char_U0020` (U+000A and U+000D end a line), `s5_char_U00A0`, `s5_chars_mixed` |
| 127, inside a comment of several lines | `s5_comment_{json,yaml,ebnf}` |
| 127, start words in any case and glued, with or without `@end` | `s5_word_{JSON5,json_x,jsonyaml,EBNF123}_{end,noend}` |
| 127, what begins no start line | `s5_neg_{backslash,upper,space}`, `s5_neg_{U200B,U0085,U0000}_{start,comment}`, `s5_neg_{U2003,U3000,UFEFF,U202F}_comment` |
| 128, trimmed by the page | `s6_{U2003,U3000,UFEFF,U202F}_{json_valid,uml_valid}` (drawn), `s6_{U2003,U3000,UFEFF,U202F}_{json,yaml,ebnf,json_spaces}` (failed) |
| 129, U+0000 in a `.puml` file | `s7_puml_{start,comment}` |
| 130, more than the message | `s8_<kind>_{title,blueprint,style_background,skinparam_background,sketchy_shapes,header,legend,title_header_legend_blueprint}` |
| 130, what comes before the start line | `s8_<kind>_before_{comment,block_comment,theme,option,variable,skinparam,front_matter,blank,comment_blank}` |
| 130, light, dark, any theme | the cases run in both modes; `theme_<theme>_fail_<kind>`, `theme_<theme>_inside_unsupported` |
| 131, the message in a drawn title or a comment | `s9_{banner,json,yaml,ebnf}_title`, `s9_<kind>_comment`, `s9_<kind>_comment_before`, `k148c_empty_none_theme_comment`. `s9_unsupported_title` gives, in both modes, the picture of `base_unsupported` but for the instruction (its title is not drawn), and counts as drawn (Known issue b) |
| 132, drawn diagram writing a message | `r_<place>_<kind>` for json_value, yaml_value, title, json_title, note, message, salt, creole, mindmap_root, wbs_root, mainframe, header, footer, legend, caption, comment, terminal, special, ebnf_comment; `r_hand_{sketchy_outline,option_handwritten,skinparam_handwritten}_<kind>`, `r_hand_ebnf_{sketchy_outline,option_handwritten,skinparam_handwritten}_<kind>`; `r_style_<kind>`, `r_style_ebnf_<kind>`, `fix_15`, `fix_16`; `theme_<theme>_writes_<kind>` |
| 133, message in another kind | `r_other_{uml_json,yaml_json,json_yaml,uml_ebnf,json_ebnf}` |
| 134, suffixed start word | `r_suffix_{json5,yamlx,ebnf2,uml5,salt5}` |
| 135, include | `inc_{uml,json,yaml,ebnf}_{first,memory,changed}` |

In both modes, the cases of this table get the page state their row gives, except
`s9_unsupported_title` (see its row).

Row 132 names places, and styles or themes. The corpus does not cross each place with each of
them:

- the `r_<place>_<kind>` cases set no style and no theme;
- by hand (`r_hand_*`: `!theme sketchy-outline`, `!option handwritten true`,
  `skinparam handwritten true`) and under a `<style>` block (`r_style_*`), each message is written
  in a class diagram title and in an EBNF comment; `fix_15` and `fix_16` write "Syntax error!" in
  an EBNF comment and title under a `<style>` block;
- under each of the 44 bundled themes (`theme_<theme>_writes_<kind>`), each message is written in
  one place: the banner and unsupported messages in a class diagram title, the JSON and YAML
  messages in a value, "Syntax error!" in a terminal.

Each `r_style_*` and `theme_<theme>_writes_<kind>` render is a drawing that writes its message once,
with the page state `rendered`.

### Known issues on the word count

Failures said to count as drawn (C-fail), line 148:

| form | case ids |
| --- | --- |
| a: legend, header, footer of JSON or YAML | `k148a_{json,yaml}_{legend,header,footer}` |
| b: title or legend of an unsupported kind | `s9_unsupported_title`, `k148b_unsupported_legend` |
| c: text of an empty `@startuml` | `k148c_empty_{variable,log,if,procedure}` (banner answered). The title, legend, header, footer, caption and mainframe forms drew no error picture, so they are in C-drawn: `k148c_empty_{title,legend,header,footer,caption,mainframe}_drawn`, `k148c_empty_none_theme_{title,legend,header,footer,caption,mainframe}` |
| d: the data or rule that fails | `k148d_<kind>` |
| e: after the line where the engine stopped | `k148e_{banner,banner_title,json,yaml,ebnf_terminal,ebnf_title,ebnf_comment}` |
| f: the `@start` line | `k148f_<kind>` |
| g: a line before it outside a comment | `k148g_<kind>_{plain,variable}` |
| h: after `@end` | `k148h_<kind>` |
| i: variable or function never used | `k148i_<kind>_{variable,function}` |
| j: `!if` branch not taken | `k148j_<kind>` |
| k: link tooltip | `k148k_<kind>` |

Drawings said to count as failed (C-drawn), line 149, each in state `error`:
`k149_participant_{banner,unsupported}`; `k149_{variable_twice,function_twice,joined}_<kind>`;
`inc_alarm_{uml,ebnf}_{first,memory}`; `k149_escape_{u,entity}_<kind>`; `k149_terminals_ebnf`;
`k149_split_{json,yaml}`; `k149_strings_{ebnf,json,uml}`.

Drawn without an error picture (C-drawn), each in state `rendered`:

| form | case ids |
| --- | --- |
| line 145, empty `@startuml` with skinparam, style, scale, theme, or only a title, header, footer, caption, legend, mainframe | `k145_empty_{skinparam,style,scale,theme_plain,title,header,footer,caption,legend,mainframe}`, the `k148c_empty_*` drawn forms above, `theme_<theme>_empty` (43 themes) |
| line 150, a rule ending in two semicolons | `k150_double_semicolon` |
| line 144, a YAML flow left open | `k144_yaml_flow_open`, `k144_yaml_flow_map_open` |

`k145_empty_pragma` (`!pragma layout smetana`) is drawn too; line 145 does not name that form.
`theme__none__empty` and `k148c_empty_none_theme_comment` answer the banner. Line 144 says the
crash picture could not be produced, and the corpus has no case of it: `@startcrash` (`s2_crash`)
answers the unsupported picture.

The specification's list adds a failure reached only through an include, if CR-524 leaves that
sentence. At this commit line 148 holds no such sentence. `inc_{json,yaml,ebnf}_{first,memory}`
are such failures under the S8 include row (line 135), in state `error`.

One valid diagram of each kind drawn: `valid_{chart,creole,ebnf,gantt,json,mindmap,nwdiag,
packetdiag,project,regex,salt,uml,wbs,yaml}`; 12 more `@startuml` sources:
`valid_uml_{activity,class,colored,component,creole_marks,deployment,handwritten,link,object,
sequence_rich,state,usecase}`; the `@startexplain<word>` forms the engine draws:
`valid_explain_{chart,ebnf,gantt,mindmap,nwdiag,packetdiag,project,regex,salt,uml,wbs}`.

## Listed cases the engine does not answer as DIAG-032 says

The engine answered each with the expected error picture, but the page's state is `error` where the
Known issue of line 148 says the failure counts as drawn (`out/mismatches.txt`: 14 renders, 7
cases in 2 modes). In each, the picture writes the message more often than its whole source does:

| cases | the message the picture writes again |
| --- | --- |
| `k148d_banner` | under its "[From textarea (line 2) ]" banner, the failing line "this is not plantuml [From textarea (line 3) ] (((" |
| `k148e_ebnf_terminal` | the texts "Syntax error!", "b", "Syntax error!" |
| `k148e_ebnf_title`, `k148e_ebnf_comment` | "Syntax error!" twice; each source writes it once after the failing rule, in `title Syntax error!` and in `(* Syntax error! *)` |
| `k148f_banner` | the `@start` line "@startuml [From textarea (line 3) ]" |
| `k148f_unsupported` | the `@start` line, "@startmath Diagram not supported by this release ..." |
| `k148k_banner` | the title line that holds the tooltip |

So for these seven cases, line 148 does not describe what this engine and page answer. This CR
changes no tracked file; whether the delivery CR rewords line 148 is not decided by the specification (see
"What the delivery CR must build").

## Candidates examined

The full table is `out/candidates.tsv`: kind, family, mark, verdict (the first of R1, R2, R3 the
mark fails), then a case for R1 (a failure lacking the mark), R2 (a drawing carrying it) and R3 (a
twin or R3 source carrying it), or `pass`. Case ids below are in the light mode unless said.

### Facts about the 2842 pictures of the first run

- Root attributes: only `xmlns`, `version`, `viewBox`, `width`, `height`, `style` (`style` on 84
  renders of C-fail and 229 of C-drawn). No `data-*`, `class` or `id` on a root.
- Each picture has one `<defs/>`, empty.
- No comment, no CDATA, no `<script>` element, no `<style>` element.
- Each picture has one processing instruction, `plantuml-src`, and no other.
- `data-*`, `class`, `id` on any element: C-fail pictures carry only `class` (JSON 24, YAML 12
  renders; EBNF 26) and `data-source-line` (EBNF, the same 26 renders); C-drawn pictures carry
  `class`, `id`, `data-source-line`, `data-entity-1`, `data-entity-2`, `data-entity-uid`,
  `data-link-type`, `data-qualified-name`, `data-visibility-modifier`.
- Text outside `<text>`: 428 text nodes, each in a `<title>` element, in 216 renders, each of
  C-drawn.

### Each candidate the specification names

| candidate | banner | unsupported | JSON, YAML | EBNF |
| --- | --- | --- | --- | --- |
| root `xmlns`, `version`, `viewBox`, `width`, `height` (present) | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` |
| root attribute values (for example `height=165`) | R1 or R2 | R1 or R2 | R1 or R2 | R1 or R2 |
| root `style` | R1: no failure of the kind carries it | R1: no failure of the kind carries it | R1: `base_json`, `base_yaml` lack it | R1: `base_ebnf` lacks it |
| `data-*` | R1: no failure of the kind carries one | R1: no failure of the kind carries one | R1: no failure of either kind carries one | R1: `anyattr:data-source-line`, `base_ebnf` lacks it |
| `class` | R1: no failure of the kind carries it | R1: no failure of the kind carries it | R1: `anyattr:class`, `val:g@class=title`; `base_<kind>` lacks them | R1: `base_ebnf` lacks them |
| `id` | R1: no failure of the kind carries it (`chtdrawn_00` does) | R1: no failure of the kind carries it | R1: no failure of either kind carries it | R1: no failure of the kind carries it |
| comments | none in any picture | none in any picture | none in any picture | none in any picture |
| PI `plantuml-src` (present) | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` |
| PI content | text taken from the source: R3, R6. It is empty on `s1_empty` and `chtfail_05` only, so emptiness fails R1 | R3, R6 | R3, R6 | R3, R6 |
| `<defs>` present, empty (`el:defs`, `defs:empty`) | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` |
| content of `<defs>` | none in any picture | none in any picture | none in any picture | none in any picture |
| what follows `<defs>` (`bigram:svg:defs,rect`) | not carried | not carried | R1: `base_<kind>` lacks it (`chtdrawn_17@dark` carries it) | R1: `base_ebnf` lacks it |
| a group under the root (`el:g`, `tree:svg>g`) | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` |
| group count and depth (`count:g=1`, `gdepth=0`) | R2 `chtdrawn_04` | R2 `chtdrawn_04` | R1: JSON `chtfail_23`, YAML `chtfail_28` lack them | R1: `chtfail_11` lacks them |
| element order (`first:g>text`) | R2 `chtdrawn_01` | R2 `chtdrawn_01` | R1: `k148k_json`, `k148k_yaml` lack it | R1: `chtfail_21` lacks it |
| element counts (`count:rect=1`) | R1: `chtfail_22` lacks it | not carried | R1: `base_<kind>` lacks it | R1: `base_ebnf` lacks it |
| attribute names on any element (`anyattr:fill`, `anyattr:style`) | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` |
| text outside `<text>` | R1: no failure of the kind carries it | R1: no failure of the kind carries it | R1: no failure of either kind carries it | R1: no failure of the kind carries it |

### Totals by family

Marks as "fail R1 / pass R1, fail R2 / pass R1 and R2, fail R3". None is left.

| family | banner | unsupported | JSON | YAML | EBNF |
| --- | --- | --- | --- | --- | --- |
| root attributes | 17 / 7 / 0 | 26 / 8 / 0 | 17 / 8 / 0 | 17 / 8 / 0 | 74 / 7 / 0 |
| `data-*`, `class`, `id` | 0 / 0 / 0 | 0 / 0 / 0 | 5 / 0 / 0 | 5 / 0 / 0 | 21 / 0 / 0 |
| other attributes and style | 173 / 76 / 4 | 92 / 66 / 13 | 124 / 43 / 0 | 124 / 43 / 0 | 619 / 35 / 0 |
| comments and PIs | 0 / 2 / 0 | 0 / 2 / 0 | 0 / 2 / 0 | 0 / 2 / 0 | 0 / 2 / 0 |
| `<defs>` | 0 / 8 / 0 | 0 / 8 / 0 | 3 / 7 / 0 | 3 / 7 / 0 | 3 / 7 / 0 |
| group structure and element order | 30 / 16 / 0 | 0 / 17 / 1 | 26 / 11 / 0 | 26 / 11 / 0 | 100 / 9 / 0 |
| text outside `<text>` | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| **all** | 220 / 109 / 4 | 118 / 101 / 14 | 175 / 71 / 0 | 175 / 71 / 0 | 817 / 60 / 0 |

No absence mark exists (one that no failure of a kind carries and that each drawing carries).

### The marks that pass R1 and R2 on C-drawn: they fail R3

| kind | marks | carried by |
| --- | --- | --- |
| banner (4) | `anyval:stroke=#33FF02`, `anyval:y=110`, `val:text@y=110`, `val:text@y=78` | `twin_banner` |
| unsupported (14) | `anyval:x=177.52`, `val:text@x=177.52`, `count:text=15`, `anyval:y=` 86, 142, 156, 170, 184, `val:text@y=` 86, 114, 142, 156, 170, 184 | `twin_unsupported` |

Each is a colour, a position or a count of texts. The R3 column of `out/candidates.tsv` names the
twin for each, except for the colour, where it names `r3_sprite_drawn`.

Taken as one set, the marks that all failures of a kind share: for banner and unsupported no
drawing of C-drawn carries the whole set, and the twin does; for JSON, YAML and EBNF some drawings
of C-drawn carry it (see the first table).

## R3: what a source can put into the SVG

The sources below are drawn (page state `rendered`). The table says what they gave; it is not an
exhaustive test of a route.

| route of the specification | cases | what the engine wrote |
| --- | --- | --- |
| text escaping into `<text>` | `r3_text_markup`, `r3_text_markup_json` (a comment, `<defs>` and a `data-` attribute written as text, in the first with a PI too) | the injected markup as text only |
| links and tooltips | `r3_link_tooltip` | the injection as text, and no `<a>` |
| links and tooltips | `r3_link_valid` | `<a>` elements whose `href` and `xlink:href` are the source's URLs, and whose `title` and `xlink:title` are its tooltips |
| SVG sprite | `r3_sprite_svg` (a comment and a `data-` rectangle) | nothing of the sprite: the group of the title holds only the text " t" |
| SVG sprite | `r3_sprite_drawn` | the sprite is drawn: before the text " t", 6 elements, one for each shape the sprite holds, the one in its `<defs>` included (`path`, `path`, `circle`, `path` for the `ellipse`, `path`, `path`), at the source's coordinates moved and scaled, with its colours `#33FF02`, `#FF0000` and `#0000FF`, under the attributes `d`, `cx`, `cy`, `r`, `fill`, `stroke`, `stroke-width` only. The sprite's comment, PI, title, description, style, script, image, link and its `data-`, `class` and `id` attributes are not in the SVG |
| `<img>` | `r3_img_data` | the text "[img TBD42102]", and no `<image>` element |
| other creole tags | `r3_font_attribute` | `font-family="a' data-cr525='1"`: the source chooses an attribute value, and does not break out of it |
| other creole tags | `r3_font_element` | `font-family="a'/"`, the rest as text |
| other creole tags | `r3_color_attribute`, `r3_back_attribute` | the tags as text |
| SVG pragma | `r3_pragma_interactive` (`!pragma svginteractive true`), `r3_pragma_interactive_control` (the same diagram without that line) | in both modes the two SVGs differ only in the `plantuml-src` instruction and in the `data-source-line` numbers (one higher under the pragma line). It is the one SVG pragma the corpus tries |
| skinparams that write attributes | `r3_link_target`, `r3_link_target_inject` (`svgLinkTarget`) | the link has `target="_top"`; the value of the skinparam is not written |
| skinparams that write attributes | `r3_preserve_aspect_ratio`, `r3_dimension_style` | no attribute added to the root (`xmlns`, `version`, `viewBox`, `width`, `height`) |
| names that become `data-` values | `r3_group_name` | `data-qualified-name="p. data-cr525..1"`: the source chooses a `data-*` value |
| names, stereotypes | `r3_group_name_comment`, `r3_qualified_name`, `r3_stereotype`, `r3_stereotype_comment` | the injected names and stereotypes in `<text>` only; `data-qualified-name` holds the alias or the plain class name (`P`, `P.A`, `X`, `Y`, `A`) |
| colours | `r3_author_colors` | `fill` values the source chooses |

The wider route is drawing syntax. The five twins (`probe/corpus.ts`, "Twins"; `out/twins.txt`)
draw the elements and attributes of the five reference failures. `twin_banner` and
`twin_unsupported` are mind maps with a `<style>` block (the second with a skinparam too);
`twin_json`, `twin_yaml` and `twin_ebnf` are creole. So for the attributes and the structure of
those five pictures, "no source text can produce it" is false. This is shown for those five; no
twin was written to imitate another error picture.

## R4: the error paths in the bundle

No signal is claimed, so this record traces no mark through the bundle (R4).

## R5: stability

- Between the two invocations of the probe that `run.sh` makes, the eleven result files are byte
  identical.
- Within one invocation the two corpus runs differ in 84 of 2842 renders:
  - 82 `theme_<theme>_fail_banner` (41 themes, all but `_none_`, amiga and mono, in 2 modes),
    where one text differs: "(Assumed diagram type: class)" in the first run, "sequence" in the
    second;
  - `r3_font_attribute` in 2 modes, which differs outside the text of `<text>`: in the light mode,
    the `x` of its title is 18.22 in the first run and 16.72 in the second
    (`out/svg/r3_font_attribute.light.run1.svg` and `.run2.svg`). No other render differs outside
    the text of `<text>`. In `out/candidates.tsv`, no mark whose verdict is "fails R3" names this
    case.
- HTML export: 40 batches, 5612 pictures, none differs from the preview. The 18 include cases are
  not part of the export comparison.

## R6: from the SVG alone

The candidate marks are read from the SVG string alone. Where it is not empty, the content of the
`plantuml-src` instruction is text taken from the source: a test that reads it decides from the source again,
which R3 and R6 exclude. No candidate mark of `out/candidates.tsv` reads it.

## Seen outside the SVG (recorded, not used)

Two stored reports hold what a draw showed outside the SVG, each source drawn by the engine alone
in a fresh page, in the light mode:

- `out/outside.json` (the probe), 14 sources: `base_<kind>`, `k148c_empty_{variable,log}`,
  `valid_{uml,json,yaml,ebnf,creole}`, `twin_banner`, `twin_ebnf`;
- `out/start-kinds-outside.json` (`analysis/explore.mjs`), the 78 sources of the start kinds run.

What they show, for these sources:

- Each of these sources that was answered with an error picture was answered through `onSuccess`:
  the five reference failures, the two empty diagrams of `out/outside.json`, and the 31 sources of
  the start kinds run answered with the unsupported picture.
- The new window globals after a draw are `_measureCanvas` and `_measureCtx`, and no other. Each
  of the 14 draws of `out/outside.json` added both. In the start kinds run, 49 of the 56 draws
  answered through `onSuccess` added both; the other 7, which gave an empty `explain` picture, and
  the 22 answered through `onError` added none.
- Console: one message in the two reports, from `k148c_empty_log`:
  `error: [Log] [From textarea (line 3) ]`, the text its `!log` line writes. No other source of
  either report wrote to the console or raised a page error.
- `onError` answers "Unsupported diagram type" for 19 of the 49 start words tried in the plain
  form, and "wip" for `explaincreole`, `explainjson` and `explainyaml`.

## The `@start` kinds

The engine's start word detection (`Foz`, byte offset 126481) knows 29 words, pool strings 231 to
259 (`"start","bpm",...` at byte offset 3012264). The 29 words were tried as `@start<word>` and as
`@startexplain<word>`, and 20 other words as `@start<word>`: 78 sources, 49 plain and 29 `explain`
(`out/start-kinds.txt`).

- **Drawn (14):** chart, creole, ebnf, gantt, json, mindmap, nwdiag, packetdiag, project, regex,
  salt, uml, wbs, yaml.
- Unsupported picture, plain form: 15 of the 29 words (board, bpm, chen, chronology, crash, def,
  dot, files, flow, git, hcl, latex, math, sprites, wire), and `gitgraph`.
- `onError`, plain form: 19 of the other words (activity, blockdiag, bytefield, c4, component,
  ditaa, jcckit, network, pie, rackdiag, run, seqdiag, sudoku, timing, toml, tree, webp, xearth,
  zed).
- **`explain` forms drawn (11):** for ebnf, mindmap, regex and uml, a picture of a line number,
  the source line and a sentence; for chart, gantt, nwdiag, packetdiag, project, salt and wbs, an
  empty picture (`viewBox="0 0 0 0"`, `<defs/>` and one group that holds only the instruction). The
  page shows the eleven as rendered.
- `explain` forms answered otherwise: `onError` for creole, json, yaml; the unsupported picture for
  the other 15. The failing `@startexplainregex` source `s1_explain_regex` answers the banner picture.

## What the delivery CR must build (verdict "none")

As the specification states it:

- The recognition is frozen as it is. One comment sentence above `ENGINE_MESSAGES` in
  `src/page/modules/plantumlDiagram.ts` points to DIAG-032.
- DIAG-032 gains a Known issue, here in the specification's words with this record in short
  between the brackets:

  > The engine writes no mark in its SVG that tells an error picture from a drawing (for one
  > failed source each of banner, unsupported, JSON, YAML and EBNF, in the light and the dark mode,
  > the engine draws another source into an SVG that differs from the error picture only in the
  > `plantuml-src` processing instruction, which holds text taken from the source, and, for banner
  > and unsupported, in the text of `<text>`). The failure cases recognised are exactly those S8
  > lists. Any other failing picture counts as drawn.

- No test changes.

One tension the delivery CR meets when it writes that Known issue. At this commit the page
recognises (state `error`, both modes) seven failing cases of forms that the Known issue of line 148
says count as drawn: `k148d_banner`, `k148e_ebnf_{terminal,title,comment}`,
`k148f_{banner,unsupported}` and `k148k_banner` (see "Listed cases the engine does not answer as
DIAG-032 says"). A frozen recognition keeps recognising them. They are failures of the kinds of rows
123, 124 and 126, and each picture writes its message more often than the source, which row 130
reads as failed. Row 131 (the source also writes its message in a title the error picture draws, or
in a comment) can be read to cover `k148e_ebnf_title`, `k148e_ebnf_comment` and `k148k_banner`; no
S8 row names the forms of the four others in so many words. So the new Known issue and line 148 do
not both hold unchanged: for a case that "those S8 lists" includes, line 148 gives the opposite
outcome; for a case it leaves out, "Any other failing picture counts as drawn" is false. This
record adds nothing to the specification's list and does not decide the wording.
