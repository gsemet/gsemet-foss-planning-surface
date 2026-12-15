# Restructure requirements: pure GFM scope, fewer scopes, one wording

Relayed on the owner's order from the Chief of Staff of a stray local planning folder (`.agents/changes/` of the repository, `4-batch/2-actives/101-restructure-requirements-pure-gfm-scope`); nothing here was ever run on this surface. Read the text below whole; the specification was written and critiqued there, judge it again before use.



## Intent

# Restructure requirements: pure GFM scope, fewer scopes, one wording

Reorganise the requirements base (requirements/) so that agents and humans can both exploit it.

Owner's request (summarised, French originally):
1. SwRS-MDOKFSTUDIO-GFM-040 (radio choice lists) is a custom extension, not GFM. The GFM scope must hold only what is valid GFM (compatibility with GFM). Everything else goes to another scope.
2. The GFM scope page of the requirements site has few StRS/SwRS. Is it because models are trusted to know GFM? Whatever the answer, be explicit about it: under GFM, only valid GFM.
3. Reduce the number of scopes. Example: there is a "table editing" scope but none for admonitions. Table editing should be reorganised into two scopes: gfm (what is GFM-compatible) and myst (the list-tables). Scopes are today the 16 e2e groups of test/shared/e2eGroups.ts: assess whether scopes should still mirror them.
4. No backward compatibility needed: IDs may be renumbered or renamed. The goal is a requirements base that agents and humans can both exploit.
5. Wording is inconsistent (title in the third person, description in the first person). The owner is not a specialist: propose a clear structure and guidelines (title / statement / rationale forms, wording rules, ID scheme, scope rules, what goes in a StRS vs a SwRS) so the base is clean and usable.

Constraints: the CR carries the update of requirements/guidelines; the @implements_req / @tests_req markers move with any renumbering (constitution, section 1).


## Answers

Short name: `req-restructure`

Audit: an Opus sub-agent audited requirements/ (read-only); its findings are in `work/audit-report.md`.

1. req-restructure-Q1: **Scope gfm.** B: `gfm` = the GFM spec (0.29) plus the extras GitHub documents (alerts `> [!NOTE]`, footnotes). Only the Studio's own inventions (radio lists, colour spans, ...) leave `gfm`, for a `markdown-extensions` scope. The owner's wish stays: `gfm` holds only what is GFM / GitHub-compatible, nothing custom.
2. req-restructure-Q2: **Scope shape.** A: about 12 scopes by product area (gfm, markdown-extensions, myst with code-blocks, diagrams, frontmatter, preview, editing, tables, review, workspace, trust, embed, delivery), decoupled from the 16 e2e groups (the groups stay for the visual scenarios).
3. req-restructure-Q3: **Table editing.** A: table *rendering* goes to the syntax scopes (pipe table to `gfm`, list-table and `{table}` to `myst`); table *editing* stays in a `tables` scope whose SwRS each name the form they cover ("for a pipe table", "for a list-table", "for any table form").
4. req-restructure-Q4: **Identifiers.** A: scripted rewrite with a clean start: retired requirements deleted (git keeps them), IDs restart at 001 per new scope, a committed old-to-new mapping table, every `@implements_req` / `@tests_req` / `@accepts_req` marker rewritten with its code or test; a dated one-time exception to constitution section 1 ("IDs are never reused") recorded in `requirements/tiers/log.md` and in the constitution; the 16 approved StRS need the owner's re-approval.
5. req-restructure-Q5: **Project requirements.** A: a `delivery` scope in okfreq (site, CI, release, skill, packaging), kept apart from the product area cards of the site.
6. req-restructure-Q6: **Split into CRs.** A: three sequential CRs: (1) guidelines (structure, wording, scopes, IDs) + new scopes + mechanical renumbering, checked before/after by `okfreq trace`; (2) rewrite of the texts under the guidelines, by batches of scopes if too big; (3) the home page CR (`home-page-radio-example-with-coloured-co`), which depends on (1).
7. req-restructure-Q7: **GFM conformance proof.** A: a separate small CR adds a fixed set of GFM spec examples (tables, strikethrough, autolinks, task lists, tagfilter) with the known deviations documented (no e-mail autolinks, tagfilter replaced by the sanitizer), linked to the `gfm` StRS. The structure CR only writes the note that the library is presumed conformant and lists the known deviations.
8. req-restructure-Q8: **Approved StRS (16).** A: the owner agrees in principle, as one batch: the PR lists them under "Approved requirements changed" and requests the owner's review, which concentrates on the mapping table and on the StRS whose meaning changes (for example StRS-GFM-002 is split). Authors set `approved_by` / `approved_at` per the project guideline.
9. req-restructure-Q9 then Q13: **System name in the statement.** The owner wants the long name, not "the Studio" nor "the extension": answer to Q13 was B, "Markdown OKF Studio" (without "-Schema"). Note for the spec: the product's official name in package.json and the README is "Markdown OKF-Schema Studio"; the recommendation was to use it. The spec-writer defines a glossary entry for the name used as the subject of every statement (StRS and SwRS) and flags the difference with the official name as an open point for the owner (a requirements-writing convention, not a product rename, unless the owner decides otherwise). Subject "the page" or "the host" only in a SwRS whose actor is the page or the host (protocol), defined in the glossary.
10. req-restructure-Q10: **Grammatical person.** A: nothing in the first person; the user need reads "A writer needs ... so that ..." (87 StRS reworded, 15 aligned), in the rewrite CR.
11. req-restructure-Q11 then Q14: **One behaviour per SwRS.** A: the description carries the main behaviour in a single SHALL (60 words at most); refusals, boundaries and failures are scenarios (GIVEN/WHEN/THEN with their kind), not extra SHALLs; two distinct behaviours make two SwRS. Checked by `just requirements-lint`: a warning in CR 1, blocking after the rewrite CR. (Owner's point, kept: scenarios are where the cases of one behaviour live.)
12. req-restructure-Q12: **Implementation details.** A: forbidden in a title or description (message names, attributes, pixels, milliseconds, code); they go in the verification notes; an automatic warning.

Companion CRs filed from this grill (Q6, Q7): `rewrite-requirement-texts-under-the-new-` and `gfm-spec-examples-as-evidence-for-the-gf`, both after this CR; the home page CR `home-page-radio-example-with-coloured-co` is after this CR too (its example id is renumbered here).
13. req-restructure-Q15: **Grilled enough** after the full restatement. Destination: running batch batch-01.
14. req-restructure-Q16: **Id tokens.** A: keep the tokens proposed by the specification (GFM, MDEXT, MYST, DIAG, FM, PREVIEW, EDIT, TABLE, REVIEW, WORK, TRUST, EMBED, DELIV), even where an old token is reused; history (log, changelog, release notes, issues) is read through the committed mapping, linked from the log and from `requirements/index.md`.
15. req-restructure-Q17: **Mixed GFM / Studio requirements.** A: split SwRS-GFM-009 (alerts + legacy `**Note**` form) and SwRS-GFM-016 (task-list checkboxes in list items + checkboxes elsewhere) in this CR, like StRS-GFM-002, so `gfm` is pure at merge; the Studio-only part goes to `markdown-extensions`.
16. req-restructure-Q18: **Plain CommonMark rendering.** A: the requirements of `rendering-core` that specify standard CommonMark rendering (for example SwRS-CORE-088, CORE-077 when it is about a table, blocks, inline code, long documents, CJK/RTL text) go to `gfm`, because the GFM spec is a strict superset of CommonMark; the coder lists each with its reason in the mapping.
17. req-restructure-Q19: **Title rules and actors.** A: adopt now, in the guidelines: a title is third person, present tense, subject first, no final period, 70 characters at most, no imperative, no bare noun phrase; a closed list of actors in the glossary (writer, reader, reviewer, agent, host application developer; maintainer only in `delivery`); an advisory check in the wording script (title length and imperative start), the rewording is the rewrite CR's.
18. Griller's decisions (routine gaps, said to the owner): (a) the system name "Markdown OKF Studio" is a writing convention defined in the glossary, with no product rename (owner's own choice at Q13, after the difference was shown); (b) sequencing: this CR runs first and alone among the CRs that touch requirements or markers; the three dependent CRs (rewrite, home page, GFM examples) wait for its merge; the script's `--apply-mapping` mode stays as a safety for any branch already in flight.
19. Griller's decisions after the second spec run (routine gaps): (a) only `one-shall` and `description-length` become blocking after the rewrite CR; `implementation-detail`, `title-length`, `title-imperative` stay advisory warnings; (b) the `gfm` part of SwRS-GFM-016 derives from the `gfm` part of StRS-GFM-002 (a `gfm` requirement derives from a `gfm` StRS), recorded in the mapping and the log.
20. req-restructure-Q20: **Ticking a checkbox from the preview.** C: split. Ticking a task-list item goes to `editing`; ticking a checkbox outside a list item goes to `markdown-extensions`. The owner adds: put the `relates_to` links properly (between the `editing` part, the `markdown-extensions` part, and the `gfm` task-list rendering requirement, in both directions where the schema allows it).
21. req-restructure-Q21: **Parents of the split SwRS-GFM-016.** A: the `gfm` part derives from the `gfm` part of StRS-GFM-002 (which gains only the task-list rendering); StRS-GFM-003 cites it through `depends_on`; the part outside list items stays under StRS-GFM-003.
22. req-restructure-Q22: **Fenced code blocks.** A: by construct: the rendering of fenced code blocks goes to `gfm`; the code directive (caption, file name, line numbers, emphasis) goes to `myst`; the coder lists each code-block requirement in the mapping with its reason (the copy button and the highlighting follow the construct they serve).
23. req-restructure-Q23: **Body structure of a requirement.** A: the guidelines also carry a "Structure" section: the sections of a StRS and of a SwRS in order and what each holds (the rationale included), every scenario has a kind, no use case diagram in a SwRS; the texts are aligned by the rewrite CR.
24. Spec critic run 1 (Fable): its findings are in `work/spec-critic.md`; items 1, 2, 3 and 10 were Q20 to Q23; the other six are fixes the writer applies in its next run. Spec critic: yes (the CR touches about 1,600 files, the constitution and many areas); it runs once.
25. Griller's decisions on the writer's third-run questions (routine gaps, said to the owner): (a) StRS-GFM-003 ("A writer toggles task checkboxes from the preview") goes to `editing` (it is the use case of ticking a checkbox: what the Studio does with a GFM construct); the `markdown-extensions` SwRS part (checkboxes outside a list item) derives from it across scopes; (b) StRS-CODE-001 is split like StRS-GFM-002 (it is not approved): a `gfm` StRS (highlighted and diff fenced code, the copy of the exact code follows its SwRS) and a `myst` StRS (the code directive: caption, file name, line numbers, emphasis), their derived SwRS divided between them; that makes five splits in this CR; (c) a SwRS gets no optional "Rationale" section: the rationale lives in the StRS section "Rationale and constraints"; the two SwRS that have a "Rationale" today are aligned by the rewrite CR (moved to the StRS or to the Verification notes); (d) until the home page CR replaces it, `EXAMPLE_SWRS_ID` names the `editing` part of the split SwRS-GFM-021 (the first part, which keeps the uuid and most scenarios).
26. Griller's decision on SwRS-CODE-039 (routine gap, said to the owner): it is split (a sixth split): S1 to S3 (line numbers by the Studio's setting, on any code block, plain fences included, which GitHub does not number) go to `preview` (a display setting of the content), derived from the `gfm` part of StRS-CODE-001 across scopes, so path S1 of that StRS still cites it; S4 to S6 (the options of the code directive) go to `myst`, derived from the `myst` part of StRS-CODE-001. The two parts `relates_to` each other, both directions. "Five splits" becomes "six" everywhere.


## Change specification (as written there)

# Restructure requirements: pure GFM scope, fewer scopes, one wording

Short name: `req-restructure`. First of three sequential CRs (Q6): this one; then
`rewrite-requirement-texts-under-the-new-` (the texts reworded under the new guidelines); then
`home-page-radio-example-with-coloured-co` (its example id is renumbered here). The small CR
`gfm-spec-examples-as-evidence-for-the-gf` (Q7) also comes after this one. This CR runs first and
alone among the CRs that touch requirements or markers; the three dependent CRs wait for its merge
(griller's decision 18b).

## Goal

The requirements base (`requirements/`) becomes one that a person and an agent can both use:

- the `gfm` scope holds only what is valid GitHub Flavored Markdown or documented by GitHub, and
  says so; the Studio's own syntax inventions (radio lists, colour spans, legacy bold alert
  markers, checkboxes outside list items, ...) leave it for `markdown-extensions`;
- 13 scopes by product area replace the 16 scopes copied from the e2e groups;
- each requirement has a clean identifier in its new scope, and every code and test marker, and
  every other citation outside the history files, follows;
- written guidelines say how a requirement is structured and worded (sections, title, statement,
  user need, scenarios, actors, what goes in a StRS and in a SwRS, scopes, identifiers), and a check
  warns about the rules a machine can see (one SHALL of at most 60 words; no implementation detail
  in a title or statement; title length and imperative start).

This CR moves, splits and renumbers; it does not reword the texts (that is the rewrite CR), except
the new texts the six splits need (StRS-GFM-002, SwRS-GFM-009, SwRS-GFM-016, SwRS-GFM-021,
StRS-CODE-001, SwRS-CODE-039; Q8, Q17, Q20, 25b, 26).

## Facts this specification relies on

From the read-only audit (`work/audit-report.md`, same CR folder) and a check of the repository on
2026-12-15 (`main` at `abe058dd`). Ids are `<tier>-MDOKFSTUDIO-<token>-<n>`, shortened here.

- 1,336 requirement files: 664 in force (648 `proposed`, 16 `approved`, all 16 approved are StRS),
  672 retired (606 `superseded`, 66 `deprecated`). No marker in `src`, `test`, `sphinx`, `scripts`
  or `skills` names a retired or unknown id. `requirements/config.yml` has no `retired_ids` list.
- In-force requirements cite retired ones in 4 authored `depends_on` (SwRS-TABLE-091 -> TABLE-102,
  THEME-016 -> THEME-013, TOOLBAR-054 -> TRUST-006, TOOLBAR-120 -> TRUST-006) and in the authored
  body of 13 requirements (StRS-MYST-015..018 -> StRS-MYST-001; SwRS-BLOCK-014, BLOCK-033, MYST-100
  -> BLOCK-258; DIAG-089 -> DIAG-101; LAYOUT-020 -> LAYOUT-018; CORE-080, CORE-082 -> StRS-GFM-001;
  THEME-001, THEME-016 -> THEME-013). `docs/VISION.md` cites the retired StRS-MYST-001 too.
- About 1,912 `@implements_req`, 7,404 `@tests_req` lines and a few dozen `@accepts_req` lines, in
  about 1,260 files. Besides the markers, ids appear in 8 other lines of `src` and 105 of `test`
  (comments, test titles, strings), in 43 lines of `docs/security-evidence.md`, in `CONTRIBUTING.md`
  (lines 618, 658, 768; line 538 speaks of scopes), in a comment of `.github/workflows/ci.yml`
  (line 802, SwRS-REVIEW-231), in `.agents/glossary/common.md`, `.agents/guidelines/ci.guidelines.md`,
  `.agents/guidelines/writing-skill-maintenance.guideline.md`, `docs/VISION.md`,
  `docs/how-we-test.md`, five `docs/demo-video/clips/*/clip.md`, `skills/review/` (SKILL.md,
  `scripts/comment.py`, `scripts/watch.py`), `skills/writing-for-markdown-okf-schema-studio/SKILL.md`,
  `requirements/guidelines/project.guidelines.md` and about 20 files of `scripts/`. `examples/` holds
  none. `.agents/changes/` is ignored by git.
- okfreq has no rename or renumber command; `id_policy: scope-prefix-sequence` puts the scope token
  in the id, so a change of scope is a change of id. `relates_to` is an authored field of every tier
  (`requirements/tiers/_schema/base.schema.yaml`), projected into the generated Links block; it can
  be written on both requirements of a pair.
- `requirements.guidelines.md` (okfreq's shared text) says to retire a published requirement with
  `okfreq archive` or `okfreq supersede`, never by deleting the file, and "Never delete a file
  without `okfreq retire`" (which refuses anything but a draft).
- `project.guidelines.md` ("Main paths of a StRS", "Scenarios of a SwRS"): scenario and path ids
  start at `S1` in body order, are never reused, and keep their id when another one is removed (gaps
  are allowed).
- Body sections today: every in-force StRS has Normative behavior, Preserved stakeholder intent,
  Rationale and constraints, Main paths, and 100 of 102 a Use case diagram; every SwRS has Normative
  behavior and Verification notes, 294 Related requirements, 72 Known issues, 2 a Use case diagram
  (wrong tier), 2 a "Rationale" (SwRS-REVIEW-231, SwRS-BLOCK-047); about 22 scenario headings have
  no kind; the order of Known issues and Related requirements varies.
- The scopes are coupled to the e2e groups of `test/shared/e2eGroups.ts` only by convention: the
  site takes area titles from `GROUPS` (`buildAreas` in `test/site/requirementsViewer/model.ts`),
  the acceptance files and the CI `acceptance` shards are named by group. The 563 visual scenario
  ids (`<group>/vNN-...`) are keyed by group.
- The `gfm` page of the site looks thin because it counts 32 retired SwRS (3 StRS and 9 SwRS are in
  force) and because the requirements specify only what the project adds to or changes in the
  parser (`myst-parser` on markdown-it), trusting it for the rest; this is written nowhere today.
- The product's official name (`package.json` `displayName`, README) is "Markdown OKF-Schema
  Studio".
- Mixed requirements in `gfm` today:
  - SwRS-GFM-009: GitHub alerts, plus the legacy `**Note**` form in S4, S5, one row of S6 and one
    row of S9 ("any alert type, a bold marker or a titled alert");
  - SwRS-GFM-016: task-list checkboxes in list items, plus checkboxes in paragraphs, table cells,
    directive bodies and admonition titles; derives from StRS-GFM-003;
  - SwRS-GFM-021: clicking a checkbox toggles one source character, for a task-list item (S1) and in
    a table cell (S2); S3 to S8 (uppercase marker, clicks that send nothing, host refusals, content
    patches, message validation, answer to a rejected message) hold for any checkbox;
  - StRS-GFM-002 (approved): README-style rendering, its statement also naming coloured spans.
- StRS-GFM-003 ("A writer toggles task checkboxes from the preview", `proposed`): its in-force
  derived SwRS are SwRS-GFM-016 and GFM-021; it lists SwRS-BLOCK-041 and BLOCK-058 in `depends_on`.
- SwRS-GFM-008 S2 keeps a single `~x~` pair literal; GFM 0.29 strikes text between one or two
  tildes.
- In-force `code-blocks` requirements: StRS-CODE-001 (highlighted, numbered and diff code),
  StRS-CODE-004 (copy the exact code); SwRS-CODE-001 (fenced code highlighted), 007 (font scale,
  box, long lines), 008 (diff blocks), 014 (code directive file name or caption), 017 and 019 (copy
  button), 039 (line numbers and emphasis), 040 (dark background in every theme).
- StRS-CODE-001 (`proposed`, not approved) covers fenced code, diff blocks and the MyST code
  directive in one statement; its path S1 "Read highlighted code" cites SwRS-CODE-001 and CODE-039,
  its path S2 "Review a diff" cites SwRS-CODE-008. SwRS-CODE-001, 007, 008, 014, 039 and 040 derive
  from it; SwRS-CODE-017 and 019 derive from StRS-CODE-004.
- SwRS-CODE-039 ("Code lines are numbered and emphasized") holds both constructs: S1 to S3 number
  any code block of two lines or more when the Studio's line numbers setting is on, plain fences
  included, which GitHub does not number (S1 nominal; S2 boundary: a single line is never numbered;
  S3: the numbers are never copied); S4 to S6 are the MyST code directive's options (S4: they win
  over the setting; S5: numbered and emphasized lines; S6 refusal: invalid values fall back). It
  derives from StRS-CODE-001 only.

## Decisions (from `02-answers.md`, all carried)

| Q | Decision | Where this specification applies it |
| --- | --- | --- |
| Q1 | `gfm` = the GFM spec 0.29 plus the extras GitHub documents (alerts `> [!NOTE]`, footnotes); only the Studio's own inventions leave it, for `markdown-extensions` | 1, 2, 5 |
| Q2 | 13 product-area scopes (gfm, markdown-extensions, myst with code-blocks, diagrams, frontmatter, preview, editing, tables, review, workspace, trust, embed, delivery), decoupled from the 16 e2e groups, which stay for the visual scenarios | 1, 7, 9 |
| Q3 | Table rendering goes to the syntax scopes (pipe table to `gfm`, list-table and `{table}` to `myst`); table editing stays in `tables`, each SwRS naming the form it covers | 2; the naming of forms is reworded in the rewrite CR |
| Q4 | Scripted clean start: retired requirements deleted, ids restart at 001 per new scope, committed old-to-new mapping, every marker rewritten; a dated one-time exception to constitution section 1 in `requirements/tiers/log.md` and the constitution; the 16 approved StRS re-approved | 3, 4, 10, 11 |
| Q5 | A `delivery` scope (site, CI, release, skill, packaging), kept apart from the product area cards of the site | 1, 7 |
| Q6 | Three sequential CRs; this one = guidelines + new scopes + mechanical renumbering, checked before and after by `okfreq trace` | the whole specification; Evidence 1 |
| Q7 | The GFM spec examples are a separate CR; this CR writes the note that the library is presumed conformant and lists the known deviations | 5, 7 |
| Q8 | The 16 approved StRS changed as one batch: the PR lists them under "Approved requirements changed" and requests the owner's review (mapping table, StRS whose meaning changes, e.g. GFM-002 split); authors set `approved_by` / `approved_at` | 11 |
| Q9 / Q13, 18a | Subject of every statement (StRS and SwRS): "Markdown OKF Studio", a writing convention defined in the glossary, no product rename; "the page" or "the host" only in a SwRS whose actor is the page or the host (protocol), both defined in the glossary | 5, 8 |
| Q10 | Nothing in the first person; the user need reads "A writer needs ... so that ..." (rewording in the rewrite CR) | 5 |
| Q11 / Q14 | The description carries the main behaviour in one SHALL of at most 60 words; refusals, boundaries and failures are scenarios with their kind; two behaviours make two SwRS; `just requirements-lint` warns in this CR, blocks after the rewrite CR | 5, 6 |
| Q12 | No implementation detail (message names, attributes, pixels, milliseconds, code) in a title or description; it goes in the verification notes; an automatic warning | 5, 6 |
| Q15 | Grilled enough; destination: running batch `batch-01` | - |
| Q16 | Tokens GFM, MDEXT, MYST, DIAG, FM, PREVIEW, EDIT, TABLE, REVIEW, WORK, TRUST, EMBED, DELIV, even where an old token is reused; history read through the committed mapping, linked from the log and from `requirements/index.md` | 1, 3, 10 |
| Q17 | SwRS-GFM-009 and SwRS-GFM-016 split in this CR, like StRS-GFM-002, so `gfm` is pure at merge; the Studio-only part goes to `markdown-extensions` | 2, 3 |
| Q18 | The `rendering-core` requirements that specify standard CommonMark rendering go to `gfm` (the GFM spec is a strict superset of CommonMark); the coder lists each with its reason in the mapping | 2 |
| Q19 | Title rules in the guidelines now (third person, present tense, subject first, no final period, at most 70 characters, no imperative, no bare noun phrase); a closed list of actors in the glossary (writer, reader, reviewer, agent, host application developer; maintainer only in `delivery`); an advisory check of title length and imperative start; the rewording is the rewrite CR's | 5, 6, 8 |
| 18b | This CR runs first and alone among the CRs that touch requirements or markers; the dependent CRs wait for its merge; the script's `--apply-mapping` mode stays as a safety for any branch already in flight | 3 |
| 19a | Only `one-shall` and `description-length` become blocking after the rewrite CR; `implementation-detail`, `title-length`, `title-imperative` stay advisory warnings | 6 |
| 19b, Q21 | The `gfm` part of SwRS-GFM-016 derives from the `gfm` part of StRS-GFM-002, which gains only the task-list rendering; StRS-GFM-003 cites it through `depends_on`; the part outside list items stays under StRS-GFM-003; recorded in the mapping and the log | 2, 10 |
| Q20 | Ticking a checkbox from the preview is split: ticking a task-list item goes to `editing`, ticking a checkbox outside a list item goes to `markdown-extensions`; `relates_to` links between the `editing` part, the `markdown-extensions` part and the `gfm` task-list rendering requirement, in both directions | 2, 3 |
| Q22 | Code blocks by construct: the rendering of fenced code blocks goes to `gfm`, the code directive (caption, file name, line numbers, emphasis) to `myst`; the copy button and the highlighting follow the construct they serve; the coder lists each code-block requirement with its reason in the mapping | 1, 2 |
| Q23 | The guidelines carry a "Structure" section: the sections of a StRS and of a SwRS in order and what each holds (the rationale included); every scenario has a kind; no use case diagram in a SwRS; the texts are aligned by the rewrite CR | 5 |
| 24 | Spec critic run 1: its fixes are applied in this specification | the whole specification |
| 25a | StRS-GFM-003 goes to `editing` (the use case of ticking a checkbox: what the Studio does with a GFM construct); the `markdown-extensions` SwRS part (checkboxes outside a list item) derives from it across scopes | 1, 2 |
| 25b | StRS-CODE-001 is split like StRS-GFM-002: a `gfm` StRS (highlighted and diff fenced code; the copy of the exact code follows its SwRS) and a `myst` StRS (the code directive: caption, file name, line numbers, emphasis), their derived SwRS divided between them (five splits, six with 26) | 1, 2, 3, 10 |
| 25c | A SwRS has no optional "Rationale" section; the rationale lives in the StRS section "Rationale and constraints"; the two SwRS that have one today are aligned by the rewrite CR (moved to the StRS or to the Verification notes) | 5; Out of scope |
| 25d | Until the home page CR replaces it, `EXAMPLE_SWRS_ID` names the `editing` part of the split SwRS-GFM-021 (the first part, which keeps the uuid and most scenarios) | 7 |
| 26 | SwRS-CODE-039 is split (a sixth split): S1 to S3 (line numbers by the Studio's setting, on any code block, plain fences included, which GitHub does not number) go to `preview` (a display setting of the content), derived from the `gfm` part of StRS-CODE-001 across scopes, so path S1 of that StRS still cites it; S4 to S6 (the code directive's options) go to `myst`, derived from the `myst` part of StRS-CODE-001; the two parts `relates_to` each other, both directions; six splits in this CR | 1, 2, 3, 5, 10; Evidence 4, 7 |

## What changes

### 1. Scopes (`requirements/config.yml`)

The 16 scopes are replaced by the 13 below, with these tokens (Q16). Each scope's `source_dirs` and
`test_dirs` are the union of those of the old scopes it takes requirements from, so no marker falls
outside its scope's directories (today every scope has `src`, `sphinx` / `test`, `sphinx/tests`;
`rendering-core` also has `skills`, `scripts`, `test/site`, `test/visual`, which `delivery`,
`preview` and `gfm` inherit as needed).

| Scope | Token | Holds | Does not hold | Takes from (old scopes) |
| --- | --- | --- | --- | --- |
| `gfm` | `GFM` | How the constructs of the GFM spec 0.29 (CommonMark included) and the extras GitHub documents (alerts, footnotes) render, fenced code blocks included | Any syntax GitHub does not render; editing behaviour; display settings of the Studio | `gfm` (part), CommonMark rendering from `rendering-core`, pipe-table rendering from `table-editing`, fenced code rendering from `code-blocks` (with the `gfm` part of StRS-CODE-001) |
| `markdown-extensions` | `MDEXT` | The Studio's own Markdown syntax inventions (radio lists, colour spans, legacy bold alert markers, checkboxes outside list items, ...) and their rendering and interaction | GFM and MyST constructs | `gfm` (part) |
| `myst` | `MYST` | MyST directives and roles, admonitions, figures, maths, list-table and `{table}` rendering, the code directive (caption, file name, line numbers, emphasis) | GFM constructs | `myst`, the code directive from `code-blocks` (with the `myst` parts of StRS-CODE-001 and SwRS-CODE-039), list-table / `{table}` rendering from `table-editing` |
| `diagrams` | `DIAG` | Mermaid, PlantUML, charts, Excalidraw, draw.io | - | `diagrams` |
| `frontmatter` | `FM` | The properties table, schema discovery and validation, field editors | - | `frontmatter-schema`, `frontmatter-editing` |
| `preview` | `PREVIEW` | The preview around the content: layout and width, theme and zoom, toolbar, outline, navigation, find, links, export, and the display settings of the content (for example the line numbers of code blocks by the Studio's setting) | Syntax rendering; editing | `rendering-core` (rest), `layout-width`, `theme-zoom`, `toolbar-navigation`, the setting part of SwRS-CODE-039 from `code-blocks` |
| `editing` | `EDIT` | Edit mode, block editors, write-back, edit bar, slash menu, palette modes and forms, ticking a checkbox from the preview (the use case) and ticking a task-list item | Table editing | `block-editing`, `palette-slash`, `gfm` (StRS-GFM-003 and the task-list toggle part of SwRS-GFM-021) |
| `tables` | `TABLE` | Editing a table, each SwRS naming the form it covers (pipe table, list-table, any form) | Table rendering | `table-editing` (editing part) |
| `review` | `REVIEW` | Comment threads, TODO notes, change bars, diffs, picture frames | - | `review-annotations` |
| `workspace` | `WORK` | Opening, the source/Studio pair, settings, sync, coexistence in VS Code | The embedded web Studio | `lifecycle-sync` |
| `trust` | `TRUST` | Sanitizer, CSP, Restricted Mode, resource policy | Packaging of the VSIX | `trust-security` |
| `embed` | `EMBED` | The Studio embedded in a web application: the host contract and what it shows | - | the embed requirements spread over 7 scopes |
| `delivery` | `DELIV` | The project around the product: requirements site, CI, release, writing skill, packaging | Any product behaviour | `rendering-core`, `trust-security`, `lifecycle-sync` (parts) |

Six tokens were used before (GFM, MYST, DIAG, TABLE, REVIEW, TRUST): after the restart at 001 an old
id such as SwRS-MDOKFSTUDIO-GFM-001 may name another requirement. History (log, changelog, release
notes, issues) is read through the mapping (section 3), linked from the log entry and from
`requirements/index.md` (Q16).

### 2. Assignment of each in-force requirement

Rule for every scope: a syntax scope (`gfm`, `markdown-extensions`, `myst`, `diagrams`) holds how a
construct renders; a product-area scope holds what the Studio does with it (Q3 extended as the
scope rule of the guidelines). By default a requirement goes to the new scope of its old scope
(table above). The named moves, from the audit and the answers, each confirmed by reading the
requirement, with its `reason` in the mapping:

- `gfm` -> `markdown-extensions`: SwRS-GFM-034 (colour spans), GFM-040 (radio list), GFM-041
  (choosing an option), StRS-GFM-005 (radio).
- `gfm` -> `editing` (25a): StRS-GFM-003 (a writer toggles task checkboxes from the preview). It
  keeps its `depends_on` (SwRS-BLOCK-041, BLOCK-058, under their new ids) and adds the `gfm` part of
  SwRS-GFM-016 (Q21). Its children: the `editing` part of SwRS-GFM-021 (same scope), the
  `markdown-extensions` parts of SwRS-GFM-016 and SwRS-GFM-021 (across scopes).
- Stay in `gfm`: SwRS-GFM-001 (autolinks), GFM-008 (strikethrough, footnotes, pipe tables), GFM-031
  (raw HTML tables restricted by the sanitizer). Their deviations are in the conformance note
  (section 5).
- Splits (Q8, Q17, Q20, 25b, 26), one new id per part, each part in its scope. The part listed
  first is the "first part" of section 3, step 3:
  - StRS-GFM-002 (approved) -> first a `gfm` StRS (README-style rendering of GFM and GitHub
    constructs), then a `markdown-extensions` StRS (the Studio's additions: coloured spans, legacy
    bold alert markers, checkboxes outside list items). Its statement and derived SwRS are divided
    between them; paths S1 and S2 stay in the `gfm` part, the `markdown-extensions` part gets its own
    path S1 citing its SwRS. The `gfm` part gains only the task-list rendering (the `gfm` part of
    SwRS-GFM-016 derives from it, Q21); nothing else is added to it.
  - SwRS-GFM-009 -> first a `gfm` SwRS (GitHub alerts: S1, S2, S3, S6 without its legacy row, S7,
    S8, S9 without its legacy cases, S10, S11), then a `markdown-extensions` SwRS (legacy bold
    markers: S4, S5, the legacy row of S6 and the bold-marker case of S9). The S9 row "any alert
    type, a bold marker or a titled alert" is divided: the bold marker goes to the
    `markdown-extensions` part, the rest stays. The coder reads S7 to S11 for any other legacy case
    and divides it the same way. Both parts keep the parents of SwRS-GFM-009.
  - SwRS-GFM-016 -> first a `gfm` SwRS (task-list items in a list, with the bullet-gutter classes:
    S3, and the list rows of S1, S2, S4 and S6), then a `markdown-extensions` SwRS (checkboxes in
    paragraphs, table cells, directive bodies and admonition titles: S5, and the other rows of S1,
    S2, S4 and S6). The coder divides the rows of S1, S2, S4 and S6 by the context they cover; a row
    that holds for both contexts goes to both parts. Parents (Q21, 19b, 25a): the `gfm` part derives
    from the `gfm` part of StRS-GFM-002; StRS-GFM-003 (now in `editing`) lists the `gfm` part in its
    `depends_on`; the `markdown-extensions` part derives from StRS-GFM-003 across scopes.
  - SwRS-GFM-021 (Q20) -> first an `editing` SwRS (ticking a task-list item from the preview: S1
    and the scenarios that hold for any checkbox, S3 to S8), then a `markdown-extensions` SwRS
    (ticking a checkbox outside a list item: S2, the table cell). The `markdown-extensions` part
    lists the `editing` part in its `depends_on` for the shared toggle rules (S3 to S8) rather than
    repeating them (`requirements.guidelines.md`: a shared rule is written once and cited). Both
    parts keep the parent of SwRS-GFM-021, StRS-GFM-003 (in `editing`, 25a), and its `depends_on`.
  - StRS-CODE-001 (25b) -> first a `gfm` StRS (a reader reads highlighted and diff fenced code),
    then a `myst` StRS (a reader reads a code directive with its caption, file name, line numbers
    and emphasized lines). Its statement, rationale and use case diagram are divided between them;
    paths S1 ("Read highlighted code") and S2 ("Review a diff") stay in the `gfm` part, the `myst`
    part gets its own path S1 citing its SwRS (SwRS-CODE-014 and the `myst` part of SwRS-CODE-039).
    Its derived SwRS are divided by construct (Q22): SwRS-CODE-001, 007, 008, 040 derive from the
    `gfm` part, SwRS-CODE-014 from the `myst` part; the `preview` part of SwRS-CODE-039 derives from
    the `gfm` part across scopes, and path S1 of the `gfm` part cites it in place of SwRS-CODE-039
    (26). StRS-CODE-004 (copy the exact code) is not split: it follows its SwRS (017 and 019,
    `gfm`).
  - SwRS-CODE-039 (26) -> first a `preview` SwRS (line numbers by the Studio's setting on any code
    block of two lines or more, plain fences included: S1, S2, S3, keeping their ids), then a `myst`
    SwRS (the code directive's options: S4, S5, S6, numbered S1, S2, S3 in the new part). The
    `preview` part derives from the `gfm` part of StRS-CODE-001 across scopes; the `myst` part
    derives from the `myst` part of StRS-CODE-001. Its Verification notes and Related requirements
    are divided by the scenarios they serve (for example the MyST directive method of
    `test/core/render/mystFeatures.test.ts` goes to the `myst` part); a note or link that serves both
    goes to both parts.
  - `relates_to`: the `editing` part of SwRS-GFM-021, the `markdown-extensions` part of
    SwRS-GFM-021 and the `gfm` part of SwRS-GFM-016 each list the other two (Q20: six entries, both
    directions of each pair); the `preview` and `myst` parts of SwRS-CODE-039 each list the other
    (26: two entries). Eight entries in all; `just requirements-update` projects them into the Links
    blocks.
  - The new texts of the parts follow the new guidelines (section 5): subject "Markdown OKF
    Studio", one SHALL of at most 60 words, no implementation detail in the title or statement, the
    sections of the Structure section; the user need of a StRS part reads "A writer needs ... so
    that ..." (or "A reader needs ...", the actor of the use case). Any parent not named above is
    kept by both parts; where a kept parent is itself split, the child derives from the part in its
    own scope, unless this section names another part.
- `rendering-core` -> `gfm` (Q18): the SwRS whose statement specifies how a CommonMark construct
  renders (blocks, inline code, tables, long documents, CJK and right-to-left text). Candidates from
  the in-force titles: SwRS-CORE-088 (CommonMark in every palette mode and in a long document),
  CORE-077 (table tints), CORE-028 (body text, headings, lists, block quotes), CORE-034 (long words
  and CJK text wrap), CORE-041 (right-to-left text), CORE-089 (inline code pill). The coder reads
  each, moves those that match the rule and lists each one, with its reason, in the mapping; one
  that does not match stays in `preview` with the reason too. CORE-028 and CORE-089 derive from
  StRS-CODE-001 today: in `gfm` they derive from its `gfm` part (in `preview`, from its `gfm` part
  across scopes).
- `code-blocks` -> `gfm` / `myst` / `preview` (Q22, 26), by construct: the rendering of a fenced
  code block goes to `gfm`, the code directive (caption, file name, line numbers, emphasis) to
  `myst`, the line numbers by the Studio's setting to `preview`; the copy button and the
  highlighting follow the construct they serve. Candidates from the in-force titles: SwRS-CODE-001
  (fenced code highlighted), 007 (one font scale, one box, long lines), 008 (diff blocks), 017 and
  019 (copy button), 040 (dark background) to `gfm`; SwRS-CODE-014 (code directive file name or
  caption) to `myst`; SwRS-CODE-039 split between `preview` and `myst` (above); StRS-CODE-004
  (copy) follows its SwRS to `gfm`; StRS-CODE-001 split (above). The coder reads each and lists
  every code-block requirement, with its reason, in the mapping.
- `table-editing` -> `gfm` / `myst`: the SwRS that specify how a table renders (pipe table to
  `gfm`, list-table and `{table}` to `myst`); the coder lists each, with the reason, in the mapping.
- -> `delivery`: StRS-CORE-006 (writing skill), CORE-007 (release), CORE-008 (site); SwRS-CORE-069,
  080..087, 091..093, 095, 096, 098, 100, 101 (site), 075, 076, 078, 094, 097, 099 (release, CI),
  073, 074 (skill); SwRS-TRUST-074, 075, 092..095 (packaging); SwRS-LIFE-216, 217. StRS-TRUST-014
  (the built VSIX) stays in `trust`; its derived SwRS that move keep `derives_from` across scopes.
- -> `embed`: StRS-LIFE-025; SwRS-CORE-102..104, TRUST-098..101, TOOLBAR-139, BLOCK-287..289,
  REVIEW-256, LIFE-204..215.

At merge, no requirement of `gfm` specifies a syntax GitHub does not render, nor a display setting
of the Studio (Evidence 6).

### 3. Renumbering (one scripted clean start, Q4)

A committed script, `scripts/requirements_renumber.py` (run with
`uv run --no-sync --group requirements python`), with its test
`test/build/test_requirements_renumber.py` added to the `release-tests` list of the `justfile`:

1. Reads `requirements/tiers/`, keeps the in-force requirements (`draft`, `proposed`, `approved`),
   deletes the retired files (`git rm`; git keeps them). This deletion, without `okfreq retire`, is
   part of the one-time exception (section 4).
2. Gives each in-force requirement its new scope (section 2) and a new id, numbered from 001 per
   tier and scope in the order of the old ids (old scope order of `config.yml`, then number); a
   split requirement gets one id per part, the first part first. Keeps `uuid` (the first part of a
   split keeps it, the other parts get a new one), `title`, the body, the `scenarios:` ids and their
   order, so every `#S<n>` fragment of an unsplit requirement stays valid.
3. In a split, the first part keeps the ids of its scenarios or paths (gaps allowed, project
   guideline); every other part is a new requirement whose scenarios or paths are numbered from
   `S1` in body order. A scenario whose rows go to two parts keeps its id in the first part and gets
   a new one in the other.
4. Writes the mapping, committed: `requirements/id-mapping-2026-12.csv` (columns `old_id`,
   `old_scenario`, `new_id`, `new_scenario`, `old_scope`, `new_scope`, `reason`; one row per
   requirement with empty scenario columns, plus one row per scenario of a split; `reason` one of
   `default`, `named move`, `split`, `syntax rendering`, `commonmark rendering`, `code construct`,
   followed by the coder's sentence for the last four) and its readable twin
   `requirements/id-mapping-2026-12.md`, linked from `requirements/index.md` and from the log entry.
   The twin ends with a section "Hand changes" listing every change the script did not make (the
   citations of retired ids resolved by hand, the markers set by hand on divided scenarios, the
   citations of a split id set by hand, the re-parenting of the split parts, the `relates_to`
   entries, the new texts of the split parts). If `okfreq validate` or `okfreq lint` refuses a file
   at the bundle root, both go to `docs/requirements/` instead, and the PR says so.
5. Rewrites every occurrence of an old id under the mapping in every file tracked by git, except
   the history files: `CHANGELOG.md`, `docs/releases-notes/`, the past entries of
   `requirements/tiers/log.md`, and the two mapping files. This covers the frontmatter `id`,
   `derives_from`, `depends_on`, `relates_to`; the authored body text (Main paths citations,
   Related requirements, prose); the three marker verbs (the `#S<n>` fragment kept, or mapped for a
   split); and every other line that names an id: comments, test titles and strings (8 lines in
   `src`, 105 in `test`), `CONTRIBUTING.md`, the comment of `.github/workflows/ci.yml`, the docs,
   skills, `.agents/` and `scripts/` files of "Facts". Scope names are rewritten by hand (section 9).
   A citation of a split id with a scenario fragment follows the scenario's row of the mapping; a
   citation without a fragment, or a marker on a scenario whose rows went to two parts, is set by
   hand to the part (or parts) it means (for a marker: whose rows the test checks; for
   SwRS-CODE-039, for example, a marker without fragment in `test/core/render/mystFeatures.test.ts`
   goes to the `myst` part), each one listed under "Hand changes".
6. A citation of a retired id in maintained text or in an authored relation is replaced by that
   requirement's `superseded_by` successor when it has exactly one; otherwise the script stops and
   lists it, and the coder resolves it by hand, each one listed under "Hand changes" and in the log
   entry (today: the 4 `depends_on` and 13 bodies of "Facts", and `docs/VISION.md`).
7. Has a `--check` mode used as evidence (Evidence 1 and 2), and an `--apply-mapping <csv>` mode
   that rewrites ids and markers of another branch with the committed mapping: a safety for a
   branch already in flight (18b), not the plan; the dependent CRs start after this CR merges.
8. Then `just requirements-update` regenerates the generated fields, Links blocks and indexes.

### 4. Constitution (`.agents/constitution.md`, section 1)

A dated line under the rule "IDs are never reused or hand-allocated": a one-time exception on the
date of the merge, for the restructure of the scopes: the retired requirement files deleted without
`okfreq retire` (about 672), ids renumbered from 001 per new scope by a script (old tokens reused),
the mapping file named; the rule holds again from that commit. The same exception, with the same
two parts (deletion and renumbering), is recorded in the new `requirements/tiers/log.md` entry
(section 10) and in the "Identifiers" section of `project.guidelines.md` (section 5), which ranks
above `requirements.guidelines.md` ("never delete a file without `okfreq retire`").

### 5. Guidelines (`requirements/guidelines/project.guidelines.md`)

`requirements.guidelines.md` and `okfreq-baseline.guidelines.md` are not edited (okfreq's shared
text; `okfreq init --force` replaces the first). New sections in `project.guidelines.md`, ranking
above the shared text as today:

- **Scopes**: the table of section 1 (scope, holds, does not hold); the rule "a syntax scope holds
  how a construct renders, a product-area scope what the Studio does with it"; standard CommonMark
  rendering and fenced code blocks are `gfm` (Q18, Q22), the code directive is `myst`, a display
  setting of the Studio that changes how any content shows (for example the line numbers of code
  blocks) is `preview` (26); the use case of ticking a checkbox and ticking a task-list item are
  `editing`, ticking any other checkbox is `markdown-extensions` (Q20, 25a); a process or project
  requirement goes to `delivery`, never to a product scope; scopes are not the e2e groups (the
  groups name the visual scenarios, their captures and the acceptance shards).
- **GFM conformance note** (Q7): `gfm` holds only the GFM spec 0.29 (CommonMark included) and the
  extras GitHub documents; the parser is presumed conformant, so the requirements specify only what
  the project adds or changes. The deviations known today (not a complete list until the CR
  `gfm-spec-examples-as-evidence-for-the-gf` runs the spec examples): bare e-mail addresses are not
  linked (SwRS-GFM-001); a single `~x~` pair stays literal, where GFM 0.29 strikes text between one
  or two tildes (SwRS-GFM-008, S2); the tagfilter extension is replaced by the sanitizer's
  allow-list (SwRS-GFM-031). Each under its new id.
- **Identifiers**: `<tier>-MDOKFSTUDIO-<TOKEN>-NNN`, token = scope (table, Q16); created with
  `okfreq new`; the 2026-12 clean start (retired files deleted without `okfreq retire`, ids
  renumbered from 001, old tokens reused), its mapping file, the one-time exception it is and that
  the rule holds again after it; an old id in history is read through the mapping; a requirement
  that changes scope later gets a new id by `okfreq supersede`, never a hand rename.
- **StRS or SwRS**: a StRS is a use case an actor runs and sees (a scope usually has 3 to 8); a SwRS
  is one observable behaviour with its scenarios; a project requirement (site, CI, release) is in
  `delivery` and follows the same forms.
- **Structure** (Q23, 25c): the sections of each tier, in order, and what each holds. A StRS:
  Normative behavior (the statement), Preserved stakeholder intent (the user need in the user's
  words), Rationale and constraints (why the use case exists and what bounds it: the rationale of
  the requirement and of the SwRS derived from it), Use case diagram, Main paths, then the
  generated Links. A SwRS: Normative behavior (the statement), the scenarios
  (`### Scenario S<n> (<kind>): <title>`, every scenario with a kind: nominal, boundary, refusal or
  failure; GIVEN / WHEN / THEN or an Input / Outcome table), Verification notes (method and
  criteria; where implementation details go), then the optional Known issues and Related
  requirements, then the generated Links. A SwRS has no Rationale section (its rationale goes to
  its StRS's "Rationale and constraints", or to its Verification notes when it is about how the
  behaviour is checked) and no use case diagram. The existing texts are aligned by the rewrite CR.
- **Actors** (Q19): the closed list of the glossary (writer, reader, reviewer, agent, host
  application developer; maintainer only in `delivery`); a StRS names one of them.
- **Statement** (Q9, Q11, Q12, Q14): the subject is "Markdown OKF Studio" (glossary), "the page" or
  "the host" only in a SwRS whose actor is the page or the host; one EARS sentence (When / While /
  Where / If ... then) with one SHALL, at most 60 words; refusals, boundaries and failures are
  scenarios with their kind, not extra SHALLs; two distinct behaviours make two SwRS; no message
  name, attribute, pixel or millisecond value, or code in a title or description: they go in the
  verification notes.
- **User need** (Q10): nothing in the first person; "A <actor> needs <need> so that <benefit>."
- **Title** (Q19): third person, present tense, subject first, no final period, at most 70
  characters, no imperative, no bare noun phrase.
- **Examples to follow**: one StRS and one SwRS written in full in the guideline (frontmatter
  `title`, `description`, `user_need`, and the body sections of the Structure section), each
  following every rule above; and, in the base, the parts of the six splits written by this CR,
  under their new ids. A note says the other existing texts are reworded by the rewrite CR and are
  not examples until then.
- **Benches** and **Scenario and path markers**: the StRS ids of the acceptance exceptions
  (CORE-007, CORE-008, TRUST-014, LIFE-025) replaced by their new ids; the acceptance files stay
  named by e2e group.

The "During a change" rules are unchanged.

### 6. Wording check (Q11, Q12, Q19)

`scripts/check_requirement_wording.py`, run by `just requirements-lint` after `check_main_paths.py`,
reads the in-force requirements of `requirements/tiers/` at the head under test and warns, one line
each, `<path>: <id>: <rule>: <detail>`:

- `one-shall`: the `description` holds no SHALL or more than one;
- `description-length`: the `description` has more than 60 words;
- `implementation-detail`: the `title` or `description` holds inline code (backticks), a pixel value
  (`<n>px`, `<n> px`) or a millisecond value (`<n>ms`, `<n> ms`);
- `title-length`: the `title` has more than 70 characters;
- `title-imperative`: the first word of the `title` is in a committed list of base-form verbs in the
  script, built from the imperative titles of the base (for example Embed, Change, Remove, Draw,
  Write, Drop, Expand, Rebuild), without the words that also start a noun subject in the base (for
  example Edit, Link, Table, Style).

Its last line is `requirement wording: <n> requirements checked, <w> warnings (advisory)`; it exits
0 in this CR. A `--strict` option exits 1 on a `one-shall` or `description-length` warning only
(Q11; the rewrite CR switches the recipe to it); `implementation-detail`, `title-length` and
`title-imperative` stay warnings under `--strict`, for good (Q12, Q19, 19a).
`docs/how-we-test.md` is updated in the same change (a new `requirements-lint` command, project
guideline "Requirements traceability"), its "What is not enforced yet" included (the warnings are
not blocking yet).

### 7. Requirements site (`test/site/requirementsViewer/`)

- A committed scope map (for example `test/site/requirementsViewer/scopes.ts`: id, title, the
  "holds" sentence, order) replaces `GROUPS` as the source of the area titles and descriptions in
  `buildAreas` (`model.ts`); the `gfm` description carries the conformance note in one sentence.
- `delivery` is shown apart from the product area cards (its own section after them), with its
  counts (Q5).
- `EXAMPLE_SWRS_ID` (`model.ts`, today SwRS-GFM-021, split by Q20) names the new id of the `editing`
  part of SwRS-GFM-021 (25d) until the home page CR replaces it; the fixtures of the cards, home and
  model tests (`fixture.ts`) follow the mapping.
- `AREA_COLOURS` covers the 12 product areas.

### 8. Glossary (`.agents/glossary/common.md`)

- New: "Markdown OKF Studio", the system name used as the subject of every statement of a StRS or a
  SwRS: a writing convention of the requirements, not a product rename; the product's official name
  stays "Markdown OKF-Schema Studio" (`package.json`, README) (Q13, 18a). "The page" and "the host"
  as statement subjects of protocol SwRS. The actors (Q19): writer, reader, reviewer, agent, host
  application developer, maintainer (only in `delivery`), each with one sentence. "Scope" (the 13
  okfreq scopes). "E2e group" (the 16 groups of `test/shared/e2eGroups.ts`: visual scenarios,
  captures, acceptance shards; not the scopes).
- Changed: "Area" (a product area, an okfreq scope; `delivery` is not an area card), "Accepted" and
  "Acceptance test" (the new ids of the acceptance exceptions); any id it cites follows the mapping.

### 9. Files that name scopes or groups as scopes (by hand)

The ids are rewritten by the script (section 3, step 5). These files also speak of scopes and are
edited by hand, each in this PR:

- `AGENTS.md`, section "Requirements (okfreq)": scopes are the 13 product scopes, no longer the 16
  e2e groups.
- `CONTRIBUTING.md` (line 538, the report "per scope").
- `docs/how-we-test.md`, section "The e2e groups": the groups no longer are the okfreq scopes nor
  the viewer areas; plus section 6.
- `test/shared/e2eGroups.ts`: the header comment ("the future okfreq scopes") and the meaning of the
  `scope` field; the groups and their ids do not change.
- `scripts/check-marker-companions.mjs` `ACCEPTANCE_OUTSIDE_VSCODE` and
  `test/build/checkMarkers.test.ts` (ids by the script; check the comments).
- `test/build/perfKpi.test.ts` (path of SwRS-REVIEW-231) and
  `test/core/frontmatter/requirementSchemas.test.ts` (sample paths): the folder in the path changes
  with the scope, not only the id.
- `.agents/guidelines/release-process.guidelines.md` (line about the groups), `requirements/index.md`
  (the mapping link; the sentence "The bundle is empty for now" corrected).
- The build tests that name groups as scopes (`test/site/howWeTest.test.ts`, `runnerArgs.test.ts`,
  `selectAcceptanceAttempts.test.ts`, `test_select_e2e_run.py`, `test_visual_parts.py`,
  `test_workflows.py`) change only where they speak of scopes; their group assertions stay.

In `.github/workflows/ci.yml` only the id in the comment above the `perf` job changes; the jobs and
the `justfile` acceptance recipes do not change (keyed by group).

### 10. Log (`requirements/tiers/log.md`)

A dated entry (`## YYYY-MM-DD`, topic in `### ...`): the new scopes and tokens; the clean start and
its one-time exception (deletion of the retired files and renumbering); a link to the mapping file
(Q16); the hand changes (hand-resolved citations of retired ids, markers and split-id citations set
by hand, the re-parenting of the `gfm` part of SwRS-GFM-016 under the `gfm` part of StRS-GFM-002,
the move of StRS-GFM-003 to `editing`, the cross-scope parent of the `preview` part of SwRS-CODE-039
and the citation of it in path S1 of the `gfm` part of StRS-CODE-001, the `relates_to` entries of
Q20 and 26); the six splits; the `rendering-core` moves to `gfm` and the code-block assignments; the
owner's agreement in principle for the 16 approved StRS (Q8); and the actual results of the evidence
below.

### 11. Approved StRS (Q8)

The 16, by old id: BLOCK-003, BLOCK-011, BLOCK-025, CORE-001, DIAG-001, DIAG-006, GFM-002 (split),
LAYOUT-001, LAYOUT-003, PALETTE-015, REVIEW-001, REVIEW-003, REVIEW-012, REVIEW-015, TABLE-001,
TRUST-015. Each keeps `approved` (both parts of GFM-002 included), with `approved_by` the owner's
email and `approved_at` the time of the change (ISO 8601 with offset); the PR lists them, old and
new id, under "Approved requirements changed", flags those whose meaning changes (the two parts of
GFM-002), and requests the owner's review. StRS-CODE-001 and StRS-GFM-003 are not approved: their
split or move needs no re-approval.

## Out of scope

- Rewording titles, statements and user needs under the new rules (the rewrite CR), including the
  first-person user needs (Q10), the system name as subject (Q9), the title rules (Q19), the section
  order and scenario kinds (Q23), naming the table form in each `tables` SwRS (Q3), and moving the
  "Rationale" of SwRS-REVIEW-231 and SwRS-BLOCK-047 to their StRS or Verification notes (25c); only
  the new texts of the six splits follow them here.
- Switching `just requirements-lint` to `--strict` (the rewrite CR).
- The GFM spec examples (CR `gfm-spec-examples-as-evidence-for-the-gf`) and the home page example
  (CR `home-page-radio-example-with-coloured-co`).
- Near-duplicates, export consolidation, odd parents (audit D4..D6).
- The e2e groups, visual scenario ids, captures, acceptance file names and CI jobs.
- Ids outside the repository (the planning surface, GitHub issues and pull requests): read through
  the mapping.
- A product rename (18a).
- Any change of behaviour of the line numbers setting or of the code directive (26 moves and splits
  the requirement only).

## Evidence

1. **No loss, by trace.** `okfreq trace requirements --json` at the base and at the head;
   `scripts/requirements_renumber.py --check <base trace> <head trace> <mapping>` passes: every
   in-force requirement of the base maps to exactly one new id (a split to its parts), no head
   requirement lacks a source; per requirement, the sets of implementing, testing and accepting
   files and the count of marker lines per verb and fragment are equal under the mapping (a split's
   parts summed, through its scenario rows; a marker set by hand on two parts counted once per
   listed part); scenario ids equal or mapped. Its output is quoted in the PR.
2. **Every citation rewritten.** Because six tokens are reused, an unrewritten citation can be a
   valid new id, so a search of the head alone proves nothing. The same `--check`, for every file
   tracked at both the base and the head (a requirement file matched by its `uuid`, its generated
   fields and Links block left out), takes the base occurrences of old-scheme ids, maps each through
   the mapping and compares the result with the head occurrences of the same file, line by line in
   order; any difference not listed under "Hand changes" of `id-mapping-2026-12.md` fails it. It
   prints the number of files and occurrences compared and the hand changes it matched. What it
   cannot prove, said in the PR: new files of this CR (read in review), the history files (left as
   they are by design), and ids outside the repository.
3. **Bundle valid.** `just requirements-lint` passes (okfreq validate with links, the log check,
   lint `--check`, update-coverage `--check`, Main paths, use case diagrams, the new wording check
   with its warning count per rule quoted in the PR); `just check-markers` passes with no growth of
   `scripts/marker-baseline.json`.
4. **Wording check works.** `test/build/test_check_requirement_wording.py` (added to
   `release-tests`) runs the script on the shipped bundle at the head (exit 0, the summary line;
   the imperative titles of StRS-LIFE-025 and SwRS-REVIEW-252..255, under their new ids, each get a
   `title-imperative` warning; the parts of the six splits get no warning), and on prepared texts
   only for the cases the shipped bundle cannot hold once clean: a description with two SHALL, one
   of 61 words, a title or description with backticks, `12px`, `300 ms`, a title of 71 characters
   (one warning each); `--strict` exits 1 on the two SHALL and the 61 words, and 0 on the others. It
   also runs the script on the two examples of the guideline, read from
   `requirements/guidelines/project.guidelines.md` at the head: no warning.
5. **Scopes consistent.** A test checks that the scope ids of `requirements/config.yml`, of the site
   scope map and of the Scopes table of `project.guidelines.md` are the same set of 13, each file
   read at the head.
6. **gfm is pure.** The PR lists every requirement of `gfm` with the GFM spec 0.29 section or GitHub
   documentation page that it renders and its deviation from it, if any (at least the three of the
   conformance note); every requirement of `markdown-extensions`; every `rendering-core` requirement
   read under Q18 and every `code-blocks` requirement read under Q22 and 26, with where it went and
   why; the owner reviews the lists.
7. **Splits and links.** For each of the six splits, the PR shows the old scenarios or paths and
   where each (or each row) went; the derived SwRS of StRS-CODE-001 with the part each derives from
   (the `preview` part of SwRS-CODE-039 under the `gfm` part, cited by its path S1; the `myst` part
   under the `myst` part); and the eight `relates_to` entries (six of Q20, two of 26) in the Links
   blocks of the five requirements concerned at the head (`okfreq validate --check-links` passes).
8. **Site.** `just ci-viewer-graph` and the site tests pass: 12 product area cards with their
   titles, `delivery` apart, the home example resolved to the `editing` part of SwRS-GFM-021.
9. **Gate.** `just check` and `just preflight` (on Windows the static and security stages) pass;
   `just requirements-ids-check` passes against the refs in flight at push time (no other CR touching
   requirements is in flight, 18b).

## Questions for the Chief of Staff

None. Decision 26 answered the only open question of the previous run (SwRS-CODE-039).

