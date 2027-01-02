# Record that PlantUML's SVG has no failure mark in its requirement

Short name: `puml-verdict`. Destination: running batch batch-16. Spec critic: no (documentation of
one requirement).

## Goal

The built-in PlantUML engine answers a source it cannot draw with a picture of its own error. The
Studio recognises that picture by the words it writes. CR-525 looked for a more reliable signal in
the engine's SVG and found none.

The requirement does not say so yet, so the same search could be started again. One of its known
issues also says that seven failing diagrams count as drawn, while the Studio reports them as failed.
After this change, the requirement states the verdict and matches what the Studio does.

## The requirement is now DIAG-008

The request says "DIAG-032". The requirements were renumbered on 2026-12-16
(`requirements/id-mapping-2026-12.md`):

| In the request | Today |
| --- | --- |
| SwRS DIAG-032 | `SwRS-MDOKFSTUDIO-DIAG-008`, "The built-in engine refuses a URL, a library or too large a source" |
| DIAG-032 line 148 | line 150 of the DIAG-008 file, same text |
| engine 1.2026.9 | the investigation's engine; the Studio now bundles `@plantuml/core` 1.2026.10 |
| `2-backlog/P3/525-…/evidence/` | `changes/6-trash/261206-1615-525-detect-a-failed-built-in-plantuml-diagra/evidence/` |

Today's `SwRS-MDOKFSTUDIO-DIAG-032` is about broken Excalidraw scenes. **Do not edit it.**

## What changes

### 1. `requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-008.md`, section "Known issues"

Line numbers are those of `main` at `ea6babe6`. The texts below are proposals: the wording may be
improved, the facts may not change. A requirement names no change request, so CR-525 is not
mentioned here.

**a. The verdict: a new known issue after line 146** (the one that begins "The error pictures are
recognised as the bundled engine").

> - Known issue: The engine writes no mark in its SVG that tells an error picture from a drawn
>   diagram, so the recognition by the words of the error picture stays. This was examined with
>   @plantuml/core 1.2026.9 and not repeated with a later release: for one failed source of each
>   message (the banner, the unsupported kind, JSON, YAML, EBNF), light and dark, the engine draws
>   another, valid source into an SVG that differs from the error picture only in the plantuml-src
>   processing instruction, which holds an encoding of the diagram's source, and, for the banner and
>   the unsupported kind, in the words of its texts.

- The instruction holds the source's **encoding**, not its text. This is the first gap of the request.
- Leave out two sentences that CR-525 proposed: "The failure cases recognised are exactly those S8
  lists. Any other failing picture counts as drawn." The seven cases of part b contradict them.

**b. Line 150, narrowed** (the known issue that begins "A failed diagram counts as drawn when its
source also writes its message"). Keep its text and add at its end:

> Some of these forms still end in the state error, because the picture writes the message more often
> than the source: for the banner, the message in the line that fails, on the @start line or in the
> link tooltip of a title; for a kind the engine does not support, on the @start line; for EBNF, in
> a rule, a title or a comment after the rule that fails.

The seven cases were measured with 1.2026.9. The requirement describes today's Studio, so check them
with the bundled engine before writing this text (see "Evidence"). If a case now counts as drawn,
leave its form out of the sentence and say so in the log entry.

**c. Output that varies: a new known issue after the verdict.**

> - Known issue: The engine's picture of one source can differ from one draw to the next. With
>   @plantuml/core 1.2026.9, 84 of 2842 renders differed when 1421 sources were drawn a second time in
>   another order, light and dark: 82 banner pictures under a bundled theme, where only the assumed
>   diagram type changed ("class", then "sequence") and the state stayed error, and the two renders
>   of one diagram with a malformed font name, whose title moved. The cause was not looked for.

The request allows either saying it or explaining it. This says it, because the investigation did not
establish a cause.

### 2. `requirements/tiers/log.md`

Add an entry under the date of the change, with its own `### Topic` heading. It gives:

- the reason: this CR, following the investigation CR-525;
- the two known issues added and the one narrowed in SwRS-MDOKFSTUDIO-DIAG-008;
- the result of the check of the seven cases, with the engine version;
- that no behaviour, statement, scenario or approved requirement changes.

Then run `just requirements-update` and commit what it generates.

### 3. The investigation record

`evidence/signal-investigation.md`, in CR-525's folder of the planning repository, has the same
mistake in its in-short text (line 493): the instruction "holds text taken from the source". It should
read "holds an encoding of the diagram's source". Lines 21, 338 and 433 say the same thing in other
words and get the same correction. The verdict does not change.

This file is not in the project's repository, so it is not in the pull request. It is not edited (`02-answers.md`).

## Decisions (from `02-answers.md`)

- 2026-12-23, the owner: this item joins batch-16, as documentation only, as the request says.

## Out of scope

- Any change to `src/`, `test/`, the fixture `syntax-error-pictures.json`, `docs/` or `skills/`.
- The recognition itself: the seven cases keep the state `error`.
- The statement, the scenarios and the other known issues of DIAG-008.
- Running the whole CR-525 investigation again with 1.2026.10, or looking for the cause of the 84
  differences.
- A `CHANGELOG.md` line: no `feat` or `fix`.

## Evidence

**1. The seven cases, with the bundled engine.** Draw them in the real preview page, light and dark,
the way `test/page/plantumlErrorPicture.test.ts` does (`openPreviewPage` of `test/page/chartPage.ts`),
and read `data-render-state`. The script is a throwaway and is not committed. Keep it and its output in
this CR's `work/` folder. The output names the engine version, the commit, and the state of each case
in both modes. Expected: `error` for all 14 renders.

Banner, in the line that fails:

```text
@startuml
this is not plantuml [From textarea (line 3) ] (((
@enduml
```

Banner, on the `@start` line:

```text
@startuml [From textarea (line 3) ]
Alice -> -> Bob
@enduml
```

Banner, in the link tooltip of a title:

```text
@startuml
title [[http://example.com{[From textarea (line 3) ]} t]]
Alice -> -> Bob
@enduml
```

Unsupported kind, on the `@start` line. CR-525 used `@startmath`, which 1.2026.10 now draws, so this
case uses `@startflow`, as the fixture does:

```text
@startflow Diagram not supported by this release of PlantUML Sorry, but the following directive
((((
@endflow
```

EBNF, in a rule after the one that fails:

```text
@startebnf
a = [ "x" ;
b = "Syntax error!" ;
@endebnf
```

EBNF, in a title after it:

```text
@startebnf
a = [ "x" ;
title Syntax error!
@endebnf
```

EBNF, in a comment after it:

```text
@startebnf
a = [ "x" ;
(* Syntax error! *)
@endebnf
```

**2. The text at the pushed head.** Read the DIAG-008 file and check that:

- the verdict, the narrowed line 150 and the 84 of 2842 renders are there;
- the verdict and the 84 renders name 1.2026.9 as the engine examined;
- the instruction is said to hold an encoding of the source;
- the exceptions added to line 150 are exactly the forms that gave `error` in point 1.

**3. The scope of the change.** `git diff --stat origin/main...HEAD` lists only files under
`requirements/`, and `SwRS-MDOKFSTUDIO-DIAG-032.md` is not among them.

**4. The checks.** `just requirements-lint` and `just preflight` pass.

## Open questions

None. The code comment at `src/page/modules/plantumlDiagram.ts:161` stays as it is.
