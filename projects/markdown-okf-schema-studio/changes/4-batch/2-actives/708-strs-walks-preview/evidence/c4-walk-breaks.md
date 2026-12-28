# C4: each preview walk fails when its path is broken

For each of the 27 walks: one temporary edit of `src/`, a rebuild, that walk alone
(`STUDIO_REQUIRE_CHROMIUM=1`, `--test-name-pattern="^walk PREVIEW-<path>:"`), then the file restored.
None of the breaks is committed: after the last run `git diff --stat -- src/` lists only the two
product fixes of this change. Run on Windows.

| Path | File broken | Temporary break | What failed |
|---|---|---|---|
| 001 S1 | `src/page/modules/motion.ts` | `targets.forEach((target) => markUntilEnd(target, UPDATED));` -> `targets.forEach(() => undefined);` | Timed out after 30000 ms waiting for the updated block to glow. |
| 001 S2 | `src/core/security/html-sanitizer.ts` | `setAttr(node, "dir", "auto");` -> `setAttr(node, "dir", "ltr");` | Arabic p is aligned right: {"left":0,"right":579.203125} |
| 002 S1 | `src/core/render/mystNode.ts` | `"data-sphinx-preview-included": "true"` -> `"data-x-included": "true"` | locator.waitFor: Timeout 30000ms exceeded. (locator('#sphinx-myst-preview-content [data-sphinx-preview-included]').first() to be visible) |
| 003 S1 | `src/session/features/rendering.ts` | `if (preview.stage?.activeDocumentIdentity === preview.documentUri) { this.setStatus(` -> `if (preview.stage?.activeDocumentIdentity === "") { this.setStatus(` | Timed out after 30000 ms waiting for Preview is stale. |
| 003 S2 | `src/core/render/mystNormalize.ts` | `class: "myst-unresolved myst-directive",` -> `class: "myst-directive",` | locator.waitFor: Timeout 30000ms exceeded. (locator('#sphinx-myst-preview-content .myst-unresolved') to be visible) |
| 004 S1 | `src/core/preview/styles/tableStyles.ts` | `overflow-x: auto;` -> `overflow-x: hidden;` | Timed out after 30000 ms waiting for the last column. |
| 004 S2 | `src/core/preview/styles/contentLayoutStyles.ts` | `figcaption, summary, a) { overflow-wrap: anywhere;` -> `figcaption, summary, a) { overflow-wrap: normal;` | 1400 px, margin width, current theme: the page scrolls sideways |
| 005 S1 | `src/page/modules/widthMode.ts` | `pick(context.initialViewPreferences?.widthMode) ??` -> `(removed)` | Timed out after 30000 ms waiting for the reopened preview in Auto. |
| 005 S2 | `src/core/preview/previewStyles.ts` | `const width = normalizePreviewContentWidth(maxContentWidth);` -> `const width = maxContentWidth === 0 ? 0 : 960;` | Timed out after 30000 ms waiting for a column of 600 px. |
| 006 S1 | `src/core/preview/styles/contentLayoutStyles.ts` | `margin-top: 40px;` -> `margin-top: 80px;` | read mode: the first element starts 80 px below the top |
| 006 S2 | `src/page/modules/firstClearance.ts` | `const measured = measure(shared);` -> `const measured = measure(null);` | expanded toolbar: the toolbar covers the editor or its palette  true !== false |
| 007 S1 | `src/core/preview/styles/pageChromeStyles.ts` | `--studio-editor-background: #1e1e1e;` -> `--studio-editor-background: #202020;` | dark colours + actual - expected |
| 007 S2 | `src/core/preview/previewStyles.ts` | `transition-duration: 0s !important;` -> `transition-duration: 1s !important;` | the new colour is there at once + actual - expected |
| 008 S1 | `src/session/features/viewState.ts` | `manager.choices.setPreviewThemeMode(message.previewThemeMode);` -> `(removed)` | Expected values to be strictly equal:  'cream' !== 'white' |
| 009 S1 | `src/page/modules/viewControls.ts` | `value: zoom,` -> `value: 100,` | Expected values to be strictly equal:  '100' !== '110' |
| 010 S1 | `src/page/modules/toolbarCollapse.ts` | `if (!window \|\| !rows \|\| !collapsed \|\| hintActive) return;` -> `if (!window \|\| !rows \|\| collapsed \|\| hintActive) return;` | Timed out after 30000 ms waiting for the rows to unroll once and roll up. |
| 011 S1 | `src/page/modules/headingFold.ts` | `const apply = (change?: ContentChange): void => {` -> `const apply = (change?: ContentChange): void => { if (change) { keys.clear(); change = undefined as ContentChange \| undefined; }` | Timed out after 30000 ms waiting for after the edit: the section to be hidden. |
| 012 S1 | `src/page/modules/findBar.ts` | `const replaceEverything = (): void => runReplace(matches, 0);` -> `const replaceEverything = (): void => runReplace(matches.slice(0, 1), 0);` | Expected values to be strictly equal: + actual - expected |
| 013 S1 | `src/page/features/stickyHeadings.ts` | `index >= 0 && labels.length < depth - 1;` -> `index >= 0 && labels.length < depth - 2;` | Timed out after 30000 ms waiting for the band of the section. |
| 013 S2 | `src/page/pageSettings.ts` | `return readPreviewBootSettings(context).stickyHeadingDepth;` -> `return 3;` | Timed out after 30000 ms waiting for a band of one line. |
| 014 S1 | `src/page/modules/tocColumn.ts` | `scrollToHeading(live ? live.heading : entry.heading);` -> `if (!live) scrollToHeading(entry.heading);` | Timed out after 30000 ms waiting for the heading at the reading line. |
| 015 S1 | `src/session/features/history.ts` | `history.depart(this.currentPlace(preview)); history.push(target);` -> `history.push(target);` | Timed out after 30000 ms waiting for Back to be enabled. |
| 016 S1 | `src/page/modules/linkNavigation.ts` | `link.setAttribute("title", title);` -> `link.setAttribute("data-x-title", title);` | Timed out after 30000 ms waiting for the tooltip to be the path. |
| 016 S2 | `src/page/features/stickyHeadings.ts` | `anchorPolicy.readingOffset(depth, lineHeight, 5),` -> `0,` | Timed out after 30000 ms waiting for the heading at the reading line. |
| 017 S1 | `src/session/features/scrollSync.ts` | `if (value.type === "previewScroll" && !preview.configuration.scrollPreviewWithEditor) {` -> `if (value.type === "previewScroll" && !preview.disposed) {` | Timed out after 30000 ms waiting for the editor to follow the preview. |
| 017 S2 | `src/page/features/scrollCore.ts` | `nearest?.setAttribute?.("data-sphinx-preview-current", "true");` -> `(removed)` | Timed out after 30000 ms waiting for River note 2: to be outlined. |
| 018 S1 | `src/core/export/exportContent.ts` | `if (hasAttr(element, "data-okf-folded")) removeAttr(element, "hidden");` -> `void element;` | the folded section is open |
