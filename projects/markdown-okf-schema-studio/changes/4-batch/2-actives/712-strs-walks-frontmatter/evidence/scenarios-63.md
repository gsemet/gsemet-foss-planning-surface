# C12: the 63 scenarios of spec section 4

Every SwRS scenario of the 37 frontmatter SwRS has a marker (count: 245 scenarios, 0 unmarked). No scenario was removed.

| Scenario | How | Test |
| --- | --- | --- |
| FM-001 S1 | written | `core/frontmatter/frontmatterFence.test.ts`: frontmatter fence: a block closed by three dots is listed in the properties table, and the heading follows (written) |
| FM-002 S1 | completed | `visual/scenarioDefinitions2.ts`: frontmatter-schema/v22-properties-hidden-light-900 (marked) |
| FM-002 S2 | completed | `walks/frontmatter.test.ts`: FM-001 S1, the properties are read above the body and folded (completed) |
| FM-004 S3 | completed | `visual/scenarioDefinitions1.ts`: edit-paragraph-forced-cream (completed)<br>`visual/scenarioDefinitions1.ts`: okf-schema-table (completed)<br>`visual/scenarioDefinitions2.ts`: okf-schema-dark (completed)<br>`visual/scenarioDefinitions2.ts`: schema-validation-error-dark (completed)<br>`visual/scenarioDefinitions2.ts`: schema-validation-error-light (completed)<br>`visual/scenarioDefinitions2.ts`: frontmatter-schema/v36-schema-compile-error-cream-900 (written) |
| FM-004 S4 | completed | `visual/scenarioDefinitions1.ts`: edit-paragraph-forced-cream (completed)<br>`visual/scenarioDefinitions1.ts`: okf-schema-table (completed)<br>`visual/scenarioDefinitions2.ts`: okf-schema-dark (completed) |
| FM-005 S6 | completed | `core/state/boundedState.test.ts`: migration folds legacy keys into the map, preserves values and deletes the old keys (completed)<br>`core/state/boundedState.test.ts`: migration is a no-op without legacy keys and keeps newer map entries over legacy ones (marked) |
| FM-005 S7 | completed | `core/state/boundedState.test.ts`: loading ignores a malformed stored value (completed) |
| FM-006 S1 | written | `core/frontmatter/okfFrontmatter.test.ts`: findSchemaDirectory takes the nearest _schema folder above the document (written) |
| FM-007 S3 | written | `core/frontmatter/schemaRefBoundary.test.ts`: relative references: a cycle, a key of the file, a second use of a file and a missing file (written) |
| FM-007 S4 | written | `core/frontmatter/schemaRefBoundary.test.ts`: a standard JSON pointer fragment leaves the property without a schema and the schema does not compile (written) |
| FM-007 S9 | completed | `visual/scenarioDefinitions2.ts`: schema-validation-error-narrow (completed) |
| FM-008 S2 | completed | `core/frontmatter/schemaRegistry.test.ts`: deleting the schema falls back to the generic table (completed)<br>`core/frontmatter/schemaRegistry.test.ts`: a replaced schema applies, and reverting it is picked up again (completed) |
| FM-008 S4 | marked | `host-memory/preloadedSchemas.test.ts`: the page is validated against a schema preloaded from late files, and a changed schema is seen by its new time (marked) |
| FM-009 S5 | written | `core/frontmatter/propertiesTable.test.ts`: the row tooltip names the title, the description and the allowed values, then the enum message (written) |
| FM-009 S7 | written | `core/frontmatter/okfFrontmatter.test.ts`: a key named like an object member is declared only when the schema declares it (written) |
| FM-010 S4 | written | `page/runtimeScroll.test.ts`: the badge click with only an info row scrolls nothing and highlights nothing (written; round 3 sets up the info row) |
| FM-011 S1 | completed | `page/runtimeFrontmatterFields.test.ts`: T30: previewPropertiesTable replaces the properties section in place (completed) |
| FM-011 S2 | written | `session/linkEnrichment.test.ts`: a table that changes while the page is not ready loads the whole document instead of patching (written) |
| FM-012 S5 | written | `core/frontmatter/fileLinks.holes.test.ts`: each resolution is accepted with the plain and with the wikilink syntax (written) |
| FM-012 S7 | written | `core/frontmatter/fileLinks.holes.test.ts`: a fragment and a query stay with a link that resolves (written) |
| FM-013 S1 | completed | `core/frontmatter/fileLinks.holes.test.ts`: bundle-relative and project-relative targets start from their own root, and bundle-relative-stem adds .md (completed)<br>`core/frontmatter/linkFiles.memory.test.ts`: document-relative, bundle and project links resolve through the port (completed) |
| FM-013 S5 | marked | `core/frontmatter/diagReq.frontmatter.requirements.test.ts`: a bundle-relative target cannot leave its root, by path or through a symbolic link (marked)<br>`core/frontmatter/fileLinks.holes.test.ts`: a missing root is reported by its kind, and a target leaving its root is refused before the disk is read (marked) |
| FM-013 S7 | written | `core/frontmatter/fileLinks.test.ts`: a configured root is the one used, and one that is not a folder is unavailable with no fall back (written) |
| FM-013 S8 | written | `core/frontmatter/fileLinks.test.ts`: a configured root is the one used, and one that is not a folder is unavailable with no fall back (written) |
| FM-015 S4 | marked | `core/frontmatter/propertiesTable.test.ts`: linkStatusLabel maps every diagnostic family to a plain label (marked) |
| FM-016 S5 | written | `core/frontmatter/fileLinks.test.ts`: a line label needs the marker and the identity on one line, the identity being the field or the document name (written) |
| FM-016 S7 | completed | `page/runtimeScroll.test.ts`: an invalid link span shows its full message in a tooltip on keyboard focus (marked)<br>`page/runtimeScroll.test.ts`: a pending link never opens a tooltip (marked)<br>`page/runtimeScroll.test.ts`: switching frontmatter tooltip links removes the old tooltip and absent ARIA metadata (completed)<br>`core/frontmatter/propertiesTable.test.ts`: invalid links show an icon and a plain label instead of the error code (marked)<br>Round 3, for the two rows added to S7: `walks/frontmatter.test.ts`: the link that has the keyboard keeps it, with its tooltip, when the page updates the table (written)<br>`walks/frontmatter.test.ts`: a link out of view keeps its tooltip when its focus scrolls the page to it (written; also S8) |
| FM-017 S2 | completed | `session/frontmatterOnce.test.ts`: a click on a filename-stem link resolves it again, and the next analysis resolves every link again (marked)<br>`session/links.test.ts`: a link whose marker no line of the target carries still opens the target, at the top (written) |
| FM-019 S2 | completed | `page/runtimeFrontmatterFields.test.ts`: the frontmatter toggle collapses the table, survives a content patch and starts expanded on a fresh page (marked) |
| FM-019 S4 | written | `page/runtimeFrontmatterFields.test.ts`: a press of the frontmatter toggle posts previewState with viewToggle and both states (marked)<br>`page/runtimeFrontmatterFields.test.ts`: Enter or Space on the table toggle stays the button's own activation and opens no editor (written) |
| FM-020 S2 | completed | `core/export/htmlExport.test.ts`: a properties table without a schema keeps its two columns inside the closed details (marked)<br>`core/export/htmlExport.test.ts`: with the properties table turned off the exported file has no properties element (written) |
| FM-023 S1 | written | `page/fmtableReqFrontmatter.requirements.test.ts`: a click, Enter or Space on a text value cell opens an editor labelled after the field, inside the cell (written) |
| FM-023 S4 | marked | `page/runtimeFrontmatterFields.test.ts`: T21: in edit mode a plain click on an okf link opens the field editor and does not navigate (marked)<br>`page/runtimeFrontmatterFields.test.ts`: T21: Cmd or Ctrl click on an okf link in edit mode still navigates (marked)<br>`page/runtimeFrontmatterFields.test.ts`: T21: in reading mode a click on an okf link navigates (marked) |
| FM-024 S5 | completed | `page/fmtableReqFrontmatter.requirements.test.ts`: the number input carries no schema limits and a value out of range is refused at save time (marked) |
| FM-024 S6 | completed | `page/runtimeFrontmatterEditor.test.ts`: one click on a true boolean value cell saves false (completed) |
| FM-024 S7 | written | `page/runtimeFrontmatterEditor.test.ts`: boolean frontmatter values use a checkbox and save on change (marked)<br>`page/runtimeFrontmatterEditor.test.ts`: a boolean without a schema opens the YAML editor: no one-click toggle (written)<br>`page/runtimeFrontmatterEditor.test.ts`: clicking a boolean name cell still opens the key editor and reading mode does nothing (marked) |
| FM-024 S8 | completed | `page/runtimeFrontmatterEditor.test.ts`: nullable scalar editor can set its value to null (completed) |
| FM-024 S9 | completed | `page/runtimeFrontmatterEditor.test.ts`: edit mode exposes schema enum controls and saves the selected value (completed)<br>`page/runtimeFrontmatterEditor.test.ts`: nullable list editor can set its value as null (completed) |
| FM-025 S2 | completed | `page/runtimeFrontmatterEditor.test.ts`: Enter in a multi-line frontmatter text value inserts a line; Cmd/Ctrl+Enter saves (marked) |
| FM-025 S3 | completed | `page/runtimeFrontmatterEditor.test.ts`: Enter saves a one-line frontmatter text field and Shift+Enter does not (completed) |
| FM-025 S4 | completed | `page/runtimeFrontmatterEditor.test.ts`: saving a frontmatter text field strips trailing line breaks unless the original had one (completed) |
| FM-025 S6 | written | `walks/frontmatter.test.ts`: without a schema, an object is edited as YAML in a box of at most 20 rows (written) |
| FM-025 S7 | written | `page/fmtableReqFrontmatter.requirements.test.ts`: the YAML box of a field just added starts empty, not with the two quote characters (written) |
| FM-026 S1 | written | `page/runtimeFrontmatterFields.test.ts`: a list editor shows one labelled input per item, each with a handle and a remove button, and no Save or Cancel (written) |
| FM-026 S4 | completed | `page/runtimeFrontmatterFields.test.ts`: T21: Enter in an empty last list item removes it and saves the list (marked)<br>`page/runtimeFrontmatterFields.test.ts`: T21: Backspace in an empty middle list item removes it and focuses the previous input (marked)<br>`page/runtimeFrontmatterFields.test.ts`: T21: Backspace in an empty first item focuses the next input, and in the only item the add button (marked)<br>`page/runtimeFrontmatterFields.test.ts`: T21: Backspace in a non-empty list item is left to the browser (marked)<br>`page/runtimeFrontmatterFields.test.ts`: T21: Enter while composing or with Shift or Alt does not touch the list (completed) |
| FM-026 S5 | completed | `page/runtimeFrontmatterEditor.test.ts`: frontmatter list editor supports add, reorder, remove, and direct array saves (completed) |
| FM-026 S6 | marked | `page/runtimeFrontmatterEditor.test.ts`: list dragging shows the insertion boundary, reorders items, and suppresses drag blur saves (marked) |
| FM-027 S2 | completed | `core/edits/frontmatterEdit.test.ts`: a YAML value is parsed; invalid YAML is refused unless the save is a flush (completed) |
| FM-027 S4 | completed | `core/edits/frontmatterEdit.test.ts`: a value fits its field type only with a schema and a known type (completed) |
| FM-027 S7 | written | `core/edits/frontmatterEdit.test.ts`: a stale field, a bad new key and a value of the wrong type are refused (marked)<br>`session/frontmatterOnce.test.ts`: a save that names a revision the document has moved past is refused as stale and writes nothing (written) |
| FM-030 S4 | written | `page/runtimeFrontmatterFields.test.ts`: without schema fields the Add button waits for a typed name and adds it after the open row (written) |
| FM-030 S5 | written | `page/runtimeFrontmatterFields.test.ts`: without schema fields the Add button waits for a typed name and adds it after the open row (written) |
| FM-031 S3 | marked | `core/frontmatter/frontmatterPreservation.test.ts`: structural F2 remove tags deletes exactly the sequence lines (marked)<br>`core/frontmatter/frontmatterPreservation.test.ts`: removing the only field leaves a valid empty mapping (marked) |
| FM-031 S5 | completed | `core/edits/frontmatterEdit.test.ts`: a remove may not leave a required field newly missing (marked)<br>`session/frontmatterOnce.test.ts`: a remove of a required field is answered with its refusal and writes nothing (written) |
| FM-033 S4 | marked | `core/frontmatter/frontmatterPreservation.test.ts`: structural F1 add of a list uses the compact sequence style (marked) |
| FM-034 S2 | written | `page/runtimeEditorFlush.test.ts`: CR 025: a number field with a bad number is refused on Enter but sent as typed on a flush (marked)<br>`page/runtimeEditorFlush.test.ts`: CR 025: a key typed with surrounding spaces is trimmed on a flush and refused otherwise (marked)<br>`page/runtimeEditorFlush.test.ts`: CR 025: a key editor emptied before a flush keeps the old key (written) |
| FM-034 S7 | completed | `page/runtimeEditorFlush.test.ts`: CR 025: a normal frontmatter save does not carry the flush flag (completed) |
| FM-034 S8 | completed | `page/runtimeEditorFlush.test.ts`: CR 025: Back right after a refused blur save posts the flush save before previewHistoryGo (marked) |
| FM-034 S9 | completed | `page/runtimeEditorFlush.test.ts`: CR 025: a blur save accepted before a host flush is not saved twice (marked)<br>`page/runtimeEditorFlush.test.ts`: CR 025: a host flush whose pending save gets no result still answers after a bounded wait (completed) |
| FM-036 S1 | completed | `core/protocol/pageToHost.test.ts`: previewFrontmatterSave is refused without a field name, an edit id, or a value or a removal (completed) |
| FM-037 S2 | marked | `page/runtimeFrontmatterFields.test.ts`: T25: a reload of the render that posted the add keeps the pending edit for the next render (marked)<br>`page/runtimeFrontmatterFields.test.ts`: T25: a later render does not reopen an editor that was already opened for the pending edit (marked) |
| FM-037 S3 | marked | `page/runtimeFrontmatterFields.test.ts`: T25: a pending frontmatter edit outside edit mode or for a missing row is dropped (marked)<br>`page/runtimeFrontmatterFields.test.ts`: T25: an error result clears the pending frontmatter edit (marked) |
| FM-037 S5 | written | `core/edits/frontmatterEdit.test.ts`: the plain style is accepted only for a field whose current value is the empty string (written)<br>`core/frontmatter/okfFrontmatter.test.ts`: T41: plainScalar writes a new custom key's text unquoted only when safe (completed)<br>`core/frontmatter/okfFrontmatter.test.ts`: T41: plainScalar quotes a date-like value (marked)<br>`page/runtimeFrontmatterEditor.test.ts`: T41: an existing field's save does not ask for a plain scalar (marked) |

## Round 2: markers whose test did not assert the outcome

Each was completed or moved; the table above names the test that now carries it.

| Scenario | What no marked test asserted |
| --- | --- |
| FM-001 S1 | the table is at the top, and the heading follows in the built page |
| FM-002 S1 | the heading is at the top when the properties are hidden |
| FM-002 S2 | the table is shown above the heading (the marked test only read defaults) |
| FM-004 S3 | the red background of the error row, in cream too |
| FM-011 S1 | open editors are left untouched |
| FM-016 S1 | the tooltip lists the path, then owner and count (not among the 63) |
| FM-016 S7 | the invalid value is a span that takes the focus |
| FM-017 S2 | the link is then opened |
| FM-019 S2 | the toggle is expanded again (the assertion could not fail) |
| FM-019 S4 | the Description column does not change the state of the table |
| FM-020 S2 | a table of a document without a schema, drawn by the product, has no Description column |
| FM-024 S4 | Enter adds a line in the YAML box before the save (not among the 63; marker taken over from the wrong S6) |
| FM-024 S5 | no text length or pattern limit |
| FM-024 S6 | one save only |
| FM-024 S9 | the set-null button is in the list editor |
| FM-025 S2 | Ctrl+Enter, besides Cmd+Enter |
| FM-025 S6 | the YAML box of an object: its label, 2 to 20 rows, Enter adds a line |
| FM-031 S5 | the document is unchanged |
| FM-034 S7 | a navigation flush carries the flag |
| FM-034 S8 | the editor is enabled again after the refusal |

## Markers corrected, added and removed (against the base)

A '-' line names a marker that no longer stands at that test: it was moved to the right scenario or dropped as wrong.

```text
-	tests_req SwRS-MDOKFSTUDIO-FM-029#S1	test/core/edits/frontmatterEdit.test.ts	a stale field, a bad new key and a value of the wrong type are refused
+	tests_req SwRS-MDOKFSTUDIO-FM-027#S2	test/core/edits/frontmatterEdit.test.ts	a YAML value is parsed; invalid YAML is refused unless the save is a flush
+	tests_req SwRS-MDOKFSTUDIO-FM-027#S7	test/core/edits/frontmatterEdit.test.ts	a stale field, a bad new key and a value of the wrong type are refused
+	tests_req SwRS-MDOKFSTUDIO-FM-027#S4	test/core/edits/frontmatterEdit.test.ts	a value fits its field type only with a schema and a known type
+	tests_req SwRS-MDOKFSTUDIO-FM-031#S5	test/core/edits/frontmatterEdit.test.ts	a remove may not leave a required field newly missing
+	tests_req SwRS-MDOKFSTUDIO-FM-037#S5	test/core/edits/frontmatterEdit.test.ts	the plain style is accepted only for a field whose current value is the empty string
+	tests_req SwRS-MDOKFSTUDIO-FM-020#S2	test/core/export/htmlExport.test.ts	a properties table without a schema keeps its two columns inside the closed details
+	tests_req SwRS-MDOKFSTUDIO-FM-020#S2	test/core/export/htmlExport.test.ts	with the properties table turned off the exported file has no properties element
+	tests_req SwRS-MDOKFSTUDIO-FM-013#S5	test/core/frontmatter/diagReq.frontmatter.requirements.test.ts	a bundle-relative target cannot leave its root, by path or through a symbolic link
-	tests_req SwRS-MDOKFSTUDIO-FM-012#S3	test/core/frontmatter/fileLinks.holes.test.ts	without a workspace folder the navigation root is the folder of the document, and with one it is that folder
-	tests_req SwRS-MDOKFSTUDIO-FM-016#S6	test/core/frontmatter/fileLinks.holes.test.ts	bundle-relative and project-relative targets start from their own root, and bundle-relative-stem adds .md
+	tests_req SwRS-MDOKFSTUDIO-FM-013#S11	test/core/frontmatter/fileLinks.holes.test.ts	without a workspace folder the navigation root is the folder of the document, and with one it is that folder
+	tests_req SwRS-MDOKFSTUDIO-FM-012#S5	test/core/frontmatter/fileLinks.holes.test.ts	each resolution is accepted with the plain and with the wikilink syntax
+	tests_req SwRS-MDOKFSTUDIO-FM-012#S7	test/core/frontmatter/fileLinks.holes.test.ts	a fragment and a query stay with a link that resolves
+	tests_req SwRS-MDOKFSTUDIO-FM-013#S1	test/core/frontmatter/fileLinks.holes.test.ts	bundle-relative and project-relative targets start from their own root, and bundle-relative-stem adds .md
+	tests_req SwRS-MDOKFSTUDIO-FM-013#S5	test/core/frontmatter/fileLinks.holes.test.ts	a missing root is reported by its kind, and a target leaving its root is refused before the disk is read
+	tests_req SwRS-MDOKFSTUDIO-FM-013#S7	test/core/frontmatter/fileLinks.test.ts	a configured root is the one used, and one that is not a folder is unavailable with no fall back
+	tests_req SwRS-MDOKFSTUDIO-FM-013#S8	test/core/frontmatter/fileLinks.test.ts	a configured root is the one used, and one that is not a folder is unavailable with no fall back
+	tests_req SwRS-MDOKFSTUDIO-FM-016#S5	test/core/frontmatter/fileLinks.test.ts	a line label needs the marker and the identity on one line, the identity being the field or the document name
-	tests_req SwRS-MDOKFSTUDIO-FM-016#S6	test/core/frontmatter/frontmatterFence.test.ts	linked file details read the frontmatter of a BOM-prefixed file
+	tests_req SwRS-MDOKFSTUDIO-FM-001#S1	test/core/frontmatter/frontmatterFence.test.ts	frontmatter fence: a block closed by three dots is listed in the properties table, and the heading follows
+	tests_req SwRS-MDOKFSTUDIO-FM-016#S2	test/core/frontmatter/frontmatterFence.test.ts	linked file details read the frontmatter of a BOM-prefixed file
-	tests_req SwRS-MDOKFSTUDIO-FM-029#S6	test/core/frontmatter/frontmatterPreservation.test.ts	structural F2 rename title to heading keeps the trailing comment
+	tests_req SwRS-MDOKFSTUDIO-FM-031#S3	test/core/frontmatter/frontmatterPreservation.test.ts	structural F2 remove tags deletes exactly the sequence lines
+	tests_req SwRS-MDOKFSTUDIO-FM-031#S3	test/core/frontmatter/frontmatterPreservation.test.ts	removing the only field leaves a valid empty mapping
+	tests_req SwRS-MDOKFSTUDIO-FM-033#S4	test/core/frontmatter/frontmatterPreservation.test.ts	structural F1 add of a list uses the compact sequence style
-	tests_req SwRS-MDOKFSTUDIO-FM-015#S2	test/core/frontmatter/linkFiles.memory.test.ts	document-relative, bundle and project links resolve through the port
-	tests_req SwRS-MDOKFSTUDIO-FM-015#S7	test/core/frontmatter/linkFiles.memory.test.ts	document-relative, bundle and project links resolve through the port
+	tests_req SwRS-MDOKFSTUDIO-FM-013#S1	test/core/frontmatter/linkFiles.memory.test.ts	document-relative, bundle and project links resolve through the port
+	tests_req SwRS-MDOKFSTUDIO-FM-013#S3	test/core/frontmatter/linkFiles.memory.test.ts	document-relative, bundle and project links resolve through the port
-	tests_req SwRS-MDOKFSTUDIO-FM-018#S3	test/core/frontmatter/okfFrontmatter.test.ts	analyzeFrontmatter attaches nested link results to the parent field
-	tests_req SwRS-MDOKFSTUDIO-FM-018#S3	test/core/frontmatter/okfFrontmatter.test.ts	strict mode warns on unknown fields; lenient mode does not
-	tests_req SwRS-MDOKFSTUDIO-FM-037#S1	test/core/frontmatter/okfFrontmatter.test.ts	T41: beforeField inserts above the named field with a one-line diff
+	tests_req SwRS-MDOKFSTUDIO-FM-006#S1	test/core/frontmatter/okfFrontmatter.test.ts	findSchemaDirectory takes the nearest _schema folder above the document
+	tests_req SwRS-MDOKFSTUDIO-FM-009#S7	test/core/frontmatter/okfFrontmatter.test.ts	a key named like an object member is declared only when the schema declares it
+	tests_req SwRS-MDOKFSTUDIO-FM-012#S2	test/core/frontmatter/okfFrontmatter.test.ts	analyzeFrontmatter attaches nested link results to the parent field
+	tests_req SwRS-MDOKFSTUDIO-FM-018#S3	test/core/frontmatter/okfFrontmatter.test.ts	a required field the document lacks is listed last, empty, with its error
+	tests_req SwRS-MDOKFSTUDIO-FM-037#S5	test/core/frontmatter/okfFrontmatter.test.ts	T41: plainScalar quotes a date-like value
+	tests_req SwRS-MDOKFSTUDIO-FM-037#S5	test/core/frontmatter/okfFrontmatter.test.ts	T41: plainScalar writes a new custom key's text unquoted only when safe
-	tests_req SwRS-MDOKFSTUDIO-FM-003#S3	test/core/frontmatter/propertiesTable.test.ts	a long key carries its full name as tooltip, a short key keeps the row tooltip
-	tests_req SwRS-MDOKFSTUDIO-FM-004#S5	test/core/frontmatter/propertiesTable.test.ts	caps long list previews and reports omitted items
-	tests_req SwRS-MDOKFSTUDIO-FM-004#S5	test/core/frontmatter/propertiesTable.test.ts	escapes list preview items without truncating short lists
-	tests_req SwRS-MDOKFSTUDIO-FM-004#S5	test/core/frontmatter/propertiesTable.test.ts	renders empty lists without a phantom preview item
+	tests_req SwRS-MDOKFSTUDIO-FM-003#S5	test/core/frontmatter/propertiesTable.test.ts	a long key carries its full name as tooltip, a short key keeps the row tooltip
+	tests_req SwRS-MDOKFSTUDIO-FM-004#S2	test/core/frontmatter/propertiesTable.test.ts	renders empty lists without a phantom preview item
+	tests_req SwRS-MDOKFSTUDIO-FM-009#S5	test/core/frontmatter/propertiesTable.test.ts	the row tooltip names the title, the description and the allowed values, then the enum message
+	tests_req SwRS-MDOKFSTUDIO-FM-015#S4	test/core/frontmatter/propertiesTable.test.ts	linkStatusLabel maps every diagnostic family to a plain label
+	tests_req SwRS-MDOKFSTUDIO-FM-016#S1	test/core/frontmatter/propertiesTable.test.ts	a link's tooltip lists its path, then the listed fields of the target
+	tests_req SwRS-MDOKFSTUDIO-FM-016#S7	test/core/frontmatter/propertiesTable.test.ts	invalid links show an icon and a plain label instead of the error code
+	tests_req SwRS-MDOKFSTUDIO-FM-007#S3	test/core/frontmatter/schemaRefBoundary.test.ts	relative references: a cycle, a key of the file, a second use of a file and a missing file
+	tests_req SwRS-MDOKFSTUDIO-FM-007#S4	test/core/frontmatter/schemaRefBoundary.test.ts	a standard JSON pointer fragment leaves the property without a schema and the schema does not compile
+	tests_req SwRS-MDOKFSTUDIO-FM-008#S2	test/core/frontmatter/schemaRegistry.test.ts	a replaced schema applies, and reverting it is picked up again
+	tests_req SwRS-MDOKFSTUDIO-FM-008#S2	test/core/frontmatter/schemaRegistry.test.ts	deleting the schema falls back to the generic table
+	tests_req SwRS-MDOKFSTUDIO-FM-036#S1	test/core/protocol/pageToHost.test.ts	previewFrontmatterSave is refused without a field name, an edit id, or a value or a removal
+	tests_req SwRS-MDOKFSTUDIO-FM-005#S6	test/core/state/boundedState.test.ts	migration folds legacy keys into the map, preserves values and deletes the old keys
+	tests_req SwRS-MDOKFSTUDIO-FM-005#S6	test/core/state/boundedState.test.ts	migration is a no-op without legacy keys and keeps newer map entries over legacy ones
+	tests_req SwRS-MDOKFSTUDIO-FM-005#S7	test/core/state/boundedState.test.ts	loading ignores a malformed stored value
+	tests_req SwRS-MDOKFSTUDIO-FM-008#S4	test/host-memory/preloadedSchemas.test.ts	the page is validated against a schema preloaded from late files, and a changed schema is seen by its new time
+	accepts_req StRS-MDOKFSTUDIO-FM-001#S1	test/integration/acceptance/frontmatter-schema.acceptance.ts	readsAndFoldsTheProperties
+	accepts_req StRS-MDOKFSTUDIO-FM-001#S2	test/integration/acceptance/frontmatter-schema.acceptance.ts	showsAChangedValueBeforeTheNextRender
+	accepts_req StRS-MDOKFSTUDIO-FM-002#S1	test/integration/acceptance/frontmatter-schema.acceptance.ts	loadsTheNearestSchema
+	accepts_req StRS-MDOKFSTUDIO-FM-002#S2	test/integration/acceptance/frontmatter-schema.acceptance.ts	showsTwoColumnsWithoutAType
+	accepts_req StRS-MDOKFSTUDIO-FM-004#S1	test/integration/previewEditing.test.ts	stepImplementationLink
-	tests_req SwRS-MDOKFSTUDIO-FM-006#S4	test/integration/previewEditingSchemaSteps.ts	stepSchemaProblem
-	tests_req SwRS-MDOKFSTUDIO-FM-007#S7	test/integration/previewEditingSchemaSteps.ts	stepSchemaProblem
+	accepts_req StRS-MDOKFSTUDIO-FM-003#S1	test/integration/previewEditingSchemaSteps.ts	stepSchemaOrderAndBadge
+	tests_req SwRS-MDOKFSTUDIO-FM-006#S2	test/integration/previewEditingSchemaSteps.ts	stepSchemaProblem
+	accepts_req StRS-MDOKFSTUDIO-FM-004#S2	test/integration/realInput/frontmatterFields.ts	scenarioReadableLinkDiagnostics
-	tests_req SwRS-MDOKFSTUDIO-FM-024#S1	test/integration/realInput/qa210Replays.ts	scenarioSchemalessNumberCommits
-	tests_req SwRS-MDOKFSTUDIO-FM-024#S2	test/integration/realInput/qa210Replays.ts	scenarioSchemalessNumberCommits
+	accepts_req StRS-MDOKFSTUDIO-FM-007#S1	test/integration/realInput/qa210Replays.ts	scenarioFieldBlurMinimalDiff
+	tests_req SwRS-MDOKFSTUDIO-FM-024#S4	test/integration/realInput/qa210Replays.ts	scenarioSchemalessNumberCommits
+	accepts_req StRS-MDOKFSTUDIO-FM-005#S1	test/integration/realInput/textEditing.ts	scenarioEnterCommitsTextField
+	accepts_req StRS-MDOKFSTUDIO-FM-006#S1	test/integration/realInput/textEditing.ts	scenarioFrontmatterStructuralMinimalPatch
+	tests_req SwRS-MDOKFSTUDIO-WORK-015#S11	test/page/contentPatchDeltaInChromium.test.ts	a delta applies after the properties table was replaced in place
+	tests_req SwRS-MDOKFSTUDIO-FM-023#S1	test/page/fmtableReqFrontmatter.requirements.test.ts	a click, Enter or Space on a text value cell opens an editor labelled after the field, inside the cell
+	tests_req SwRS-MDOKFSTUDIO-FM-024#S2	test/page/fmtableReqFrontmatter.requirements.test.ts	an enum value outside the schema starts on the disabled placeholder, and a pick saves only on Enter or blur
+	tests_req SwRS-MDOKFSTUDIO-FM-024#S5	test/page/fmtableReqFrontmatter.requirements.test.ts	the number input carries no schema limits and a value out of range is refused at save time
+	tests_req SwRS-MDOKFSTUDIO-FM-025#S7	test/page/fmtableReqFrontmatter.requirements.test.ts	the YAML box of a field just added starts empty, not with the two quote characters
+	tests_req SwRS-MDOKFSTUDIO-WORK-015#S11	test/page/modules/contentMorph.test.ts	a table swapped in or out of the content is counted by the next delta
+	tests_req SwRS-MDOKFSTUDIO-FM-034#S2	test/page/runtimeEditorFlush.test.ts	CR 025: a number field with a bad number is refused on Enter but sent as typed on a flush
+	tests_req SwRS-MDOKFSTUDIO-FM-034#S2	test/page/runtimeEditorFlush.test.ts	CR 025: a key typed with surrounding spaces is trimmed on a flush and refused otherwise
+	tests_req SwRS-MDOKFSTUDIO-FM-034#S2	test/page/runtimeEditorFlush.test.ts	CR 025: a key editor emptied before a flush keeps the old key
+	tests_req SwRS-MDOKFSTUDIO-FM-034#S7	test/page/runtimeEditorFlush.test.ts	CR 025: a normal frontmatter save does not carry the flush flag
+	tests_req SwRS-MDOKFSTUDIO-FM-034#S8	test/page/runtimeEditorFlush.test.ts	CR 025: Back right after a refused blur save posts the flush save before previewHistoryGo
+	tests_req SwRS-MDOKFSTUDIO-FM-034#S9	test/page/runtimeEditorFlush.test.ts	CR 025: a blur save accepted before a host flush is not saved twice
+	tests_req SwRS-MDOKFSTUDIO-FM-034#S9	test/page/runtimeEditorFlush.test.ts	CR 025: a host flush whose pending save gets no result still answers after a bounded wait
+	tests_req SwRS-MDOKFSTUDIO-FM-024#S9	test/page/runtimeFrontmatterEditor.test.ts	edit mode exposes schema enum controls and saves the selected value
+	tests_req SwRS-MDOKFSTUDIO-FM-024#S6	test/page/runtimeFrontmatterEditor.test.ts	one click on a true boolean value cell saves false
+	tests_req SwRS-MDOKFSTUDIO-FM-024#S7	test/page/runtimeFrontmatterEditor.test.ts	a boolean without a schema opens the YAML editor: no one-click toggle
+	tests_req SwRS-MDOKFSTUDIO-FM-024#S7	test/page/runtimeFrontmatterEditor.test.ts	boolean frontmatter values use a checkbox and save on change
+	tests_req SwRS-MDOKFSTUDIO-FM-024#S7	test/page/runtimeFrontmatterEditor.test.ts	clicking a boolean name cell still opens the key editor and reading mode does nothing
+	tests_req SwRS-MDOKFSTUDIO-FM-024#S8	test/page/runtimeFrontmatterEditor.test.ts	nullable scalar editor can set its value to null
+	tests_req SwRS-MDOKFSTUDIO-FM-024#S9	test/page/runtimeFrontmatterEditor.test.ts	nullable list editor can set its value as null
+	tests_req SwRS-MDOKFSTUDIO-FM-025#S3	test/page/runtimeFrontmatterEditor.test.ts	Enter saves a one-line frontmatter text field and Shift+Enter does not
+	tests_req SwRS-MDOKFSTUDIO-FM-025#S2	test/page/runtimeFrontmatterEditor.test.ts	Enter in a multi-line frontmatter text value inserts a line; Cmd/Ctrl+Enter saves
+	tests_req SwRS-MDOKFSTUDIO-FM-025#S4	test/page/runtimeFrontmatterEditor.test.ts	saving a frontmatter text field strips trailing line breaks unless the original had one
+	tests_req SwRS-MDOKFSTUDIO-FM-026#S5	test/page/runtimeFrontmatterEditor.test.ts	frontmatter list editor supports add, reorder, remove, and direct array saves
+	tests_req SwRS-MDOKFSTUDIO-FM-026#S6	test/page/runtimeFrontmatterEditor.test.ts	list dragging shows the insertion boundary, reorders items, and suppresses drag blur saves
+	tests_req SwRS-MDOKFSTUDIO-FM-037#S5	test/page/runtimeFrontmatterEditor.test.ts	T41: an existing field's save does not ask for a plain scalar
+	tests_req SwRS-MDOKFSTUDIO-FM-011#S1	test/page/runtimeFrontmatterFields.test.ts	T30: previewPropertiesTable replaces the properties section in place
+	tests_req SwRS-MDOKFSTUDIO-FM-019#S2	test/page/runtimeFrontmatterFields.test.ts	the frontmatter toggle collapses the table, survives a content patch and starts expanded on a fresh page
+	tests_req SwRS-MDOKFSTUDIO-FM-019#S4	test/page/runtimeFrontmatterFields.test.ts	Enter or Space on the table toggle stays the button's own activation and opens no editor
+	tests_req SwRS-MDOKFSTUDIO-FM-019#S4	test/page/runtimeFrontmatterFields.test.ts	a press of the frontmatter toggle posts previewState with viewToggle and both states
+	tests_req SwRS-MDOKFSTUDIO-FM-023#S4	test/page/runtimeFrontmatterFields.test.ts	T21: Cmd or Ctrl click on an okf link in edit mode still navigates
+	tests_req SwRS-MDOKFSTUDIO-FM-023#S4	test/page/runtimeFrontmatterFields.test.ts	T21: in edit mode a plain click on an okf link opens the field editor and does not navigate
+	tests_req SwRS-MDOKFSTUDIO-FM-023#S4	test/page/runtimeFrontmatterFields.test.ts	T21: in reading mode a click on an okf link navigates
+	tests_req SwRS-MDOKFSTUDIO-FM-026#S1	test/page/runtimeFrontmatterFields.test.ts	a list editor shows one labelled input per item, each with a handle and a remove button, and no Save or Cancel
+	tests_req SwRS-MDOKFSTUDIO-FM-026#S4	test/page/runtimeFrontmatterFields.test.ts	T21: Backspace in a non-empty list item is left to the browser
+	tests_req SwRS-MDOKFSTUDIO-FM-026#S4	test/page/runtimeFrontmatterFields.test.ts	T21: Backspace in an empty first item focuses the next input, and in the only item the add button
+	tests_req SwRS-MDOKFSTUDIO-FM-026#S4	test/page/runtimeFrontmatterFields.test.ts	T21: Backspace in an empty middle list item removes it and focuses the previous input
+	tests_req SwRS-MDOKFSTUDIO-FM-026#S4	test/page/runtimeFrontmatterFields.test.ts	T21: Enter in an empty last list item removes it and saves the list
+	tests_req SwRS-MDOKFSTUDIO-FM-026#S4	test/page/runtimeFrontmatterFields.test.ts	T21: Enter while composing or with Shift or Alt does not touch the list
+	tests_req SwRS-MDOKFSTUDIO-FM-030#S4	test/page/runtimeFrontmatterFields.test.ts	without schema fields the Add button waits for a typed name and adds it after the open row
+	tests_req SwRS-MDOKFSTUDIO-FM-030#S5	test/page/runtimeFrontmatterFields.test.ts	without schema fields the Add button waits for a typed name and adds it after the open row
+	tests_req SwRS-MDOKFSTUDIO-FM-037#S2	test/page/runtimeFrontmatterFields.test.ts	T25: a later render does not reopen an editor that was already opened for the pending edit
+	tests_req SwRS-MDOKFSTUDIO-FM-037#S2	test/page/runtimeFrontmatterFields.test.ts	T25: a reload of the render that posted the add keeps the pending edit for the next render
+	tests_req SwRS-MDOKFSTUDIO-FM-037#S3	test/page/runtimeFrontmatterFields.test.ts	T25: a pending frontmatter edit outside edit mode or for a missing row is dropped
+	tests_req SwRS-MDOKFSTUDIO-FM-037#S3	test/page/runtimeFrontmatterFields.test.ts	T25: an error result clears the pending frontmatter edit
+	tests_req SwRS-MDOKFSTUDIO-FM-010#S4	test/page/runtimeScroll.test.ts	the badge click with only an info row scrolls nothing and highlights nothing
+	tests_req SwRS-MDOKFSTUDIO-FM-016#S7	test/page/runtimeScroll.test.ts	an invalid link span shows its full message in a tooltip on keyboard focus
+	tests_req SwRS-MDOKFSTUDIO-FM-016#S7	test/page/runtimeScroll.test.ts	a pending link never opens a tooltip
+	tests_req SwRS-MDOKFSTUDIO-FM-016#S7	test/page/runtimeScroll.test.ts	switching frontmatter tooltip links removes the old tooltip and absent ARIA metadata
+	tests_req SwRS-MDOKFSTUDIO-FM-017#S2	test/session/frontmatterOnce.test.ts	a click on a filename-stem link resolves it again, and the next analysis resolves every link again
+	tests_req SwRS-MDOKFSTUDIO-FM-027#S7	test/session/frontmatterOnce.test.ts	a save that names a revision the document has moved past is refused as stale and writes nothing
+	tests_req SwRS-MDOKFSTUDIO-FM-031#S5	test/session/frontmatterOnce.test.ts	a remove of a required field is answered with its refusal and writes nothing
+	tests_req SwRS-MDOKFSTUDIO-FM-011#S2	test/session/linkEnrichment.test.ts	a table that changes while the page is not ready loads the whole document instead of patching
+	tests_req SwRS-MDOKFSTUDIO-FM-017#S2	test/session/links.test.ts	a link whose marker no line of the target carries still opens the target, at the top
+	tests_req SwRS-MDOKFSTUDIO-FM-004#S3	test/visual/scenarioDefinitions1.ts	okf-schema-table
+	tests_req SwRS-MDOKFSTUDIO-FM-004#S4	test/visual/scenarioDefinitions1.ts	okf-schema-table
+	tests_req SwRS-MDOKFSTUDIO-FM-004#S3	test/visual/scenarioDefinitions1.ts	edit-paragraph-forced-cream
+	tests_req SwRS-MDOKFSTUDIO-FM-004#S4	test/visual/scenarioDefinitions1.ts	edit-paragraph-forced-cream
+	tests_req SwRS-MDOKFSTUDIO-FM-002#S1	test/visual/scenarioDefinitions2.ts	frontmatter-schema/v22-properties-hidden-light-900
+	tests_req SwRS-MDOKFSTUDIO-FM-004#S3	test/visual/scenarioDefinitions2.ts	okf-schema-dark
+	tests_req SwRS-MDOKFSTUDIO-FM-004#S4	test/visual/scenarioDefinitions2.ts	okf-schema-dark
+	tests_req SwRS-MDOKFSTUDIO-FM-004#S3	test/visual/scenarioDefinitions2.ts	frontmatter-schema/v36-schema-compile-error-cream-900
+	tests_req SwRS-MDOKFSTUDIO-FM-004#S3	test/visual/scenarioDefinitions2.ts	schema-validation-error-dark
+	tests_req SwRS-MDOKFSTUDIO-FM-004#S3	test/visual/scenarioDefinitions2.ts	schema-validation-error-light
+	tests_req SwRS-MDOKFSTUDIO-FM-004#S5	test/visual/scenarioDefinitions2.ts	id: `frontmatter-link-details-${mode}-${viewport.width}`
+	tests_req SwRS-MDOKFSTUDIO-FM-004#S5	test/visual/scenarioDefinitions2.ts	schema-validation-error-narrow
+	tests_req SwRS-MDOKFSTUDIO-FM-007#S9	test/visual/scenarioDefinitions2.ts	schema-validation-error-narrow
+	tests_req StRS-MDOKFSTUDIO-FM-001#S1	test/walks/frontmatter.test.ts	FM-001 S1, the properties are read above the body and folded
+	tests_req SwRS-MDOKFSTUDIO-FM-002#S2	test/walks/frontmatter.test.ts	FM-001 S1, the properties are read above the body and folded
+	tests_req StRS-MDOKFSTUDIO-FM-001#S2	test/walks/frontmatter.test.ts	FM-001 S2, a value changed in the text editor shows before the document is rendered again
+	tests_req StRS-MDOKFSTUDIO-FM-002#S1	test/walks/frontmatter.test.ts	FM-002 S1, the nearest schema is loaded, and an edit of it shows at the next edit
+	tests_req StRS-MDOKFSTUDIO-FM-002#S2	test/walks/frontmatter.test.ts	FM-002 S2, a document without a type gets two columns and no schema
+	tests_req StRS-MDOKFSTUDIO-FM-003#S1	test/walks/frontmatter.test.ts	FM-003 S1, the fields follow the schema and the badge leads to the first problem
+	tests_req StRS-MDOKFSTUDIO-FM-004#S1	test/walks/frontmatter.test.ts	FM-004 S1, a link field is resolved, reached with the keyboard and followed
+	tests_req StRS-MDOKFSTUDIO-FM-004#S2	test/walks/frontmatter.test.ts	FM-004 S2, a link to a missing file is said in its row and counted by the badge
+	tests_req StRS-MDOKFSTUDIO-FM-005#S1	test/walks/frontmatter.test.ts	FM-005 S1, a text field is edited in its cell and the table stays where it was
+	tests_req StRS-MDOKFSTUDIO-FM-006#S1	test/walks/frontmatter.test.ts	FM-006 S1, a key is renamed and its comments are kept
+	tests_req StRS-MDOKFSTUDIO-FM-006#S2	test/walks/frontmatter.test.ts	FM-006 S2, a field added from an open editor is inserted where its row shows
+	tests_req StRS-MDOKFSTUDIO-FM-007#S1	test/walks/frontmatter.test.ts	FM-007 S1, a saved value changes nothing else in a CRLF document
+	tests_req SwRS-MDOKFSTUDIO-FM-003#S2	test/walks/frontmatter.test.ts	an untrusted workspace looks up no schema and keeps the fields editable
+	tests_req SwRS-MDOKFSTUDIO-FM-006#S6	test/walks/frontmatter.test.ts	an untrusted workspace looks up no schema and keeps the fields editable
+	tests_req SwRS-MDOKFSTUDIO-TRUST-001#S2	test/walks/frontmatter.test.ts	an untrusted workspace looks up no schema and keeps the fields editable
+	tests_req SwRS-MDOKFSTUDIO-FM-025#S6	test/walks/frontmatter.test.ts	without a schema, an object is edited as YAML in a box of at most 20 rows
+	tests_req SwRS-MDOKFSTUDIO-FM-016#S7	test/walks/frontmatter.test.ts	the link that has the keyboard keeps it, with its tooltip, when the page updates the table
+	tests_req SwRS-MDOKFSTUDIO-FM-016#S7	test/walks/frontmatter.test.ts	a link out of view keeps its tooltip when its focus scrolls the page to it
+	tests_req SwRS-MDOKFSTUDIO-FM-016#S8	test/walks/frontmatter.test.ts	a link out of view keeps its tooltip when its focus scrolls the page to it
```
