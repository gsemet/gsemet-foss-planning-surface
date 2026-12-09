# Cyber MEDIUM 1: file-access and URL bypasses

Source: the scanner report of the CR `cyber-analysis` (`2-backlog/P2/cyber-analysis/report.md`).
Findings: `9b9265a4` (PlantUML workspace confinement, `plantUmlIncludes.ts`), `376e1f02` (restrictedReads
bypass through the external PlantUML JAR, `renderPipeline.ts`), `09d0a977` (schema `$ref` path traversal,
`okfFrontmatter.ts`), `426006b6` (`javascript:` URL bypass in the HTML export, `exportContent.ts`),
`5a10dd1d` (dollar-pattern injection in `setPreviewStatus`, `previewStatus.ts`).

Also in scope (raised by the spec-writer of `cyber-high-csp-bypass-and-stored-xss-in-`, decided by the
Chief of Staff 2026-12-09): the sibling string splices on `</head>` and `</body>` in
`injectAccessibilityStyles` (`src/session/webview.ts:99`) and the helper in
`src/session/webviewScripts.ts:11`, and `injectPreviewThemeControl` (`src/session/webview.ts:105-112`, splice on the first `<body…>` text: `<meta name="a" content="<body><img src=x>">` leaves a live `<img>`, simulated with parse5). A `</head>` inside a head attribute value lets raw markup
(`<img src=x>`) escape the sanitizer. Not in the report; same fix family (use the tree, or a splice that
cannot be fooled). Leftover risk: the policy's `script-src` allows the webview source, so a script element
that escapes the sanitizer could still load a workspace file; this CR closes the known escapes.

Owner's rule (2026-12-09): a fix with strictly no impact on behaviour, on the user's cases or on
performance is handled automatically, without a grill. A finding whose fix needs a choice (a behaviour,
a limit, a compromise) goes to the grill with the owner, and does not block the others.
Priority: P1.
