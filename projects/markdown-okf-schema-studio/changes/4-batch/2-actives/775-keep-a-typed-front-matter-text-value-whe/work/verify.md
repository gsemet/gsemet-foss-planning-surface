# CR-775 verification

Result: VERIFIED (Windows only)
Head: 622a1eab895acd4e50d46cad344cbef8cc16cb09
open: none (no claim failed or UNVERIFIED)
Note for the Driver: the forge is red at this head (`visual-3`, then `checks`), in a test that never reaches the changed code; see claim 8.

## 1. Base reproduces the loss (real VS Code)

Judged 76eab682b24606a7fd77b247fef72fecc8a866c2. `node verifier/drive.mjs ... before` (`verifier/flow-before.txt`):

```
title after Enter and Ctrl+S   | - ["title: Release notes"] + ["title: Fix for bug"]
summary after Enter and Ctrl+S | - ["summary: Short text"] + ["summary:","  Step 1: install"]
owner after Enter and Ctrl+S   | - ["owner: Bob"] + ["owner: |","  [draft] Ann"]
version after Enter and Ctrl+S | - ["version: \"1.0\""] + ["version: 2"]
```

## 2. At the head each text is saved as typed (real VS Code)

Judged 622a1eab. Same script, `after` (`verifier/flow-after.txt`); the editor closes on Enter.

```
title   | + ["title: \"Fix for bug #12\""]
summary | + ["summary: \"Step 1: install\""]
owner   | + ["owner: \"[draft] Ann\""]
version | + ["version: \"2.0\""]
version opened and Enter with no change | - [] + []
title typed, Ctrl+S with no Enter       | + ["title: \"Ctrl S #1\""]
summary typed, then a click outside     | + ["summary: \"blur: #2\""]
owner two lines, Shift+Enter, Ctrl+Enter| + ["owner: \"line one\\nline #two\""]
```

Observation, not a failed claim: the two-line value was typed over a quoted scalar and was written as a quoted scalar with `\n`, not as a literal block; FM-025 says "as a YAML literal block". Over a plain scalar it is a literal block (claim 3, `two\nlines` -> `title: |-`). The value reads back exactly, and `src/core`, which chooses the style, is not changed by this CR.

## 3. Other YAML-looking texts are kept

Judged 622a1eab. `node verifier/roundtrip-probe.cjs <worktree> work/scratch` (compiled core, the message the text box posts, no schema): `cases 29 not kept 0` (`verifier/roundtrip-head.txt`): `{a: 1}`, `- item`, `true`, `null`, `123`, `*alias`, `!tag x`, quoted, padded, two lines and others read back as the same string; the YAML comment on the line stays.

## 4. A test fails on the base for each case and passes at the head

The way out applies: the CR adds these tests; one test file, no suite.
Judged 622a1eab: `node scripts/node-test.mjs verifier775 out/test/page/fmtableReqFrontmatter.requirements.test.js`: `tests 29, pass 29, fail 0`, exit 0 (`verifier/test-head.txt`).
Judged 76eab682 with the head's test file copied in (then restored): `pass 24, fail 5`, exit 1 (`verifier/test-base.txt`). The five failures are the five typed-text cases, on the loss itself:

```
Fix for bug #12 : actual 'Fix for bug'
Step 1: install : actual { 'Step 1': 'install' }
[draft] Ann     : Invalid YAML value: Unexpected scalar at node end
2.0             : actual 2
undeclared field in a schema document, Fix for bug #12 : actual 'Fix for bug'
```

## 5. Arrays and objects keep their editor; numbers and empty values too

Judged 76eab682 and 622a1eab, same script, identical lines in both flows:

```
meta  {"tag":"TEXTAREA","value":"team: docs\n","textValue":false}   YAML box
tags  {"controls":3,"tag":"INPUT","label":"List item 1"}           list item editor
count {"tag":"TEXTAREA","value":"3\n","textValue":false}           YAML box
note  {"tag":"TEXTAREA","value":"null\n","textValue":false}        YAML box
after opening and escaping meta, tags, count, note | file - [] + []
```

The request says arrays and objects keep the YAML editor; an array without a schema opened the list item editor before the change too, and still does.
Known gap confirmed at 622a1eab: `note:` (empty), `Step 1: install` typed, Ctrl+Enter writes `  Step 1: install` under `note:`, a mapping. Recorded by the Driver's decision and in FM-025.

## 6. The requirement is updated

Judged 622a1eab. `git diff origin/main...HEAD`: FM-025 description and normative text name a string in a field with no declared type, S6 narrowed to values that are not text, S8 added with the four cases and the schema one, two known issues, index and `requirements/tiers/log.md` entry, CHANGELOG line, `@implements_req` and `@tests_req ...#S8` markers. `requirements-lint` and `check-markers` passed in the gate (claim 8).

## 7. The changed real-window scenario passes

The way out applies: the CR edits `scenarioFlushFrontmatterKeptAsTyped`, which no PR job runs.
Judged 622a1eab: `STUDIO_REAL_INPUT_SCENARIO=stress STUDIO_STRESS_SCENARIOS=flush-frontmatter-typed STUDIO_STRESS_REPEAT=1 node out/test/integration/run-tests.js --trusted-only`: `PASS stress 1/1 flush-frontmatter-typed (5106 ms)`, exit 0 (`work/gates/verifier-stress-flush-frontmatter-typed-622a1ea.txt`).
My first try named the scenario directly; the runner does not know that name alone and ran the whole real-input list (`work/gates/verifier-flush-frontmatter-typed-622a1ea.txt`, exit 1). The frontmatter steps it reached passed; it stopped at `enter-continues-list` (block editor of a list) with `Target page, context or browser has been closed`. Cause not investigated; that step does not open a front matter editor.

## 8. Gates and forge checks

Judged 622a1eab. Driver's note `before first push at 622a1ea: just check: pass`; log `work/gates/check-622a1ea.txt`, first line `check: format passed (0.5 s)`, last `check: passed`.
`gh pr view 945 --json headRefOid,statusCheckRollup`: head 622a1eab. SUCCESS: static, static-unit, static-windows, static-windows-unit, security, viewer-graph, embed, visual, visual-2, visual-4, equality (1-4), report. FAILURE: `visual-3`, `checks`. SKIPPED: integration, acceptance, stress, perf and release jobs.
`visual-3` (run 53298454216, job 165058677374, log `work/scratch/visual-3-622a1ea.log`): one failure, walk `text typed just before a link, Back or another document is saved before the preview leaves`, `Timed out after 30000 ms waiting for edit mode on` at `clickEdit`.
Not reached by this change: the only product file changed is `src/page/features/frontmatterValueEditor.ts`; its function is called only from `frontmatterEditor.ts:344` when a property cell is opened, and `test/walks/editing.test.ts` lines 183-224 click Edit, paragraphs, a link and Back, never a property cell. The last main CI run (53278614969, 76eab682) is green, so I read it as intermittent; I did not re-run it (the Driver's check). It must be green before the PR is ready.

## Images

Judged 622a1eab (after) and 76eab682 (before). Each of the 10 PNG files in `verifier/evidence/` was opened after its last capture: webview only, made-up names (Bob, Ann), no username, no home folder, no path. Pairs and what they show: `verifier/evidence/before-after.md`.
