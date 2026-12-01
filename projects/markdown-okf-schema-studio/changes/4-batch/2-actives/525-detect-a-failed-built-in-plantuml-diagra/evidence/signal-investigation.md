# CR-525: does the PlantUML engine mark its error picture in its SVG?

## Verdict: none

No candidate passes R2 to R6 with R1 holding for any of the specification's four kinds: banner,
unsupported, JSON/YAML and EBNF. This record counts JSON and YAML apart, so it speaks of five. That
loses nothing: a signal for JSON/YAML would have to hold on the failures of both.

For each of the five the corpus holds a **drawn** diagram whose SVG equals the SVG of a reference
failure (`base_<kind>`) in everything the page may read (all but the text of `<text>` and the
`plantuml-src` instruction, which encodes lines of the source), in the light and the dark mode:

| kind | drawn twin | equal to `base_<kind>` | elements | C-drawn alone already refutes all shared marks (R2) |
| --- | --- | --- | --- | --- |
| banner | `twin_banner` (mind map) | all but the PI and the text of `<text>` | 11 / 11 | no drawing of C-drawn carries them all |
| unsupported | `twin_unsupported` (boxless mind map node) | all but the PI and the text of `<text>` | 18 / 18 | no drawing of C-drawn carries them all |
| JSON | `twin_json` (creole) | **the whole SVG string but the PI** | 4 / 4 | yes: `k149_function_twice_json` |
| YAML | `twin_yaml` (creole) | **the whole SVG string but the PI** | 4 / 4 | yes: `k149_function_twice_yaml` |
| EBNF | `twin_ebnf` (creole) | **the whole SVG string but the PI** | 4 / 4 | yes: `chtdrawn_00`, and many more |

A signal is a predicate over what the page may read. A signal that holds for a kind is true on
every failure of the kind (R1), so on `base_<kind>` (for JSON/YAML, on `base_json` and on
`base_yaml`). It is then true on the twin, which reads the same. So a drawn source carries it, and
it fails R3. This covers every single mark, set of marks, alternative, negation or absence at once,
listed below or not. R1 can therefore never hold together with R2 to R6 for a whole kind:
"signal" and "partial" are both excluded. The twins are not cases of C-drawn; the last column of the
table says what C-drawn alone does with the marks all failures of a kind share (R2).

The mark-by-mark examination below agrees: of 1935 kind and mark pairs, none is left unrefuted.

## What was read

- Engine: `@plantuml/core` **1.2026.9**, `node_modules/@plantuml/core/plantuml.js`, 3 359 666
  bytes, sha256 `21c049ce47d087eff61ae0836f9c62a2b0c0d2528a5f16c2247057544228fae7`.
- Commit of the worktree: **`e9223d00f41b53b715ccad61ad6372981fde107f`**, the head of CR-524's
  branch `chantier/batch-11/cr-524-correct-swrs-diag-032-after-cr-521-s-mer` (PR #559 open):
  `origin/main` `011f0f5e` plus two files of `requirements/`. DIAG-032's S8 rows and Known issues
  were read from this commit (`requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-032.md`,
  lines 120 to 150).

## Run it again

On a worktree of the commit above, after `just dev`, from the worktree root. `<CR>` is this CR's
folder.

```bash
bash "<CR>/work/coder/probe/run.sh"
```

About four minutes. It type checks and bundles the probe into the git-ignored `out/cr525/`, runs
it twice (`out/cr525/results`, `out/cr525/results-b`; each run draws the whole corpus twice), and
compares the eleven result files with each other and with `work/coder/out/`. Expected:

- `type check of the probe: exit 0`;
- two lines `probe into out/cr525/<folder>: exit 0 (cases 1376; renders per run 2752; differ between
  runs 86; export pictures differing 0; mismatches 14)`, with `results` and `results-b` as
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
drew), the pictures in `out/cr525/results/svg/`, and `out/cr525/results/candidates.tsv`. With
`--extra` there is no comparison with the record.

The `@start` kinds, and what each of their draws showed outside the SVG:

```bash
A="<CR>/work/coder/analysis"
python -I -B "$A/start-kinds.py" sources out/cr525/kinds.json
node "$A/explore.mjs" out/cr525/kinds.json out/cr525/kinds
python -I -B "$A/start-kinds.py" summary out/cr525/kinds out/cr525/start-kinds.txt
cmp out/cr525/start-kinds.txt "<CR>/work/coder/out/start-kinds.txt"
cmp out/cr525/kinds/outside.json "<CR>/work/coder/out/start-kinds-outside.json"
```

To check this record's figures, case ids and offsets, and what it says of the twins, the pragma
control, the styled and themed drawings, the seven listed cases and the signals outside the SVG,
against `work/coder/out/` and the engine (last line `failed checks 0`):

```bash
python -I -B "<CR>/work/coder/analysis/check-record.py"
```

Files under `work/coder/`:

| path | content |
| --- | --- |
| `probe/corpus.ts` | every source of the corpus, tagged with the row or Known issue it covers |
| `probe/probe.ts`, `probe/run.sh` | the probe and its wrapper |
| `out/results.json` | each case (id, group, tags, source lines) and each render (page state, what the engine drew, SHA-256 of the SVG) |
| `out/pictures.jsonl.gz` | the 2752 SVG strings, one JSON line per `<case>@<mode>` |
| `out/candidates.tsv` | every candidate mark per kind, with the criterion it fails and a case |
| `out/analysis.json`, `out/summary.txt` | the analysis behind the table |
| `out/coverage.json`, `out/counts.json` | tags to case ids; counts |
| `out/mismatches.txt`, `out/twins.txt`, `out/outside.json`, `out/repeat-and-export.json` | the reports used below |
| `out/svg/` | sample pictures: references, twins, two renders that differ between runs |
| `out/start-kinds.txt`, `out/start-kinds-outside.json` | the start kinds run: the answer to each source; what each draw showed outside the SVG |
| `analysis/start-kinds.py`, `analysis/explore.mjs` | the sources and the drawing of the start kinds run |
| `analysis/bundle.py` | reads the minified engine without printing it whole |

## Method

- The probe draws every source in the real preview page, through `openPreviewPage` of
  `test/page/chartPage.ts` in headless Chromium, as `test/page/plantumlErrorPicture.test.ts` does,
  and keeps the SVG string the engine passed to `onSuccess`.
- Each source runs in the light and the dark mode. The corpus is drawn twice, the second time with
  the cases and the modes in reverse order. For each batch the HTML export is built and its SVGs
  compared with the preview's.
- Each SVG is parsed. Every mark but the text of `<text>` is read: element names, parent and child
  pairs, attribute names and values (root and every element), style declarations, attribute sets,
  comments, processing instructions and CDATA with their parent, the content of `<defs>`, first and
  last child, runs of two and three children, child and element counts, group depth.
- A candidate of a kind is a mark some failure of the kind carries. It fails R1 if a failure of the
  kind lacks it, R2 if a drawing of C-drawn carries it, R3 if a twin or an R3 source carries it.
- What a picture is (error picture of a kind, or drawing) is read from its texts, only to check that
  each corpus case is in the right set. No candidate uses it.

## Corpus

1376 cases, 2752 renders per run. Counts are per mode; light and dark are the same.

| set | cases per mode |
| --- | --- |
| C-fail | **597**: banner 110, unsupported 94, JSON 159, YAML 102, EBNF 132 |
| C-drawn | **752**, by start word: uml 306 (3 of them `uml5`), ebnf 163 (3 `ebnf2`), json 120 (3 `json5`), yaml 104, salt 11 (3 `salt5`), creole 10, mindmap 10, wbs 8, yamlx 3; chart, gantt, nwdiag, packetdiag, project, regex 1 each; 11 `explain<word>` forms 1 each |
| twins | 5 |
| R3 sources | 22, one of them the control of the pragma case |

JSON and YAML together are one kind of the specification (JSON/YAML: 261 failed cases per mode).

Each C-fail case was answered with an error picture of its kind, and each C-drawn case with a
drawing, in both modes (first run; what differs in the second is listed under R5).

**Sources taken from the repository.** The fixture
`test/page/modules/plantuml-fixtures/syntax-error-pictures.json`: 77 entries (`fix_00` to
`fix_76`; 49 failed, 28 drawn). `test/page/plantumlErrorPicture.test.ts`: 48 failed
(`chtfail_00` to `chtfail_47`) and 26 drawn (`chtdrawn_00` to `chtdrawn_25`).

### Themes

All 44 bundled themes: `_none_`, amiga, aws-orange, black-knight, bluegray, blueprint, carbon-gray,
cerulean, cerulean-outline, cloudscape-design, crt-amber, crt-green, cyborg, cyborg-outline,
hacker, lightgray, mars, materia, materia-outline, metal, mimeograph, minty, mono, plain,
reddress-darkblue, reddress-darkgreen, reddress-darkorange, reddress-darkred, reddress-lightblue,
reddress-lightgreen, reddress-lightorange, reddress-lightred, sandstone, silver, sketchy,
sketchy-outline, spacelab, spacelab-white, sunlust, superhero, superhero-outline, toy, united,
vibrant.

| per theme and per mode | banner failed | unsupported failed | JSON failed | YAML failed | EBNF failed | drawn |
| --- | --- | --- | --- | --- | --- | --- |
| each of 43 themes | 1 | 1 | 1 | 1 | 1 | 10 (`@startuml`, JSON, YAML, EBNF, empty `@startuml`, five that write a message) |
| `_none_` | 2 (with the empty `@startuml`) | 1 | 1 | 1 | 1 | 9 |

Ids: `theme_<theme>_fail_<kind>`, `theme_<theme>_drawn_{uml,json,yaml,ebnf}` (they write no
message), `theme_<theme>_writes_<kind>` (they write the message of the kind),
`theme_<theme>_empty`.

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
| 130, light, dark, any theme | every case in both modes; `theme_<theme>_fail_<kind>` |
| 131, the message in a drawn title or a comment | `s9_{banner,json,yaml,ebnf}_title`, `s9_<kind>_comment`, `s9_<kind>_comment_before`, `k148c_empty_none_theme_comment`. The unsupported picture draws no title: `s9_unsupported_title` is a failure counted as drawn (Known issue b) |
| 132, drawn diagram writing a message | `r_<place>_<kind>` for json_value, yaml_value, title, json_title, note, message, salt, creole, mindmap_root, wbs_root, mainframe, header, footer, legend, caption, comment, terminal, special, ebnf_comment; `r_hand_{sketchy_outline,option_handwritten,skinparam_handwritten}_<kind>`, `r_hand_ebnf_{sketchy_outline,option_handwritten,skinparam_handwritten}_<kind>`; `r_style_<kind>`, `r_style_ebnf_<kind>`, `fix_15`, `fix_16`; `theme_<theme>_writes_<kind>` |
| 133, message in another kind | `r_other_{uml_json,yaml_json,json_yaml,uml_ebnf,json_ebnf}` |
| 134, suffixed start word | `r_suffix_{json5,yamlx,ebnf2,uml5,salt5}` |
| 135, include | `inc_{uml,json,yaml,ebnf}_{first,memory,changed}` |

Row 132 names places, and styles or themes. The corpus does not cross every place with every one:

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
| c: text of an empty `@startuml` | `k148c_empty_{variable,log,if,procedure}` (banner answered). The title, legend, header, footer, caption and mainframe forms are **drawn with no error picture**, so they are in C-drawn: `k148c_empty_<name>_drawn`, `k148c_empty_none_theme_<name>` |
| d: the data or rule that fails | `k148d_<kind>` |
| e: after the line where the engine stopped | `k148e_{banner,banner_title,json,yaml,ebnf_terminal,ebnf_title,ebnf_comment}` |
| f: the `@start` line | `k148f_<kind>` |
| g: a line before it outside a comment | `k148g_<kind>_{plain,variable}` |
| h: after `@end` | `k148h_<kind>` |
| i: variable or function never used | `k148i_<kind>_{variable,function}` |
| j: `!if` branch not taken | `k148j_<kind>` |
| k: link tooltip | `k148k_<kind>` |

Drawings said to count as failed (C-drawn), line 149: `k149_participant_{banner,unsupported}`;
`k149_{variable_twice,function_twice,joined}_<kind>`; `inc_alarm_{uml,ebnf}_{first,memory,changed}`;
`k149_escape_{u,entity}_<kind>`; `k149_terminals_ebnf`; `k149_split_{json,yaml}`;
`k149_strings_{ebnf,json,uml}`.

Drawn without an error picture (C-drawn):

| form | case ids |
| --- | --- |
| line 145, empty `@startuml` with skinparam, style, scale, theme, or only a title, header, footer, caption, legend, mainframe | `k145_empty_{skinparam,style,scale,theme_plain,title,header,footer,caption,legend,mainframe,pragma}`, the `k148c_empty_*` drawn forms, `theme_<theme>_empty` (43 themes; `_none_` answers the banner), `k148c_empty_none_theme_comment` (failed) |
| line 150, a rule ending in two semicolons | `k150_double_semicolon` |
| line 144, a YAML flow left open | `k144_yaml_flow_open`, `k144_yaml_flow_map_open` |

Line 144 also names the crash picture: it was not produced (`@startcrash` answers the unsupported
picture). At this commit DIAG-032 holds no sentence on a failure reached only through an include;
`inc_{json,yaml,ebnf}_*` cover that form through the S8 include row.

One valid diagram of each kind: `valid_{chart,creole,ebnf,gantt,json,mindmap,nwdiag,packetdiag,
project,regex,salt,uml,wbs,yaml}`, and 12 more `@startuml` diagram types `valid_uml_*`. The
`@startexplain<word>` forms the engine draws:
`valid_explain_{chart,ebnf,gantt,mindmap,nwdiag,packetdiag,project,regex,salt,uml,wbs}`.

## Listed cases the engine does not answer as DIAG-032 says

The engine answered each with the expected error picture, but the page's state is `error` where the
Known issue says the failure counts as drawn (`out/mismatches.txt`, 14 renders: 7 cases in 2
modes). The picture writes the message more often than the source, because it also draws the text
the Known issue says it leaves out.

| cases | what the picture does |
| --- | --- |
| `k148d_banner` | the banner picture quotes the failing line under its own banner |
| `k148e_ebnf_terminal`, `k148e_ebnf_title`, `k148e_ebnf_comment` | the EBNF engine does not stop at the rule that fails: it draws the "Syntax error!" line and the later text too |
| `k148f_banner`, `k148f_unsupported` | the picture quotes the `@start` line |
| `k148k_banner` | the banner picture quotes the title line that holds the tooltip |

So Known issue forms d, e, f and k are wider than what this engine does for these kinds. This CR
edits nothing; whether the delivery CR rewords line 148 is not decided by the specification. What
this means for one sentence of the verdict "none" is under "What the delivery CR must build".

## Candidates examined

The full table is `out/candidates.tsv`: kind, family, mark, verdict (the first criterion refuted),
then a case for R1 (a failure lacking the mark), R2 (a drawing carrying it) and R3 (a twin or R3
source carrying it). Case ids below are in the light mode unless said otherwise.

### Facts about all 2752 pictures

- Root attributes: only `xmlns`, `version`, `viewBox`, `width`, `height`, `style` (`style` on 84
  failed and 229 drawn renders). No `data-*`, `class` or `id` on any root.
- Every picture has one empty `<defs/>`; none has content.
- No comment, no CDATA, no `<script>`, no `<style>`.
- Each picture has one processing instruction, `plantuml-src`, and no other.
- `data-*`, `class`, `id` anywhere: failures carry only `class` and `data-source-line`; drawings
  carry `class`, `id`, `data-source-line`, `data-entity-1`, `data-entity-2`, `data-entity-uid`,
  `data-link-type`, `data-qualified-name`, `data-visibility-modifier`.

### Each candidate the specification names

| candidate | banner | unsupported | JSON, YAML | EBNF |
| --- | --- | --- | --- | --- |
| root `xmlns`, `version`, `viewBox`, `width`, `height` (present) | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` |
| root attribute values (for example `height=165`) | R1 or R2 | R1 or R2 | R1 or R2 | R1 or R2 |
| root `style` | R1: no failure carries it | R1: no failure carries it | R1: `base_json`, `base_yaml` lack it | R1: `base_ebnf` lacks it |
| `data-*` | R1: no failure carries one | R1: no failure carries one | R1: no failure carries one | R1: only 26 renders carry one (`anyattr:data-source-line`); `base_ebnf` lacks it |
| `class` | R1: no failure carries it | R1: no failure carries it | R1: `anyattr:class`, `val:g@class=title`, `base_<kind>` lacks them | R1: `base_ebnf` lacks it |
| `id` | R1: no failure carries it (drawings do: `chtdrawn_00`) | same | same | same |
| comments | none in any picture | none | none | none |
| PI `plantuml-src` (present) | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` |
| PI content | it encodes lines of the source: R3 and R6. Empty only for `s1_empty` and `chtfail_05` (empty diagrams): R1 | R3, R6 | R3, R6 | R3, R6 |
| `<defs>` present, empty (`el:defs`, `defs:empty`) | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` |
| what follows `<defs>` (`bigram:svg:defs,rect`) | not carried | not carried | R1 `base_<kind>` lacks it (drawings carry it: `chtdrawn_17@dark`) | R1 `base_ebnf` |
| one group under the root (`el:g`, `tree:svg>g`) | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` |
| group count and depth (`count:g=1`, `gdepth=0`) | R2 `chtdrawn_04` | R2 `chtdrawn_04` | R1: JSON `chtfail_23`, YAML `chtfail_28` lack them | R1 `chtfail_11` |
| element order (`first:g>text`) | R2 `chtdrawn_01` | R2 `chtdrawn_01` | R1: `k148k_json`, `k148k_yaml` lack it | R1 `chtfail_21` |
| element counts (`count:rect=1`) | R1 `chtfail_22` | not carried | R1 `base_<kind>` | R1 `base_ebnf` |
| attribute names and style properties on any element (`anyattr:fill`, `anyattr:style`) | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` | R2 `chtdrawn_00` |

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
| **all** | 220 / 109 / 4 | 118 / 101 / 14 | 175 / 71 / 0 | 175 / 71 / 0 | 817 / 60 / 0 |

No absence mark exists (carried by no failure of a kind and by every drawing).

### The marks that pass R1 and R2 on C-drawn: all fail R3

| kind | marks | the source writes them in |
| --- | --- | --- |
| banner (4) | `anyval:stroke=#33FF02`, `anyval:y=110`, `val:text@y=110`, `val:text@y=78` | `twin_banner` |
| unsupported (14) | `anyval:x=177.52`, `val:text@x=177.52`, `count:text=15`, `anyval:y=` 86, 142, 156, 170, 184, `val:text@y=` 86, 114, 142, 156, 170, 184 | `twin_unsupported` |

Each is a colour, a position or a count of texts, and the twin of its kind carries it. Taking all
the marks every failure of a kind shares, as one set: for banner and unsupported no drawing of
C-drawn carries the whole set, and the twin does; for JSON, YAML and EBNF drawings of C-drawn carry
it (see the first table).

## R3: what a source can put into the SVG

Each source below is drawn (page state `rendered`).

| route of the specification | cases | what the engine wrote |
| --- | --- | --- |
| text escaping into `<text>` | `r3_text_markup`, `r3_text_markup_json` (comment, PI, `<defs>`, a `data-` attribute written as text) | escaped text only |
| links and tooltips | `r3_link_tooltip`, `r3_link_valid` | an injection is printed as escaped text; a valid link writes `<a>` with `href`, `title` and `xlink:*` values the source chooses |
| SVG sprite | `r3_sprite_svg` | neither the sprite's comment nor its `data-` attribute |
| `<img>` | `r3_img_data` | a text placeholder (`[img ...]`), no image element |
| other creole tags | `r3_font_attribute` | `font-family="a' data-cr525='1"`: the source chooses an attribute value, and does not break out of it |
| other creole tags | `r3_font_element`, `r3_color_attribute`, `r3_back_attribute` | no element or attribute of the source's |
| SVG pragma | `r3_pragma_interactive` (`!pragma svginteractive true`), `r3_pragma_interactive_control` (the same diagram without that line) | nothing: apart from the `plantuml-src` instruction, the two SVGs differ only in the `data-source-line` numbers (one higher under the pragma line), in both modes |
| skinparams that write attributes | `r3_link_target`, `r3_link_target_inject` (`svgLinkTarget`) | the link keeps `target="_top"`; the value is not written |
| skinparams that write attributes | `r3_preserve_aspect_ratio`, `r3_dimension_style` | no attribute of the source's |
| names that become `data-` values | `r3_group_name` | `data-qualified-name="p. data-cr525..1"`: the source chooses a `data-*` value |
| names, stereotypes | `r3_qualified_name`, `r3_stereotype`, `r3_stereotype_comment`, `r3_group_name_comment` | escaped text or plain text |
| colours | `r3_author_colors` | `fill` values the source chooses |

The decisive route is none of the injections: it is drawing syntax. The five twins
(`probe/corpus.ts`, "Twins"; `out/twins.txt`) rebuild the five reference failures element for
element and attribute for attribute. `twin_banner` and `twin_unsupported` are mind maps with a
`<style>` block (the second with a skinparam too); `twin_json`, `twin_yaml` and `twin_ebnf` are
creole. All but `twin_ebnf` use transparent text, which leaves no element in the SVG. So for the
attributes and the structure of `base_banner`, `base_unsupported`, `base_json`, `base_yaml` and
`base_ebnf`, "no source text can produce it" is false. This is shown for those five pictures; no
twin was written to imitate another error picture.

Those five are enough for the verdict. R1 asks a signal of a kind to be on every failure of the
kind, its reference failure among them. So any signal that passes R1 for a kind is on the twin of
the reference failure, and fails R3. The specification's kind JSON/YAML holds both `base_json` and
`base_yaml`, and each has its twin.

As to drawn diagrams that write an error picture's own words: the JSON, YAML and EBNF twins draw
the very text of their reference failure, and the `r_<place>_<kind>` cases write each kind's
message in a title, a note, a JSON value and the other places of S8 row 132, all drawn.

## R4: the error paths in the bundle

No signal is claimed, so R4 qualifies nothing. The trace explains why none was found: each error
builder returns a generic drawing block, and the SVG writer receives the same drawing calls as for
a diagram. Offsets are byte offsets, as `grep -bo` reports them.

| offset | quote | role |
| --- | --- | --- |
| 63495 | `Fqq=a=>{` | render task |
| 63548 | `b=C1R(a.cZz,a.c6x,a.c0A);if(b!==null)a.cyb=Fe((new XMLSerializer()).serializeToString(D9_(b)));` | builds the SVG and serializes it for `onSuccess` |
| 35729 | `C1R=(b,c,d)=>{` | builds one picture |
| 36011 | `j=!l.cKZ?Ebl(f,i,h):Fty(i,ECh(l),h);` | a diagram, or the banner object |
| 36267 | `j instanceof Pn){h=j.bVi;g=j;i=g.cn(0,m);k=i.co();` | the same `cn` draw call for every picture |
| 37190 | `EMA(l.cDj,"plantuml-src",Cq(h));` | appends the source instruction to every picture |
| 95229 | `EMA=(b,c,d)=>{b.appendChild(b.ownerDocument.createProcessingInstruction(c,d));}` | the one processing instruction writer |
| 93665 | `FtW` | generic text writer |
| 140318 | `Eq4` | generic rectangle writer |
| 178027 | `C_=(a,b,c,d)=>{Ed();return Vy(a,b,c,d,` | generic text block with many users |

Banner:

| offset | quote |
| --- | --- |
| 463717 | `Fty=(a,b,c)=>{let d=new CoB();ERT(d,a,b,c);return d;};` |
| 2841872 | `["cn",W(ECT)],CoB,0,ZB` |
| 462566 | `ECT=(a,b,c` |
| 462738 | `Cx5(a,j,i);while(true){` |
| 463354 | `Cx5=(a,b,c)=>{let d,e,f;c=c;d=c.cdC;if(d!==null){` |
| 463428 | `f=H(H(H(c,E(1223)),d),E(1224));BE(f,e);H(f,E(1225));` |
| 3025591 | `"[From "` (pool string 1223) |
| 3025563 | `" (Assumed diagram type: "` (pool string 1222) |
| 484710 | `A8w=(b,c)=>{let d;GO();d=new ChA;d.cnF=b;d.c7P=c;return d;}` |
| 3011696 | `"#33FF02"` |

`C1R` takes the banner object from `Fty`; its draw method `ECT` (the `cn` of the error class,
inherited by `CoB`) calls `Cx5`, which joins "[From ", " (line " and " ) ]" and draws the lines
through generic text blocks.

Unsupported:

| offset | quote |
| --- | --- |
| 100692 | `if(!g.bGJ)return Cbd(d,c);` |
| 689533 | `return Cbd(e,d);` |
| 691199 | `Cbd=(a,b)=>{let c=new BJD();En$(c,a,b);return c;}` |
| 690873 | `En$=(a,b,c)=>{let d;AIR(a,b,c);a.bNt=Bk();d=(Mv(ZI(b))).bGP;U(a.bNt,E(1606));` |
| 3030777 | `"<b>Diagram not supported by this release of PlantUML"` (pool string 1606) |
| 691249 | `Fm2=(a,b,c)=>{let d,e;d=a.bNt;` |
| 2855484 | `BJD,0,Pn,[],1,0,0,["cn",W(Fm2)]` |

When no factory takes the source, `Ebl` returns `Cbd`, whose `En$` fills a list of strings; its
draw method `Fm2` draws them as a generic string list.

JSON and YAML:

| offset | quote |
| --- | --- |
| 722569 | `if(a.ca3===null){d=a.bGM.bH$;` |
| 722623 | `H(H(H(e,E(1693)),b),E(1694));e=B4(d,CH(e));f=U9(BkS(14));B3();(Js(C_(e,f,CF,HB(a)),5.0,2.0)).cC(c);` |
| 2858241 | `"cC",M(D$3),` |
| 3033485 | `"Your data does not sound like "` (pool string 1693) |

The draw method `D$3` of the data diagram, when the parsed data is null, joins the sentence with the
kind's name and draws it with the generic block `C_`.

EBNF:

| offset | quote |
| --- | --- |
| 1564066 | `ASZ=(b,c)=>{let d,e;d=K(KH,1);d.data[0]=E(4623);e=PB(d);B3();return C_(e,b,CF,c);};` |
| 3254550 | `Syntax error!` (pool string 4623) |
| 1388126 | `return A8w(ASZ(D0(B0(B1(a.bGM),Byg()),a.bGM.bGN),a.bGM),null);` |
| 2056674 | `c=ASZ(f,b);}` |
| 2056965 | `c=ASZ(f,b);}` |
| 2058069 | `A87(e.bJk)!=1?ASZ(e.b_l,e.bY1):Cpw(` |

`ASZ` returns the generic block `C_` holding "Syntax error!"; it is called where the rule list is
empty (1388126) and where a rule fails to parse (the three other offsets).

The bundle's text holds 20 `createElementNS`, one `createProcessingInstruction` and no
`createComment`.

## R5: stability

- Between the two invocations of the probe that `run.sh` makes, all eleven result files are byte
  identical.
- Within one invocation the two corpus runs differ in 86 of 2752 renders: 84
  `theme_<theme>_fail_banner` (42 themes, 2 modes), where only a text differs ("Assumed diagram
  type: class" against "sequence": the engine's answer depends on what it drew before), and
  `r3_font_attribute` in 2 modes, where a title's `x` differs (18.22 against 16.72: the engine's
  measuring canvas keeps an earlier font). No other render differs outside the text of `<text>`. No
  candidate verdict rests on `r3_font_attribute`.
- HTML export: 40 batches, 5432 pictures, none differs from the preview. The 18 include cases are
  not part of the export comparison.

This matters for any future signal: the engine keeps state between renders.

## R6: from the SVG alone

No candidate used the kind or the source. The `plantuml-src` instruction holds lines of the source;
a test that reads it decides from the source again, which R3 and R6 exclude.

## Seen outside the SVG (recorded, not used)

Two stored reports hold what a draw showed outside the SVG, each source drawn by the engine alone
in a fresh page, in the light mode:

- `out/outside.json` (the probe), 14 sources: `base_<kind>`, `k148c_empty_{variable,log}`,
  `valid_{uml,json,yaml,ebnf,creole}`, `twin_banner`, `twin_ebnf`;
- `out/start-kinds-outside.json` (`analysis/explore.mjs`), the 78 sources of the start kinds run:
  49 start words in the plain form and 29 in the `explain` form.

What they show, for these sources:

- Each one answered with an error picture was answered through `onSuccess`: the five reference
  failures, the two empty diagrams of `out/outside.json`, and the 31 sources of the start kinds run
  answered with the unsupported picture.
- The new window globals after a draw are `_measureCanvas` and `_measureCtx`, and no other. Each of
  the 14 draws of `out/outside.json` added both, failures and drawings alike. In the start kinds
  run, 49 of the 56 draws answered through `onSuccess` added both; the other 7, which gave an empty
  `explain` picture, and the 22 answered through `onError` added none.
- Console: one message in the two reports, from `k148c_empty_log`:
  `error: [Log] [From textarea (line 3) ]`, the text its `!log` line writes. No other source of
  either report wrote to the console or raised a page error.
- `onError` answers "Unsupported diagram type" for 19 of the 49 start words tried in the plain
  form, and "wip" for `explaincreole`, `explainjson` and `explainyaml`.
- The engine reads `globalThis.PLANTUML_DEBUG` (offsets 62176 and 89567) to log debug lines to the
  console. The probe did not set it.

## The `@start` kinds

The engine's start word detection (`Foz`, offset 126481, called by `BcZ`, 126261) knows 29 words,
pool strings 231 to 259 (`"start","bpm",...` at offset 3012264). Its caller `Ebl` (offset 99276)
also reads the form `@startexplain<word>`. All 29 words were tried in both forms, with 20 other
words (`out/start-kinds.txt`).

- **Drawn (14):** chart, creole, ebnf, gantt, json, mindmap, nwdiag, packetdiag, project, regex,
  salt, uml, wbs, yaml.
- Unsupported picture (15 of the 29): board, bpm, chen, chronology, crash, def, dot, files, flow,
  git, hcl, latex, math, sprites, wire; also `gitgraph`, which begins with `git`.
- `onError` (19 other words): activity, blockdiag, bytefield, c4, component, ditaa, jcckit, network,
  pie, rackdiag, run, seqdiag, sudoku, timing, toml, tree, webp, xearth, zed.
- **`explain` forms drawn (11):** a listing of the source lines with a sentence each for ebnf,
  mindmap, regex, uml; an empty picture (0 by 0, no element but `<defs/>` and one empty group) for
  chart, gantt, nwdiag, packetdiag, project, salt, wbs. The page shows all eleven as rendered.
- `explain` forms answered otherwise: `onError` for creole, json, yaml; the unsupported picture for
  the other 15. A failing `@startexplainregex` answers the banner picture (`s1_explain_regex`).

## What the delivery CR must build (verdict "none")

As the specification states it:

- The recognition is frozen as it is. One comment sentence above `ENGINE_MESSAGES` in
  `src/page/modules/plantumlDiagram.ts` points to DIAG-032.
- DIAG-032 gains a Known issue: the engine writes no mark in its SVG that tells an error picture
  from a drawing (in short: failed and drawn pictures alike have no `data-*`, `class` or `id` on
  the root, one empty `<defs/>`, no comment and one `plantuml-src` instruction, which encodes lines
  of the source and is empty for an empty failed diagram. For one failure of each kind, JSON and
  YAML counted apart (`base_banner`, `base_unsupported`, `base_json`, `base_yaml`, `base_ebnf`), a
  diagram the engine draws gives an SVG that differs only in that instruction (JSON, YAML, EBNF),
  or in that instruction and the text of `<text>` (banner, unsupported). A mark outside those two
  that every failure of a kind carries is on that failure, so on that drawing too). The failure
  cases recognised are exactly those S8 lists. Any other failing picture counts as drawn.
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
