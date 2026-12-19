# CR-626 round 1, scope frontmatter

Coder notes. Scope: StRS-MDOKFSTUDIO-FM-001..007, SwRS-MDOKFSTUDIO-FM-001..034 and the new splits FM-035..037. Nothing committed.

Where the guidelines and the spec differ, the guidelines win (requirements.guidelines.md, okfreq baseline, project.guidelines.md). Differences: none found that changed a result, except that I regenerated the Links blocks by script (not `just requirements-update`, which was forbidden) in the existing format.

## Approved StRS changed

None. All seven StRS of the scope are `proposed`.

## Splits and "one behaviour" decisions

Split (three):

| Original | New | Reason | Scenarios moved | relates_to | Markers |
|---|---|---|---|---|---|
| SwRS-FM-010 (title badge) | SwRS-FM-035 "A writer sees the missing required fields named under the table" | two behaviours: badge and jump, and the red line naming missing required fields | S5, S6 -> S1, S2 | 010 <-> 035 | tests rewritten in okfFrontmatter.test.ts and scenarioDefinitions2.ts; `@implements_req` FM-035 added in propertiesTable.ts and okfFrontmatter.ts |
| SwRS-FM-027 (frontmatter save) | SwRS-FM-036 "The host ignores a malformed frontmatter save message" | two behaviours: saving a field, and the host refusing a malformed message | S8..S11 -> S1..S4 | 027 <-> 036 | tests rewritten in pageStateMessages.test.ts, pageToHost.test.ts, previewEditing.test.ts; `@implements_req` in pageToHost.ts changed FM-027 -> FM-036 |
| SwRS-FM-032 (add field) | SwRS-FM-037 "A writer sees the editor of an added field open once" | two behaviours: adding/naming a field, and the editor opening once for it | S4..S8 -> S1..S5 | 032 <-> 037 | tests rewritten in okfFrontmatter.test.ts, runtimeFrontmatterEditor.test.ts, runtimeFrontmatterFields.test.ts; `@implements_req` in frontmatterEditor.ts and frontmatterValueEditor.ts changed FM-032 -> FM-037 |

derives_from / depends_on of the parts: 035 derives from StRS-FM-003 and StRS-FM-004; 036 from StRS-FM-005 and StRS-FM-007, depends on TRUST-011; 037 from StRS-FM-006, depends on EDIT-009. The originals keep their id, uuid and kept scenario ids (010: S1-S4, S7; 027: S1-S7; 032: S1-S3). The StRS `derived_by` lists and main paths were extended accordingly (003, 004 -> 035; 005, 007 -> 036; 006 -> 037).

One behaviour (not split): every other SwRS of the scope (001-009, 011-026, 028-031, 033, 034). The coordinated clauses in them (for example 001 found/parsed/error row, 013 four resolutions, 015 first paint then resolved) are the same behaviour seen at different states, covered by scenarios of one requirement.

## Where extra clauses went ("two texts differ" requirements)

- FM-013: workspace and user setting clause (bundleRoot, projectRoot, allowOutsideWorkspaceLinks keys) -> Verification notes "Detail" lines; the refusal of a leaving link stays scenario-covered. Added Related line for TRUST-020.
- FM-015: the "(scenario S12)" parenthesis removed; the first-paint/resolved-state detail is in scenarios and Verification notes.
- FM-016: the 64 KiB clause was already a scenario (S9); removed from the statement, kept in Verification notes.
- FM-018: the "pattern not run" clause belongs to FM-022 (already covers it); removed from FM-018 and a Related requirements line to FM-022 added.
- All setting keys, message names, backticks, ms and px values left the titles and statements and went to Verification notes as "Detail:" lines (StRS: Rationale and constraints).

## Meaning corrected

- FM-022: malformed scenario headings fixed (S1 refusal, S2 boundary); statement reduced to a single SHALL ("SHALL not match ... and SHALL show" became one SHALL).
- FM-031: title was imperative ("Remove ..."), now third person; Detail line scenario references corrected to S4 and S5.
- StRS-FM-003, 004, 007: "schema author" and "team lead" removed as actors (not in the closed list); "reviewer" kept as second actor.
- StRS-FM-007: the clause "a stale preview is refused" left the statement; recorded in Rationale.

## Known issues

None added. None removed.

## Requirements in the wrong scope

- SwRS-FM-020 "The exported properties table opens on a click": derives from StRS-MDOKFSTUDIO-PREVIEW-018 and concerns the exported HTML. Probably belongs to the export scope. Left in place, no id change.

## Uncovered scenarios (no `@tests_req` marker in src/ or test/)

FM-001 S1; FM-002 S1,S2; FM-004 S3,S4; FM-005 S6,S7; FM-006 S1; FM-007 S3,S4,S9; FM-008 S2,S4; FM-009 S5,S7; FM-010 S4; FM-011 S1,S2; FM-012 S5,S7; FM-013 S1,S5,S7,S8; FM-015 S4; FM-016 S5,S7; FM-017 S2; FM-019 S2,S4; FM-020 S2; FM-023 S1,S4; FM-024 S5-S9; FM-025 S2,S3,S4,S6,S7; FM-026 S1,S4,S5,S6; FM-027 S2,S4,S7; FM-028 S10; FM-030 S4,S5; FM-031 S3,S5; FM-033 S4; FM-034 S2,S7,S8,S9; FM-036 S1; FM-037 S2,S3,S5.

Of these, FM-036 S1 and FM-037 S2, S3, S5 come from the splits (their old ids FM-027 S8 and FM-032 S5, S6, S8 had no marker before either). No test written (out of scope for a wording CR).

## Marker counts, impl / tests / accepts, before -> after

Changed: FM-010 3/12/0 -> 3/8/0; FM-027 3/9/0 -> 2/5/0; FM-032 4/17/0 -> 2/10/0; FM-035 0/0/0 -> 2/4/0; FM-036 0/0/0 -> 1/4/0; FM-037 0/0/0 -> 2/7/0. All other FM SwRS and the StRS accepts unchanged (full table: scratch/markers.txt). No block carries more than 3 ids; `scripts/marker-baseline.json` not changed.

## Other notes

- `test/site/requirementsViewer/metroShapes.ts` is a synthetic frozen fixture (FM-010 entry); it does not read the real files, left unchanged.
- `requirements/tiers/swrs/frontmatter/index.md` and the per-scope indexes still show old titles: generated by okfreq lint, not regenerated here (`just requirements-update` forbidden). The orchestrator's later update run regenerates them.
- `requirements/tiers/log.md` not touched. FM-010/027/032 appear outside the scope only in the id-mapping CSV/MD and log.md (history); no live citation outside the scope needed a change (no GFM file cites them).
- Links blocks regenerated by script in the existing format (Derives from, Derived by, Depends on, Relates to).

## Per-requirement old and new title and statement

### StRS-MDOKFSTUDIO-FM-001

| | Old | New |
|---|---|---|
| Title | Frontmatter appears as a readable, configurable properties table | A writer reads document metadata as a table above the text |
| Statement | When a writer opens a document that starts with YAML frontmatter, the Studio SHALL show it as a properties table at the top of the preview, escaping every value, in a compact YAML-like form that fits the preview width, that follows the frontmatter settings and that refreshes in place shortly after the last edit, and, when the frontmatter is invalid, explains why while the body still renders. | When a writer opens a document that starts with YAML frontmatter, Markdown OKF Studio SHALL show it as an escaped properties table at the top of the preview in a compact YAML-like form, refresh it in place after an edit, and explain an invalid block while the body still renders. |

### StRS-MDOKFSTUDIO-FM-002

| | Old | New |
|---|---|---|
| Title | A document finds its schema and schema problems are reported | A writer sees a document's schema found and its problems reported |
| Statement | When a document's frontmatter has a string type, the Studio SHALL look for the matching schema file in the nearest schema folder, load it in YAML, JSON or JSON5 with its references inlined, and tell the writer when none applies or when the schema cannot be used, without hiding the metadata. | When a document's frontmatter has a string type, Markdown OKF Studio SHALL look for the matching schema file in the nearest schema folder, load it in YAML, JSON or JSON5 with its references inlined, and tell the writer when none applies or when the schema cannot be used. |

### StRS-MDOKFSTUDIO-FM-003

| | Old | New |
|---|---|---|
| Title | Fields follow the schema and problems show on the field concerned | A writer sees fields follow the schema and problems on their field |
| Statement | When a document's type has a schema, the Studio SHALL list its fields in schema order with their type, description and allowed values, mark each field that violates the schema, summarise the issues in a badge, list the missing required fields and warn on undeclared fields when the strict setting is on. | When a document's type has a schema, Markdown OKF Studio SHALL list its fields in schema order with their type, description and allowed values, mark each field that violates the schema, summarise the issues in a badge, list the missing required fields and warn on undeclared fields in strict mode. |

### StRS-MDOKFSTUDIO-FM-004

| | Old | New |
|---|---|---|
| Title | Frontmatter link fields resolve, show their status and can be followed | A writer sees link fields resolve, show their status and be followed |
| Statement | When a schema annotates a field with x-okf-link, the Studio SHALL treat that field's values as links to files, resolve them from the matching root, show on each value whether it resolves and why not, show the linked file's evidence, and open a resolving link in the editor while refusing unusable links with a reason. | When a schema annotates a field with x-okf-link, Markdown OKF Studio SHALL treat that field's values as links to files, resolve them from the matching root, show on each value whether it resolves and why not, show the linked file's evidence, and open a resolving link in the editor and refuse an unusable link with a reason. |

### StRS-MDOKFSTUDIO-FM-005

| | Old | New |
|---|---|---|
| Title | A writer edits metadata values in place with fitting controls | A writer edits metadata values in place with fitting controls |
| Statement | When a writer clicks, or presses Enter or Space on, a field name or value of the properties table in edit mode, the Studio SHALL open an editor inside that cell, one at a time, with a control that fits the field type, and leave the table inert in reading mode. | When a writer clicks, or presses Enter or Space on, a field name or value of the properties table in edit mode, Markdown OKF Studio SHALL open an editor inside that cell, one at a time, with a control that fits the field type, and leave the table inert in reading mode. |

### StRS-MDOKFSTUDIO-FM-006

| | Old | New |
|---|---|---|
| Title | A writer adds, renames and removes metadata fields | A writer adds, renames and removes metadata fields |
| Statement | When a writer renames a field by clicking its name in edit mode, or chooses Add field or Remove field from a field editor, the Studio SHALL rename the key in place, add a schema field or a custom key at the place its row appears, or delete exactly that field, refusing an empty, padded or already used name and the removal of a required field. | When a writer renames a field by clicking its name in edit mode, or chooses Add field or Remove field from a field editor, Markdown OKF Studio SHALL rename the key in place, add a schema field or a custom key where its row appears, or delete exactly that field. |

### StRS-MDOKFSTUDIO-FM-007

| | Old | New |
|---|---|---|
| Title | Metadata edits keep the source intact, follow the schema and never lose text | A writer keeps the source intact when editing a metadata field |
| Statement | When a writer edits a metadata field, the Studio SHALL change only the lines of that field, refuse with a reason any edit whose result would not parse, would alter other keys, does not match the schema, targets a stale preview or targets a file that VS Code holds read-only, and save typed text instead of dropping it when the writer navigates away. | When a writer edits a metadata field, Markdown OKF Studio SHALL change only the lines of that field, refuse with a reason any edit that would not parse, would alter other keys or does not match the schema, and save typed text instead of dropping it when the writer navigates away. |

### SwRS-MDOKFSTUDIO-FM-001

| | Old | New |
|---|---|---|
| Title | The frontmatter block is found by its fences and parsed as a YAML mapping | A reader sees a frontmatter block as a table or an error row |
| Statement | When a document starts with a `---` line, the extension SHALL take the lines up to the first later `---` or `...` line that stands alone on its line, with LF or CRLF endings, as the frontmatter block and show it as a properties table when it parses to a YAML mapping, or as one error row "Invalid frontmatter YAML: {parser message}" with an error badge of 1 when it does not, and render the Markdown body below the table or the error row in both cases. | When a document starts with a frontmatter fence, Markdown OKF Studio SHALL show the block as a properties table when it parses to a YAML mapping, or as one error row with an error badge of 1 when it does not, and render the Markdown body below in both cases. |

### SwRS-MDOKFSTUDIO-FM-002

| | Old | New |
|---|---|---|
| Title | The propertiesTable setting hides the table while the body renders | A writer hides the properties table while the body still renders |
| Statement | When `markdownOkfSchemaStudio.frontmatter.propertiesTable` is false, the extension SHALL show neither the properties table nor the raw frontmatter text and still render the body of the document. | When the properties table setting is off, Markdown OKF Studio SHALL show neither the properties table nor the raw frontmatter text and still render the body of the document. |

### SwRS-MDOKFSTUDIO-FM-003

| | Old | New |
|---|---|---|
| Title | Without a schema the table lists the keys in source order, escaped | A document without a schema gets a plain two-column table |
| Statement | When the frontmatter has no string `type`, or no schema lookup is made for the document, the extension SHALL show a two-column table headed Names and Values that lists the keys in source order, without type icons or a Description column, with every name, value, tooltip and data attribute escaped as text and its section marked as source line 1, and SHALL keep each key on one line in a key column as wide as its longest key, up to 40% of the table. | When the frontmatter has no string type, or no schema lookup is made for the document, Markdown OKF Studio SHALL show a two-column table headed Names and Values that lists the keys in source order, with every name and value escaped as text. |

### SwRS-MDOKFSTUDIO-FM-004

| | Old | New |
|---|---|---|
| Title | Property values read like YAML in a lean table | A reader sees each property value as YAML reads it |
| Statement | When the properties table is displayed, the extension SHALL show each frontmatter value in the Value cell as YAML reads it, a mapping without a link as a YAML code block, a boolean as a read-only checkbox, a list as at most 50 dash-marked items and an empty list or null as `[]` or `null`, inside a table drawn without outer border that fits a preview 640 px wide or less. | When the properties table is displayed, Markdown OKF Studio SHALL show each frontmatter value in the Value cell as YAML reads it, in a table drawn without an outer border that fits a narrow preview. |

### SwRS-MDOKFSTUDIO-FM-005

| | Old | New |
|---|---|---|
| Title | The Description column collapses and the choice is kept per document | A writer collapses the Description column and the choice is kept |
| Statement | When a writer presses the toggle in a column header of a schema table, the extension SHALL collapse or restore the Description column while keeping Name and Value readable, and store the choice for that document in the workspace state so that a refresh or a new preview of the document restores it. | When a writer presses the toggle in a column header of a schema table, Markdown OKF Studio SHALL collapse or restore the Description column, keep Name and Value readable, and restore the choice for that document after a refresh or a new preview. |

### SwRS-MDOKFSTUDIO-FM-006

| | Old | New |
|---|---|---|
| Title | A typed document finds its schema in the nearest schema folder | A typed document finds its schema in the nearest schema folder |
| Statement | When a document's frontmatter has a string `type`, the extension SHALL look for the schema folder by walking up from the document's folder to the workspace folder root and use the first `_schema` folder, or `_schemas` when a level has no `_schema`, pick in it the file `{type}.schema.yaml`, `.yml`, `.json` or `.json5` whose stem equals the type ignoring case, and look up no schema when the workspace is not trusted or the document is not inside a workspace folder. | When a document's frontmatter has a string type, Markdown OKF Studio SHALL use the schema file named after that type in the nearest schema folder between the document's folder and the workspace folder root. |

### SwRS-MDOKFSTUDIO-FM-007

| | Old | New |
|---|---|---|
| Title | Schemas in YAML, JSON or JSON5 with relative references compile or report a row | A writer sees a schema in YAML, JSON or JSON5 load or fail in a row |
| Statement | When a schema file is written in YAML, JSON or JSON5, the extension SHALL load it, stripping line and block comments outside strings from JSON and JSON5 files and inlining its relative `$ref` references to other files of the schema folder, and showing a row of the table for a schema it cannot parse or compile. | When a schema file is written in YAML, JSON or JSON5, Markdown OKF Studio SHALL load it, including its relative references to other files of the schema folder, and show a table row for a schema it cannot parse or compile. |

### SwRS-MDOKFSTUDIO-FM-008

| | Old | New |
|---|---|---|
| Title | Schema edits are picked up on the next analysis | A writer sees schema edits picked up at the next analysis |
| Statement | When a schema file or a file it refers to changes content, the extension SHALL use the new content at the next analysis, comparing content rather than modification time, without refreshing an open preview by itself. | When a schema file or a file it refers to changes content, Markdown OKF Studio SHALL use the new content at the next analysis, comparing content rather than modification time, without refreshing an open preview by itself. |

### SwRS-MDOKFSTUDIO-FM-009

| | Old | New |
|---|---|---|
| Title | A schema table lists the declared fields with their type | A reader sees the declared fields of a schema with their type |
| Statement | When a document's type has a schema, the extension SHALL show a table with the columns Name, Value and Description that lists the declared fields present in the document in schema order, then the other keys in source order, each with a type icon and label before its name, a tooltip on its row, and the properties of composed schemas merged into one field list. | When a document's type has a schema, Markdown OKF Studio SHALL show a table with the columns Name, Value and Description that lists the declared fields present in the document in schema order, then the other keys in source order, each with a type icon and label before its name. |

### SwRS-MDOKFSTUDIO-FM-010

| | Old | New |
|---|---|---|
| Title | The title badge counts the issues and jumps to the first one | A reader sees a badge counting issues that jumps to the first one |
| Statement | When the frontmatter has errors or warnings, the extension SHALL show in the table title a badge button with the count of errors then the count of warnings (the count of infos when there is neither), which scrolls to the first row with an issue when pressed, together with a red line under the table that names the missing required fields. | When the frontmatter has errors or warnings, Markdown OKF Studio SHALL show in the table title a badge button with the count of errors then the count of warnings, which scrolls to the first row with an issue when pressed. |

### SwRS-MDOKFSTUDIO-FM-011

| | Old | New |
|---|---|---|
| Title | The table is refreshed in place after edits, after the field editor closes | A writer sees the table refreshed in place after an edit |
| Statement | When the frontmatter of the shown document changes, the extension SHALL re-analyse it 300 ms after the last change and replace the properties section on the open page without reloading it, holding the new markup back while a frontmatter field editor is open and applying it after the editor closes. | When the frontmatter of the shown document changes, Markdown OKF Studio SHALL re-analyse it shortly after the last change and replace the properties section on the open page without reloading it, holding the new markup back while a field editor is open. |

### SwRS-MDOKFSTUDIO-FM-012

| | Old | New |
|---|---|---|
| Title | x-okf-link annotations declare link fields and their syntax | A writer sees link fields declared by x-okf-link annotations |
| Statement | When a schema annotates a property with `x-okf-link`, the extension SHALL find the annotation on top-level and nested properties, array items and prefixItems, patternProperties, additionalProperties, local `$ref`s, every allOf branch, the matching anyOf branches, the single matching oneOf branch and the selected if/then/else branch, mark the field with an E10 error when the annotation or a link value is invalid, and resolve a link target apart from its `?query` and `#fragment`. | When a schema annotates a property with x-okf-link, Markdown OKF Studio SHALL find the annotation wherever the schema places that property, mark the field with an E10 error when the annotation or a link value is invalid, and resolve a link target apart from its query and fragment. |

### SwRS-MDOKFSTUDIO-FM-013

| | Old | New |
|---|---|---|
| Title | Links resolve from the configured or default root and stay inside it | A writer sees links resolve from their root and stay inside it |
| Statement | When a link annotation has the resolution `document-relative`, `bundle-relative`, `bundle-relative-stem` or `project-relative`, the extension SHALL resolve the target from the folder of the document, the bundle root or the project root respectively, refuse an absolute target, and accept the target only when it names an existing file inside that root, a document-relative target being limited to the workspace folders unless `allowOutsideWorkspaceLinks` is true; a non-empty markdownOkfSchemaStudio.frontmatter.bundleRoot or projectRoot replaces the default root, a relative path being taken from the first workspace folder, and markdownOkfSchemaStudio.frontmatter.allowOutsideWorkspaceLinks decides whether a document-relative link may leave every workspace folder. | When a link annotation names a resolution, Markdown OKF Studio SHALL resolve the target from the matching root, refuse an absolute target, and accept the target only when it names an existing file inside that root. |

### SwRS-MDOKFSTUDIO-FM-014

| | Old | New |
|---|---|---|
| Title | A filename stem resolves when exactly one file matches | A writer sees a filename stem resolve when one file matches |
| Statement | When a link annotation has the resolution `filename-stem`, the extension SHALL look the stem up among the Markdown files under the workspace folders and the bundle root and accept it when exactly one file matches, reporting the E10 error "is ambiguous" or "was not found" for several files or none and the warning W15 for an unreadable candidate. | When a link annotation uses the filename-stem resolution, Markdown OKF Studio SHALL accept the stem when exactly one Markdown file under the workspace folders and the bundle root matches, and report an error when several files or none match. |

### SwRS-MDOKFSTUDIO-FM-015

| | Old | New |
|---|---|---|
| Title | Each link value shows whether it resolves | A reader sees whether each link value resolves |
| Statement | When a properties table with annotated link values is rendered, the extension SHALL show each link on the first paint as a pending, keyboard-focusable link that can already be followed, in the colour of the surrounding text, unless its resolution is already known for the revision (shown resolved at once), and, about 150 ms later, replace the table in place so that a resolving link is a keyboard-focusable link whose tooltip starts with the workspace-relative path of the target, and an unresolved link shows its text followed by an error or warning mark and a plain label, with the full "[E10]" or "[W15]" message in a keyboard-focusable tooltip. | When a properties table with link values is rendered, Markdown OKF Studio SHALL show each link as pending on the first paint and then replace the table in place, so that a resolving link shows its target in a tooltip and an unresolved link shows an error or warning mark with its message. |

### SwRS-MDOKFSTUDIO-FM-016

| | Old | New |
|---|---|---|
| Title | A link tooltip shows the fields and an excerpt of the linked file | A reader sees fields and an excerpt of the linked file |
| Statement | When a link annotation lists `tooltip_shows_fields`, `preview_shows_fields` or `show_line_number`, the extension SHALL show the details of the resolved target with the link, adding to its tooltip one "name: value" line per listed field found in the target's frontmatter (counting only string, number and boolean values), showing beside it an excerpt of the listed preview fields and the line of its marker, refreshing them when the target changes on disk, and presenting the tooltip on hover and focus until it closes. | When a link annotation lists fields to show, Markdown OKF Studio SHALL show the details of the resolved target with the link, adding the listed frontmatter fields to its tooltip and an excerpt beside it, and refreshing them when the target changes on disk. |

### SwRS-MDOKFSTUDIO-FM-017

| | Old | New |
|---|---|---|
| Title | A resolving frontmatter link opens its target, others are refused with a warning | A writer follows a resolving link and is warned about the others |
| Statement | When a writer activates a frontmatter link (click or Enter in read mode, Cmd or Ctrl and click in edit mode), the extension SHALL open a resolving target in the editor at the marker line when the annotation has a `basename_marker`, keeping the query and fragment and recording the jump in the Back and Next history, and otherwise open nothing and show the warning "Markdown OKF-Schema Studio could not follow the link: {reason}" with the problem message as the reason. | When a writer activates a frontmatter link, Markdown OKF Studio SHALL open a resolving target in the editor at its marker line and record the jump in the Back and Next history. |

### SwRS-MDOKFSTUDIO-FM-018

| | Old | New |
|---|---|---|
| Title | Every schema violation is reported on its field or in a row of its own | A reviewer sees every schema violation on its field or in a row |
| Statement | When the frontmatter is validated against its schema, the extension SHALL apply the keywords of JSON Schema 2020-12 with formats and report every violation, on the row of the field concerned when it names one and in a row of its own otherwise. | When the frontmatter is validated against its schema, Markdown OKF Studio SHALL apply the keywords of JSON Schema 2020-12 with formats and report every violation, on the row of the field concerned when it names one and in a row of its own otherwise. |

### SwRS-MDOKFSTUDIO-FM-019

| | Old | New |
|---|---|---|
| Title | The frontmatter properties table collapses under its header and keeps its state across the page loads of a panel | A writer collapses the properties table and its state is kept |
| Statement | When a writer presses the toggle next to the Frontmatter properties title, the extension SHALL hide the table below the header, show it again on the next press, keep the state across content patches and edits of the open document, start every page loaded in the same panel in the state the panel last showed, and show the table expanded in a new preview. | When a writer presses the toggle next to the Frontmatter properties title, Markdown OKF Studio SHALL hide the table below the header, show it again on the next press, and keep that state across content patches, edits and page loads of the same panel. |

### SwRS-MDOKFSTUDIO-FM-020

| | Old | New |
|---|---|---|
| Title | The exported properties table opens on a click | A reader opens the exported properties table with a click |
| Statement | When the exported page has frontmatter properties, the extension SHALL write the properties table as a closed details element that opens on a click and, when the schema was found, shows the Description column. | When the exported page has frontmatter properties, Markdown OKF Studio SHALL write the properties table as a section closed at first that opens on a click and shows the Description column when the schema was found. |

### SwRS-MDOKFSTUDIO-FM-021

| | Old | New |
|---|---|---|
| Title | The Description column and the frontmatter properties keep the reader's state across the documents of a panel | A reader keeps the table state across the documents of a panel |
| Statement | When a reader moves to another document in the same preview panel, or the panel loads a page again, the extension SHALL start the page with the latest state of the Description column and of the frontmatter properties shown in that panel, each carried apart and held in the panel's memory only. | When a reader moves to another document in the same preview panel, or the panel loads a page again, Markdown OKF Studio SHALL start the page with the latest state of the Description column and of the frontmatter properties shown in that panel. |

### SwRS-MDOKFSTUDIO-FM-022

| | Old | New |
|---|---|---|
| Title | A schema pattern that could stall the host is not run | A reader sees a risky schema pattern skipped and flagged |
| Statement | When a schema pattern has a shape that can backtrack exponentially, or a value is longer than 2048 characters, the extension SHALL not match it, and SHALL show the field as not checked with a warning that names the pattern. | When a schema pattern can backtrack exponentially, or a value is longer than 2048 characters, Markdown OKF Studio SHALL not match it and show the field as not checked with a warning that names the pattern. |

### SwRS-MDOKFSTUDIO-FM-023

| | Old | New |
|---|---|---|
| Title | A click on a field in edit mode opens its editor in place | A writer opens a field editor in place with a click |
| Statement | When a writer clicks, or presses Enter or Space on, a name or value cell of the properties table in edit mode, the extension SHALL open a field editor inside that cell. | When a writer clicks, or presses Enter or Space on, a name or value cell of the properties table in edit mode, Markdown OKF Studio SHALL open a field editor inside that cell. |

### SwRS-MDOKFSTUDIO-FM-024

| | Old | New |
|---|---|---|
| Title | Enum, number, date, boolean and nullable fields use fitting controls | A writer edits typed fields with a fitting control |
| Statement | When a writer opens the editor of a schema enum, number, date, time, boolean or nullable field, the extension SHALL show the control that fits the type: a select offering the schema values for an enum, a native number, date or time input, a one-click toggle for a boolean and a Set to null button for a nullable field. | When a writer opens the editor of a schema enum, number, date, time, boolean or nullable field, Markdown OKF Studio SHALL show the control that fits the type: a select for an enum, a number, date or time input, a toggle for a boolean and a Set to null button for a nullable field. |

### SwRS-MDOKFSTUDIO-FM-025

| | Old | New |
|---|---|---|
| Title | Text values are edited as one or several lines | A writer edits a text value as one or several lines |
| Statement | When a writer edits the value of a text field, the extension SHALL show a text box in which Enter saves a one-line value, Enter adds a line in a multi-line value, Cmd or Ctrl+Enter saves, and the saved value keeps no trailing line break unless the original had one and is written as a YAML literal block when it holds line breaks. | When a writer edits the value of a text field, Markdown OKF Studio SHALL show a text box in which Enter saves a one-line value, Enter adds a line in a multi-line value and Cmd or Ctrl+Enter saves, writing a value with line breaks as a YAML literal block. |

### SwRS-MDOKFSTUDIO-FM-026

| | Old | New |
|---|---|---|
| Title | List fields and link lists are edited item by item | A writer edits a list field item by item |
| Statement | When a writer opens the editor of a list field, the extension SHALL show one text input per item, each with a drag handle and a remove button, an Add item button and no Save or Cancel button, and let the writer add, remove, reorder and save the items from the keyboard or by drag, with the known Markdown file stems offered on a list of filename-stem links. | When a writer opens the editor of a list field, Markdown OKF Studio SHALL show one text input per item with a drag handle and a remove button, and an Add item button, and let the writer add, remove, reorder and save the items from the keyboard or by drag. |

### SwRS-MDOKFSTUDIO-FM-027

| | Old | New |
|---|---|---|
| Title | The host refuses a value that breaks YAML, the field type or the schema, and ignores a malformed save message | A writer sees an invalid value refused and nothing changed |
| Statement | When the host receives a frontmatter save whose YAML value does not parse or is empty, or whose value does not fit the field type or the schema, the extension SHALL refuse it with "Invalid YAML value: {parser message}" for a YAML value and with the matching message otherwise, and change nothing; a previewFrontmatterSave message that does not name a non-empty editId and fieldName, or that carries a field outside its accepted shape, is ignored without a reply. | When the host receives a frontmatter save whose YAML value does not parse or is empty, or whose value does not fit the field type or the schema, Markdown OKF Studio SHALL refuse it with the matching message and change nothing. |

### SwRS-MDOKFSTUDIO-FM-028

| | Old | New |
|---|---|---|
| Title | A field editor saves a changed value and Escape cancels it | A writer saves a changed value and cancels with Escape |
| Statement | When a writer commits a field editor with Enter, with a checkbox change or by moving focus out of it, the extension SHALL post a save only when the value differs from the original, close the editor without a post on Escape, and show the progress and the outcome of the save in the editor. | When a writer commits a field editor with Enter, with a checkbox change or by moving focus out of it, Markdown OKF Studio SHALL post a save only when the value differs from the original, and show the progress and the outcome of the save in the editor. |

### SwRS-MDOKFSTUDIO-FM-029

| | Old | New |
|---|---|---|
| Title | A click on a field name renames the key | A writer renames a key by clicking its name |
| Statement | When a writer clicks a field name in edit mode, the extension SHALL open a key editor in the name cell whose suggestion list offers the schema keys not yet used, and rename the key from it on Enter or on leaving with a changed name, changing only the key text and keeping the comments. | When a writer clicks a field name in edit mode, Markdown OKF Studio SHALL open a key editor in the name cell that offers the schema keys not yet used, and rename the key on Enter or on leaving with a changed name. |

### SwRS-MDOKFSTUDIO-FM-030

| | Old | New |
|---|---|---|
| Title | The field action menu offers the missing schema fields or a custom key | A writer adds a schema field or a custom key from a menu |
| Statement | When a field editor is open, the extension SHALL show inside the edited row, after the control, a field action menu labelled "Frontmatter field actions" with an "Add field" button that adds a field chosen among the schema fields still missing or typed as a custom key. | When a field editor is open, Markdown OKF Studio SHALL show inside the edited row a field action menu with an Add field button that adds a field chosen among the schema fields still missing or typed as a custom key. |

### SwRS-MDOKFSTUDIO-FM-031

| | Old | New |
|---|---|---|
| Title | Remove field deletes exactly the lines of a non-required field | A writer removes the lines of a non-required field |
| Statement | When a field editor is open, the extension SHALL show in its field action menu a "Remove field" button for the edited row, which deletes exactly the lines of that field and keeps the comment lines above it, and which is disabled and refused by the host for a field the schema requires. | When a field editor is open, Markdown OKF Studio SHALL show in its field action menu a Remove field button for the edited row that deletes exactly the lines of that field and keeps the comment lines above it. |

### SwRS-MDOKFSTUDIO-FM-032

| | Old | New |
|---|---|---|
| Title | An added field is one inserted line where its row shows, and its editor opens | A writer sees an added field inserted where its row shows |
| Statement | When a writer adds a field, the extension SHALL insert it as one line where its row shows and open the editor of the new field once: with a schema right after the present field that precedes it in schema order or right before the next one when it comes first, without a schema after the row whose menu was used, else at the end of the block. | When a writer adds a field, Markdown OKF Studio SHALL insert it as one line where its row shows: with a schema after the present field that precedes it in schema order, without a schema after the row whose menu was used, else at the end of the block. |

### SwRS-MDOKFSTUDIO-FM-033

| | Old | New |
|---|---|---|
| Title | A frontmatter edit changes only the lines of its field | A writer sees a save change only the lines of its field |
| Statement | When a writer saves a value, the extension SHALL change only the lines of that field and keep comments, quoting style, spacing, fences, body and line endings byte-identical, and refuse an edit that would leave a block that does not parse or whose keys are not exactly the expected ones. | When a writer saves a value, Markdown OKF Studio SHALL change only the lines of that field and keep comments, quoting style, spacing, fences, body and line endings byte-identical. |

### SwRS-MDOKFSTUDIO-FM-034

| | Old | New |
|---|---|---|
| Title | A navigation saves the open field editor as an unchecked flush | A writer sees an open editor saved when a navigation occurs |
| Statement | When a navigation or a host flush request occurs while a field or key editor is open, the extension SHALL save the typed text as a flush before leaving, which the host writes as typed, skipping the type, YAML and schema checks. | When a navigation or a host flush request occurs while a field or key editor is open, Markdown OKF Studio SHALL save the typed text as a flush before leaving, written as typed without the type, YAML and schema checks. |

### SwRS-MDOKFSTUDIO-FM-035

| | Old | New |
|---|---|---|
| Title | (new split) | A writer sees the missing required fields named under the table |
| Statement | (new) | When the frontmatter lacks a field its schema requires, Markdown OKF Studio SHALL show a red line under the table that names the missing required fields. |

### SwRS-MDOKFSTUDIO-FM-036

| | Old | New |
|---|---|---|
| Title | (new split) | The host ignores a malformed frontmatter save message |
| Statement | (new) | When a frontmatter save message does not name a non-empty edit id and field name, or carries a field outside its accepted shape, Markdown OKF Studio SHALL ignore it without a reply. |

### SwRS-MDOKFSTUDIO-FM-037

| | Old | New |
|---|---|---|
| Title | (new split) | A writer sees the editor of an added field open once |
| Statement | (new) | When a writer adds a field, Markdown OKF Studio SHALL open the editor of the new field once and write a first plain value as a plain scalar when that reads back as the same string. |


## Checklist

- [x] titles third person, at most 70 characters, no final period
- [x] one EARS sentence, one SHALL, at most 60 words, description equals Normative text
- [x] no setting keys, message names, backticks, ms or px in title or statement
- [x] scenario headings carry a kind, scenarios list matches headings
- [x] user_need equals preserved intent, third person
- [x] SwRS section order; no Rationale or Use case diagram in a SwRS
- [x] splits with relates_to both ways, markers moved, baseline not grown
- [x] Links blocks regenerated
- [ ] indexes regenerated (left to `just requirements-update`)
- [ ] `just check`, `just requirements-update` (forbidden for this round)

## Gates run

- `uv run --no-sync --group requirements python scripts/check_requirement_wording.py requirements`: 0 warnings in the frontmatter scope (412 in other scopes).
- `just check-markers`: pass (591 in-force SwRS marked, 12 files on the marker baseline).
- `uv run --no-sync --group requirements okfreq validate --check-links --project-root .`: 0 errors, 41 warnings (broken cross-links in other scopes).
