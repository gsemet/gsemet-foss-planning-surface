# Spec critic, round 1 (2026-12-01)

Gate check: no finding. Only already-issued ids plus the render's plantUmlBase values (mystRenderer.ts:209 read.path after policy and budget; :292 sourcePath of an expanded {include}) are accepted; bases never read back from HTML; readBoundedText still applies the policy; a relative `from` is still refused (plantUmlIncludes.ts:100).

1. showPreview checks isShowable twice (rendering.ts:201 and :274) with awaits between (previewLocalResourceRoots, buildPreviewWebviewHtml); a document switch there clears issuedIds (previewManager.ts:628). Remember the bases only after the second check (:274); test 4 also covers a switch during the await.
2. New DIAG-053 S3 THEN line: "served as before" is false for bases. Use: "a `from` of null and a `from` the host issued are served as before, and a render's include base is served".
3. With more than 1024 distinct bases in one render (the 2000-expansion budget allows it), PlantUmlIncludeWatch.remember (plantUmlIncludes.ts:130-136) drops that render's first bases again on every render; they stay refused. Say so in decision 5 and in an S8 row or a DIAG-053 Known issue.
4. Decision 4 cites SwRS DIAG-051, which is superseded; the live rule is SwRS TRUST-065 (line 89 "even one render behind"; line 122); the test at diagReq.plantuml.requirements.test.ts:27 carries @tests_req TRUST-065#S3/#S4. Cite TRUST-065.
5. 1-inbox/excalidraw-drawio-rendering moves the {uml} read into resolveDiagramFiles and replaces plantUmlBase with data.diagramFilePath. This CR lands first; add a process note: plantUmlBases must stay filled from the new place, guarded by this CR's test 1. (The Chief of Staff carries it to that CR.)
6. The new DIAG-068 S8 row for a `{uml}` file in the previewed document duplicates S1 and is not a nested diagram. Drop it, keep the cross-reference sentence.
