Head: e9223d00f41b53b715ccad61ad6372981fde107f

# CR-525 verification (investigation only: no PR, no commit, no pushed head)

Verifier: judged at e9223d00f41b53b715ccad61ad6372981fde107f for every claim below (the worktree
`batch-11-CR-525` HEAD, `git rev-parse HEAD` printed that SHA before, between and after the runs).
`<CR>` is this CR's folder; `<V>` is `<CR>/work/verifier`. Raw logs and outputs are under `<V>/evidence`,
`<V>/run1`, `<V>/run2`, `<V>/run3`; my scripts are `<V>/own-analysis.py` and `<V>/coverage-check.py`.
Plan followed: `<CR>/work/evidence-plan.md`, against the specification's "Evidence (acceptance)".

## C1. Clean start; the probe's `run.sh` runs again and gives the record's results (plan 1, 6)

Before: `git status --porcelain | wc -l` printed `0`; `rm -rf out/cr525` (git-ignored) done first.

Command (from the worktree root): `bash "<CR>/work/coder/probe/run.sh"`
Output (`<V>/evidence/run1-record.log`, whole):

```text
type check of the probe: exit 0
probe into out/cr525/results: exit 0 (cases 1421; renders per run 2842; differ between runs 84; export pictures differing 0; mismatches 14)
probe into out/cr525/results-b: exit 0 (cases 1421; renders per run 2842; differ between runs 84; export pictures differing 0; mismatches 14)
both invocations: same results.json          (also: analysis.json summary.txt counts.json coverage.json mismatches.txt twins.txt outside.json repeat-and-export.json candidates.tsv pictures.jsonl.gz: all "same")
against the record: same results.json        (also the other ten files: all "same")
banner	fails R1	220      banner	fails R2	109     banner	fails R3	4
ebnf	fails R1	817      ebnf	fails R2	60
json	fails R1	175      json	fails R2	71
unsupported	fails R1	118  unsupported	fails R2	101  unsupported	fails R3	14
yaml	fails R1	175      yaml	fails R2	71
exit 0
```

PASS: 22 lines "same" (11 between the two invocations, 11 against `work/coder/out/`), no `DIFFERENT`, no
`NOT REFUTED` line, no `git status --porcelain` line after the totals, exit 0. The per-kind verdict totals are
the record's ("none left").
After the run and after every later run: `git status --porcelain | wc -l` printed `0` (the probe wrote only
to the ignored `out/cr525/`).

## C2. The probe itself (not only its stored output) decides "none": my own analysis of the 2842 pictures (plan 1, 5)

Command: `python -I -B <V>/own-analysis.py out/cr525/results` (my own mark extraction: element, parent>child,
attribute names, name=value, per element and on any element, counts, element order, depth, PI target; the
text of `<text>` and the PI content are excluded; not the probe's candidate code). Output: `<V>/run1/own-analysis.out`.

```text
renders 2842 cases 1421     fail renders not an error picture / drawn renders that are one: [] 0
kind banner: ... marks every failure shares: 81; drawings (C-drawn) carrying all of them: 0
   single marks shared by all failures of the kind and carried by no C-drawn render: 4  [stroke=#33FF02, y=110, text@y=110, text@y=78]
   twins (drawn sources imitating) carrying all of them: [twin_banner@dark, twin_banner@light]
kind unsupported: ... marks shared 84; C-drawn carrying all: 0; single marks carried by no C-drawn: 15 (x=177.52, y=86/142/156/170/184, count:text=15, element sequence, ...)
   twins carrying all of them: [twin_unsupported@dark, twin_unsupported@light]
kind json:  marks shared 46; single marks carried by no C-drawn render: 0 ; kind yaml: same, 0
kind ebnf:  marks shared 38; drawings carrying all of them: 922 renders; single marks carried by no C-drawn render: 0
twin banner/unsupported light/dark: equal to base_<kind> outside the plantuml-src content and the text of <text>: True
twin json/yaml/ebnf light/dark: equal to base_<kind> outside the plantuml-src content: True
```

So (my own extraction, same result as the record's table and `candidates-totals.txt`): for JSON, YAML and EBNF no
mark, set or absence of marks of the SVG is carried by every failure of the kind and by no drawing; for banner and
unsupported the only candidates are four and fifteen marks that are a colour, positions and a count of texts, and
a drawn source (a mind map) carries each of them. R2/R3 fail for them.

## C3. Twins are real drawn diagrams, and each equals a failure outside the instruction and the `<text>` text (plan 5)

Command: python on `out/cr525/results/results.json` (`<V>/run2/results-extra.json` holds a copy):
`twin_<kind>@light|dark`: `state rendered`, `truth twin` for the 5 kinds, both modes (10 renders): the page
answers `rendered` (not `error`). The twin sources are in `corpus.ts` ("Twins"; `twin_ebnf` is
`@startcreole` + `<font:sans-serif>Syntax error!</font>`). Equality outside PI (and `<text>` text for banner and
unsupported) from C2: True for all 10 pairs.
PASS: the failing criterion of the record is true on the case shown.

## C4. Corpus coverage checked row by row against DIAG-032 at the commit (plan 2)

I read `requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-032.md` at HEAD myself: S8 rows are lines 123 to
135, Known issues on the word count are lines 144, 145, 147, 148, 149, 150 (`grep -n "" ... | sed -n 119,152p`);
the row numbers in the record's table match. Line 148 holds no sentence on an include (`sed -n 148p ... | grep -ci
include` prints `0`), so the include clause of the specification does not apply, as the record says.

Command: `python -I -B <V>/coverage-check.py <V>/run2/results-extra.json` (extra_ cases ignored). Output
(`<V>/run1/coverage-check.out`), main lines:

```text
cases: 1421 | themes in results: 44 | engine: version 1.2026.9 sha256 21c049ce... | commit: e9223d00f41b53b715ccad61ad6372981fde107f
per group/kind (per mode): drawn 752; fail banner 110, ebnf 132, json 159, unsupported 138, yaml 102; r3 23; twin 5
row 123 6/6 | 124 16/16 | 125 6/6 | 126 3/3 | 127 chars U+0001..U+0020 31/31, comment 3/3, words 8/8, not-start 13/13 | 128 24/24
row 129 2/2 | 130 85/85 | 131 15/15 | 132 places missing from corpus: [] ; hand/style 20/20 | 133 5/5 | 134 5/5 | 135 12/12
KI148 a..k 64/64 | KI149 37/37 | KI145 drawn forms 16/16 | KI150, KI144 3/3 | valid per start kind 14/14
fixture entries: 77 (fail 49, drawn 28) | chtfail: 48 | chtdrawn: 26
themes: 44 | cases per theme (min,max): 16 16 | themes with cases: 44
theme case kinds: fail_{banner,unsupported,json,yaml,ebnf} 44 each, inside_unsupported 44, drawn_{uml,json,yaml,ebnf} 44 each, writes_* 44 each, empty 44
```

Independent counts: fixture `python -I -c` on `syntax-error-pictures.json`: 77 entries, `error` 49, `rendered` 28;
`awk` on `test/page/plantumlErrorPicture.test.ts` lines 28-88 and 89-127 (`grep -c '^  \["'`): 48 FAILED, 26 DRAWN.
Both are read from the repository by `corpus.ts`, so the corpus cannot drift from them.
Every fail render is an error picture of its kind and every drawn render a drawing: `own-analysis.py` line
"fail renders not an error picture / drawn renders that are one: [] 0" (all 2842 renders).
Start kinds (plan 2, one drawn per `@start` kind), commands of the record:
`python -I -B <CR>/work/coder/analysis/start-kinds.py sources ...; node .../explore.mjs ...; python ... summary ...;
cmp out/cr525/start-kinds.txt <CR>/work/coder/out/start-kinds.txt; cmp out/cr525/kinds/outside.json
<CR>/work/coder/out/start-kinds-outside.json` gave `pipeline exit 0`, `start-kinds.txt: same`, `outside.json: same`
(`<V>/evidence/start-kinds.log`).
PASS.

## C5. Candidates the specification lists were all examined (plan 5)

`awk -F'\t' 'NR>1{print $2}' candidates.tsv | sort | uniq -c`: comments and processing instructions 10; data-*,
class, id 31; defs 46; group structure and element order 250; other attributes and style 1422; root attributes
193. Verdicts column: `fails R1` 1522, `fails R2` 412, `fails R3` 18, `NOT REFUTED` 0.
My own scan of the 2862 pictures of a later run (every `<svg>` string): comments `0`, CDATA `0`, `<defs>` with
content `0` (all carry `<defs/>`), PI other than `plantuml-src` `0`, `data-`/`class`/`id` on a root `0`.
The PI content is the PlantUML-encoded source (`<V>/evidence/pi-sample.txt`: base_ebnf `SoWkIImgIKtAI-...`,
differing per source), so reading it is reading the source (R3, R6).
PASS.

## C6. My own sources, failed and drawn, not in the corpus, through `--extra` (plan 3)

Files: `<V>/evidence/extra-verifier.json` (25 sources) and `<V>/evidence/extra-verifier-2.json` (10). Commands:
`bash <CR>/work/coder/probe/run.sh --extra <abs path>` for each; both: `type check ... exit 0`, two probe exits `0`,
11 files `both invocations: same`, `export pictures differing 0`. Results: `<V>/evidence/extra-results.txt`,
`<V>/evidence/extra2-results.txt`.

Failed (page state `error`, engine drew the error picture of its kind, both modes):
banner 4 (`v_fail_banner_1..3`, `w_fail_banner_1`); unsupported 4 (`@startdot`, `@starthcl`, `@startflow`, `@startgit`);
JSON 4 (`v_fail_json_1..3`, `w_fail_json_1`); YAML 4 (`v_fail_yaml_1`, `w_fail_yaml_1..3`); EBNF 4 (`v_fail_ebnf_1..3`,
`w_fail_ebnf_1`).
Not failures: `v_fail_yaml_2` and `v_fail_yaml_3` (my guesses) were drawn by the engine (`page_state=rendered`,
"not the expected error picture"); the probe reported them as `[EXTRA]` mismatches, 4 renders. I count them as
drawn YAML, not as failures; the verdict is unaffected.
Drawn (state `rendered`, engine drew a drawing, both modes): banner/uml 2 (one with the banner sentence in a title),
unsupported kind 2 (the unsupported sentence in a mind map root and in a note), JSON 2 (one writes "Your data does not
sound like JSON data" as a value), YAML 2 (one writes the YAML sentence), EBNF 2 (one writes "Syntax error!" as a
terminal), a salt with both sentences, two creole texts.

Against the verdict "none":
- R1 attempt (a single-kind predicate that holds for all failures, mine included): `own-analysis.py` on the run
  with my extras (`<V>/run2/own-analysis.out`, `<V>/run3/own-analysis.out`): banner failures 222-226 renders, the same
  4 marks shared by all and by no C-drawn render; unsupported 278-282, the same 15 marks; JSON, YAML, EBNF: 0 marks
  carried by every failure and by no drawing. So the only survivors are the colour/position/count marks of banner
  and unsupported, the ones C2 shows a drawn mind map carries: R2/R3 fail. None of my drawn sources carries them.
- R2/R3 attempt (a drawing that carries the signal): `extra_w_drawn_creole_ebnf` (my source, two lines
  `<font:sans-serif>Syntax error!</font>`) is `rendered` and its SVG is byte-identical, outside the `plantuml-src`
  content, to the SVG of `fix_04` (a real EBNF failure with two unreadable rules, state `error`) in both modes
  (`<V>/evidence/extra2-results.txt`, last block: `extra_w_drawn_creole_ebnf@light == ['fix_04@light']`, `@dark`
  too). So a drawing I wrote, apart from the record's twin, equals a failure picture. My `w_drawn_creole_yaml`
  did not reproduce a YAML failure (spacing differs); the record's `twin_yaml` (C3) does.
- My failures that equal corpus failures outside the instruction: `extra_w_fail_json_1 == base_json` and 13
  others, `extra_w_fail_yaml_1..3 == base_yaml`, `extra_w_fail_unsup_1 == s2_git`: the picture is the same whatever the
  source, as the verdict assumes.
PASS: no source of mine contradicts "none".

## C7. Run-to-run (R5) and export (plan 4 for R5, kept for R5 even though no signal is claimed)

Log line of each of the 6 probe invocations I ran (2 per `run.sh`, 3 `run.sh` runs): `differ between runs 84; export pictures differing 0`; the 11
files are the same between the two invocations of each `run.sh`. 84 of 2842 renders differ between the two corpus
runs, as the record says (82 `theme_<theme>_fail_banner` text, 2 `r3_font_attribute`). The record states this
(`## R5`), it does not use R5 for the verdict. PASS (as recorded).

## C8. Mismatches: Known issue 148 against what the engine and page answer (plan 2, Known issues checked against the file)

`out/cr525/results/mismatches.txt` (run 1; 14 lines, same in the record): `k148d_banner`, `k148e_ebnf_comment`,
`k148e_ebnf_terminal`, `k148e_ebnf_title`, `k148f_banner`, `k148f_unsupported`, `k148k_banner`, both modes, "page
state error, expected rendered". Each case's form appears in line 148 of DIAG-032 at HEAD (data or rule that
fails; after the line where the engine stopped; on the `@start` line; link tooltip). The record reports them as a
tension for the delivery CR and does not hide them. PASS.

## C9. Record names version and commit, no personal path (plan 7)

`engine {'version': '1.2026.9', sha256 '21c049ce...'}`, `commit e9223d00f41b53b715ccad61ad6372981fde107f` in
`results.json`; the record names both (lines 34-39). `Grep` for `gaeta|Users[\\/]|C:[\\/]|/home/` in the CR's
`evidence/`: `No matches found`. The record's check script: `python -I -B <CR>/work/coder/analysis/check-record.py`
last lines `words and numbers of the list: 545; pinned texts: 218 checked, 25 wording only` and `failed checks 0`
(`<V>/evidence/check-record.log`). PASS.

## C10. Worktree unchanged (plan 6) and scope

After every probe run and after the `start-kinds` and `check-record` commands: `git status --porcelain | wc -l` -> `0`;
`git rev-parse HEAD` -> `e9223d00f41b53b715ccad61ad6372981fde107f`. `git status --porcelain --ignored` before the
first run listed `.venv/`, `node_modules/`, `out/` as ignored only. No PR exists, so the PR description claims and
`just preflight` do not apply (specification, last line of "Evidence (acceptance)"). No R4 claim to check: no
signal is claimed and the record says so (`## R4`).
PASS.

## Minor notes (not failures)

- The record's wording "text taken from the source" for the `plantuml-src` instruction is its encoding of the source
  (sample in `<V>/evidence/pi-sample.txt`); the inspector listed it. It does not change a claim.
- Two of my YAML guesses did not fail in the engine (C6): a hint that the engine tolerates tab-indented nesting
  and a flow value with a second colon, not a finding about the signal.
- The 84 R5 differences and the line 148 tension are recorded, not decided, as the coder's hand-over says.

## Verdict

All claims PASS at e9223d00f41b53b715ccad61ad6372981fde107f: the probe is reproduced byte for byte against the
record, my own analysis and my own sources agree with the verdict "none", the corpus covers DIAG-032's S8 rows and
Known issues at that commit, the worktree stays clean.

VERIFIED
