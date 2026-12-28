# C11: the 92 SwRS preview scenarios without a test marker

Base: `HEAD` of the base branch. All 92 have a test marker now (045 S6 since round 3, after the owner's decision
to correct its text). 007 S4 had a marker at the base, a wrong one, so it is not in the 92: it has a right one
since round 3 too, and is the last line of the table.

| Scenario | Title | Test |
| --- | --- | --- |
| 002 S3 | Map a one-line block and a directive child | `test/core/render/mystFeatures.test.ts` "a one-line block carries no larger end line and a directive child the line of its directive" |
| 002 S4 | Hide leading frontmatter from the body | `test/core/render/mystFeatures.test.ts` "block source ranges stay absolute when leading frontmatter is stripped" |
| 002 S7 | Map image-only blocks | `test/core/render/mystFeatures.test.ts` "figures and plain images are mapped blocks with their closing source line"<br>`test/core/render/mystFeatures.test.ts` "image directives are mapped blocks spanning the directive's source lines"<br>`test/core/render/mystFeatures.test.ts` "a lone raw <img> block is a mapped block with a source line" |
| 003 S2 | A narrow image keeps its natural size | `test/core/preview/previewStyles.test.ts` "images never overflow the preview column and a narrow one is not stretched" |
| 003 S3 | Place inline images on the text line | `test/visual/scenarioDefinitions3.ts` "rendering-core/v23-inline-image-in-text-light-900" |
| 003 S5 | An existing file loads | `test/visual/scenarioDefinitions3.ts` "rendering-core/v23-inline-image-in-text-light-900" |
| 005 S3 | Keep unsupported include forms as placeholders | `test/core/render/renderReq.renderingCore.requirements.test.ts` "an include with :literal:, an empty argument or an other option stays a placeholder; :class: expands" |
| 005 S5 | Nested includes carry the outer directive line | `test/core/render/includeMapping.test.ts` "nested includes keep the outer directive lines and the marker" |
| 006 S1 | Stop include depth | `test/core/render/includeBudget.test.ts` "a chain of eight nested includes expands seven of them and leaves the eighth as a placeholder" |
| 007 S6 | Inert styling | `test/core/preview/previewStyles.test.ts` "build-dependent placeholders are muted, an unknown directive boxed and a citation dotted" |
| 010 S1 | Soft appearance after the first input | `test/page/modules/motion.test.ts` "CR 046: editors and menus appear softly only after a pointer or key press, never after a patch" |
| 011 S1 | The parse time does not grow with the directives | `test/build/mystSourcePatches.test.ts` "the esbuild plugin patches the MyST packages in memory: one line split per parse, same tightness and citations" |
| 012 S3 | The allow-list of tags | `test/core/render/mystRawHtml.test.ts` "inside an HTML block the tags of the allow-list are kept and a removed container goes with its content" |
| 016 S3 | GitHub Flavored Markdown gallery | `test/visual/scenarioDefinitions2.ts` "gfm/v0${index + 2}-gfm-gallery-full-${theme}-${width}" |
| 017 S1 | Default cap in a wide pane | `test/visual/scenarioDefinitions1.ts` "chapter-max-width-dark-full" |
| 018 S1 | Paragraph first in read mode | `test/visual/scenarioAssertions.ts` "first-element-gap-${name}-read-900" |
| 018 S3 | Edit mode | `test/visual/scenarioAssertions.ts` "first-element-gap-${name}-${viewport.width}" |
| 019 S3 | First-block editor narrowed | `test/page/modules/firstClearance.test.ts` "P3: an open first-block editor keeps its 40px gap and gives up the width the toolbar covers"<br>`test/page/modules/firstClearance.test.ts` "P3: a hidden Start writing button (the editor replaced it) counts as an open first-block editor" |
| 020 S3 | Scrolled document | `test/page/diagReq.layout.requirements.test.ts` "a width mode change keeps the line at the reading position, with or without an anchor yet" |
| 022 S2 | Column off the pane centre | `test/page/runtimePageControls.test.ts` "T10b: a wide element is centred on the available area, not on the column" |
| 023 S2 | Sixteen-column table at 900 px | `test/page/tableBreakout.test.ts` "a sixteen-column table in a 900 px dark pane scrolls to its far column and the page does not scroll sideways" |
| 023 S6 | Short identifiers | `test/core/preview/previewStyles.test.ts` "overflowing content tables keep short cells whole and show scroll shadows"<br>`test/page/runtimeScroll.test.ts` "markWideTables marks short cells and the overflow of a wide table, never the properties table" |
| 024 S3 | Measured in document coordinates and for any toolbar state | `test/page/modules/firstClearance.test.ts` "CR 226: the part of the toolbar inside a narrow column is published as the size of the text float" |
| 025 S4 | Tables without a plain grid and other width modes | `test/page/tableBreakout.test.ts` "Auto keeps a table in the column when its minimum widths fit and breaks it out when they do not"<br>`test/page/tableBreakout.test.ts` "Auto gives a table holding a nested table the rule of its natural width" |
| 025 S5 | Table measured uncapped and rounded up | `test/page/runtimePageControls.test.ts` "T10b: a wide table gets its fractional max-content width rounded up, so no cell wraps" |
| 025 S6 | Table with row handles in edit mode | `test/core/preview/previewStylesGutter.test.ts` "T10: the auto measure lifts every cap, the row-handle one included"<br>`test/page/runtimePageControls.test.ts` "T10b: a table with row handles keeps their room left of it when it breaks out" |
| 025 S7 | A cell editor keeps the breakout of its table | `test/page/tableBreakout.test.ts` "Auto keeps the breakout of a table while a cell is edited, in every cell it moves to"<br>`test/page/tableBreakout.test.ts` "Auto keeps a table that fits the column in the column while a cell is edited"<br>`test/page/tableBreakout.test.ts` "Auto measures a table again on a real resize while a cell is edited" |
| 026 S5 | Icon set is well formed | `test/core/preview/creamTheme.test.ts` "toolbar theme icons are well-formed sibling svgs, one per mode" |
| 027 S4 | The host tells every open preview | `test/host/openPreviews.test.ts` "a theme change tells every open preview with the identity of its render, then draws each Markdown document again once" |
| 027 S6 | A Markdown document is drawn again | `test/host/openPreviews.test.ts` "a theme change tells every open preview with the identity of its render, then draws each Markdown document again once" |
| 027 S9 | The page reports the theme mode it was given | `test/page/runtimeScroll.test.ts` "assert.equal(harness.messages.at(-1)?.type, "previewThemeModeChanged");" |
| 028 S7 | The same colours on both hosts | `test/page/themeHostsInChromium.test.ts` "a forced mode paints the page and the toolbar the same on a dark host, a light host and a host with its own palette" |
| 028 S8 | The three mode blocks of the stylesheet | `test/core/preview/creamTheme.test.ts` "explicit themes override the same host colors, including the floating toolbar"<br>`test/core/preview/themeTokens.test.ts` "the forced theme modes set the neutral tokens, not the VS Code variables" |
| 029 S1 | Variables of the stylesheet | `test/core/preview/creamTheme.test.ts` "cream text and background pairs meet WCAG AA 4.5:1" |
| 029 S2 | Rendered pages | `test/visual/capture_page_checks.py` "check_forced_cream_theme" |
| 030 S2 | Variable not set by the host | `test/page/themeHostsInChromium.test.ts` "a theme variable the host does not set leaves the fallback written in the rule" |
| 030 S3 | Stylesheet without the map | `test/core/preview/themeTokens.test.ts` "the page stylesheet reads VS Code variables only through the token map" |
| 030 S4 | Map first | `test/core/preview/themeTokens.test.ts` "the page stylesheet reads VS Code variables only through the token map" |
| 031 S1 | Zoom in, one step | `test/page/runtimePageControls.test.ts` "T08: zoom buttons set the zoom variable, post the preference and keep the state" |
| 031 S2 | Zoom in, last step | `test/page/runtimePageControls.test.ts` "T08: a page starts at 100 % without a usable stored zoom, and the last step up reaches the limit" |
| 031 S5 | The zoom a page starts at | `test/page/runtimePageControls.test.ts` "T08: a page starts at 100 % without a usable stored zoom, and the last step up reaches the limit" |
| 031 S6 | The tooltips name the value a click gives | `test/page/runtimePageControls.test.ts` "T08: the zoom limits disable the buttons and post nothing more" |
| 031 S7 | A click at a limit changes nothing | `test/page/runtimePageControls.test.ts` "T08: the zoom limits disable the buttons and post nothing more" |
| 032 S3 | Wide pane | `test/visual/scenarioDefinitions2.ts` "theme-zoom/v${String(9 + index).padStart(2, "0")}-zoom-${zoom}-light-${width}" |
| 032 S4 | Narrow pane | `test/visual/scenarioDefinitions2.ts` "theme-zoom/v${String(9 + index).padStart(2, "0")}-zoom-${zoom}-light-${width}" |
| 035 S2 | Visual order | `test/page/toolbarPlaceInChromium.test.ts` "the toolbar is as wide as its first row, keeps its place while the text scrolls under it and covers it" |
| 035 S6 | Scrolling | `test/page/toolbarPlaceInChromium.test.ts` "the toolbar is as wide as its first row, keeps its place while the text scrolls under it and covers it" |
| 035 S7 | Nothing else makes room | `test/page/toolbarPlaceInChromium.test.ts` "the toolbar is as wide as its first row, keeps its place while the text scrolls under it and covers it" |
| 036 S3 | The chevron is shown when it is useful | `test/core/preview/previewStyles.test.ts` "CR 143: the chevron shows on hover, focus and while folded, and a folded block drops its spacing" |
| 039 S4 | At start and after each press | `test/page/runtimePageControls.test.ts` "P8: the collapse button hides rows 2 to 4, posts the preference and keeps the state" |
| 039 S5 | The collapsed choice is kept for the workspace | `test/host/openPreviews.test.ts` "a toolbar collapsed in one preview starts collapsed in the next page of the workspace" |
| 042 S5 | The three options | `test/core/find/findMatches.test.ts` "whole word does not match inside a longer word"<br>`test/integration/findInPreview.test.ts` "// Match case narrows the matches; Escape closes the bar."<br>`test/page/modules/findBar.test.ts` "match case, whole word and regular expression narrow the matches; a bad expression shows its reason" |
| 044 S2 | Skipped level | `test/page/modules/toolbarReq.requirements.test.ts` "a skipped heading level gives one band line per heading that is there" |
| 044 S7 | Comment chips | `test/page/runtimeScroll.test.ts` "the sticky band label leaves out comment chips and their hidden bodies" |
| 044 S8 | Out of range and not a number | `test/core/configuration/previewConfiguration.test.ts` "normalizes sticky heading depth to one through six levels"<br>`test/page/pageSettings.test.ts` "the sticky heading depth is rounded and clamped to 1..6, else 3" |
| 045 S2 | Pointer | `test/page/stickyBandInChromium.test.ts` "the band lets a click through, starts where the text starts and makes room for the open table of contents" |
| 045 S3 | Text aligned with the column | `test/page/stickyBandInChromium.test.ts` "the band lets a click through, starts where the text starts and makes room for the open table of contents" |
| 045 S6 | Table of contents reserve | `test/page/stickyBandInChromium.test.ts` "the band lets a click through, starts where the text starts and makes room for the open table of contents" |
| 045 S8 | Flat, bold style with a rule | `test/page/stickyBandInChromium.test.ts` "the band is flat and bold, with the rule of the first heading below it" |
| 045 S11 | Back to the top | `test/page/runtimeScroll.test.ts` "the sticky band is marked as having content scrolled under it only below the top" |
| 046 S1 | Deep allowance | `test/page/modules/toolbarReq.requirements.test.ts` "at depth six a band of one line reserves the room of six lines" |
| 046 S3 | Layout changes with the band | `test/page/runtimeScroll.test.ts` "caps sticky heading convergence at three passes" |
| 047 S4 | Each press runs the layout update once | `test/page/modules/tocColumn.test.ts` "the toggle opens the TOC, posts the preference, remembers it and builds the entries" |
| 048 S2 | Wide pane | `test/page/tocColumnInChromium.test.ts` "the open column takes 256 px on a wide pane and only its rail on a narrow one" |
| 048 S3 | Pane width | `test/page/tocColumnInChromium.test.ts` "the open column takes 256 px on a wide pane and only its rail on a narrow one"<br>`test/core/preview/previewStylesGutter.test.ts` "a narrow pane with the TOC on pads the content for the 16px rail and keeps the overlay under the toolbar tooltip" |
| 048 S5 | Text and tables stay clear in Margin and Full width | `test/page/tocColumnInChromium.test.ts` "the text and a wide table end before the open column in Margin, Full width and at 200 % zoom" |
| 048 S6 | Zoom 200 | `test/page/tocColumnInChromium.test.ts` "the text and a wide table end before the open column in Margin, Full width and at 200 % zoom" |
| 049 S4 | Landmark | `test/page/tocColumnInChromium.test.ts` "the open column takes 256 px on a wide pane and only its rail on a narrow one" |
| 049 S8 | Same text twice | `test/page/modules/tocColumn.test.ts` "folding one of two headings with the same level and text folds that one only" |
| 051 S1 | Start disabled | `test/page/toolbarPlaceInChromium.test.ts` "the toolbar is as wide as its first row, keeps its place while the text scrolls under it and covers it" |
| 051 S4 | Press posts a move | `test/page/runtimePageControls.test.ts` "T11: Back and Next post previewHistoryGo and follow previewHistoryState" |
| 051 S6 | Document cannot be opened | `test/session/toolbarReq.requirements.test.ts` "a move to a document that cannot be opened warns and leaves the history as it was" |
| 053 S6 | With a request | `test/session/toolbarReq.requirements.test.ts` "a link message without a request records the page state and follows nothing" |
| 053 S10 | Request that is not a string | `test/core/protocol/pageToHost.test.ts` "previewLink refuses a request that is not a string" |
| 054 S2 | Same request twice | `test/page/modules/toolbarReq.requirements.test.ts` "two links with the same request are looked up once" |
| 054 S8 | No answer for another render | `test/session/toolbarReq.requirements.test.ts` "a discovery of another render gets no answer" |
| 054 S11 | Requests within the bounds | `test/core/protocol/pageToHost.test.ts` "previewLinkDiscover accepts no request and as many and as long requests as the limits allow" |
| 057 S4 | A target that is missing or not a regular file | `test/session/previewNavigator.test.ts` "a link to a missing file or to a folder is blocked with its reason" |
| 058 S1 | One match | `test/session/previewNavigator.test.ts` "a wikilink opens the one note of the workspace with its name, else the note beside the document, else it is blocked" |
| 058 S3 | Name with or without an extension, with or without a folder | `test/session/previewNavigator.test.ts` "a wikilink name gets .md only without an extension, and a name with a folder is not searched" |
| 058 S4 | Several files match | `test/session/previewNavigator.test.ts` "discovers bare wikilinks before accepting an active-root sibling"<br>`test/session/previewNavigator.test.ts` "several notes of the name block the wikilink, unless all but one are outside the workspace" |
| 058 S5 | No file matches | `test/session/previewNavigator.test.ts` "a wikilink opens the one note of the workspace with its name, else the note beside the document, else it is blocked" |
| 058 S6 | A match outside the workspace does not count | `test/session/previewNavigator.test.ts` "several notes of the name block the wikilink, unless all but one are outside the workspace" |
| 060 S2 | Unknown fragment | `test/session/toolbarReq.requirements.test.ts` "an anchor with no source line is sent to the page as the value only" |
| 061 S10 | Boolean | `test/core/protocol/pageToHost.test.ts` "the anchor mode message takes a boolean and nothing else" |
| 061 S11 | Not a boolean | `test/core/protocol/pageToHost.test.ts` "the anchor mode message takes a boolean and nothing else" |
| 062 S5 | A cursor move alone | `test/host/openPreviews.test.ts` "a cursor move without a scroll posts nothing to the preview, a scroll of the editor posts the cursor line" |
| 062 S6 | Marking and scrolling | `test/page/runtimeScroll.test.ts` "marks editor selection without moving the preview when following is disabled"<br>`test/page/runtimeScroll.test.ts` "following the editor scrolls to the line and marks its block, and a message with no selection line marks the line's block" |
| 072 S1 | Palette bottom edge of the first-block editor | `test/page/modules/firstClearance.test.ts` "P3: an open first-block editor keeps its 40px gap and gives up the width the toolbar covers"<br>`test/page/modules/firstClearance.test.ts` "P3: a first-block editor in a pane too narrow to be narrowed is pushed below the toolbar" |
| 072 S2 | Toolbar bottom edge for the sticky palette | `test/page/modules/firstClearance.test.ts` "P4: the toolbar's bottom edge is published for the sticky palette only where it overlaps the column" |
| 076 S3 | Tables that keep their own look | `test/visual/capture_table_row_colours.py` "check_table_row_colours" |
| 077 S2 | Tokens of a supported language are coloured | `test/core/render/codeBlockComfort.requirements.test.ts` "the tokens of a rust block and of a python block carry the Dark+ colour classes the stylesheet defines" |
| 007 S4 (not in the 92) | Bibliography directive | `test/core/render/renderReq.renderingCore.requirements.test.ts` "a {bibliography} directive shows the generic placeholder with its warning, a document without it none" |

## Corrected markers

| Marker removed or moved | Test | Why it was wrong | Now |
| --- | --- | --- | --- |
| 003 S1, S4 | html-policy "strips figure images that escape even the workspace root" | it tests path refusal, not a scenario of 003 | none; S1 is on the previewStyles image test, S4 on visual v19-missing-image |
| 007 S4 | mystFeatures "project-scoped roles and directives degrade to labelled placeholders" | no bibliography assertion | 007 S1 stays; S4 is on the new test of renderReq.renderingCore (round 3) |
| 012 S5 | mystPaletteRendering collapsible section; mystRawHtml picture sources | both are about allowed HTML, S2 | 012 S2 |
| 014 S4 | frontmatterValue, five tests | S4 is not what they assert | 014 S3 |
| 026 S2, S3 | diagReq.themeZoom "an unknown theme mode is ignored" | unknown modes belong to WORK-028 | WORK-028 S5 |
| 026 S2 | runtimePageControls "fresh workspace"; visual handbook-forced-cream | neither clicks from Cream | 026 S3 and 028 S3; 026 S2 is on runtimeScroll "cycles preview theme modes" |
| 028 S1 | creamTheme "cream defines a light warm palette" | S1 is a rendered White pane | 028 S4 stays |
| 042 S1, S2 | findMatches (whole word, empty matches), findIndex (two tests), findInPreview "Match case" | S2 is the folded section | 042 S4, S5, S7; S2 moved down to the folded-section step of findInPreview |
| 044 S1, S4 | previewConfiguration and pageSettings depth tests | they assert clamping | 044 S8 |
| 046 S4 | runtimeScroll convergence; capture_page_checks stress_sticky_heading_scroll | convergence is S3; the capture asserts no S4 | 046 S3; capture keeps S5 |
| 048 S7, S8 | tocColumn rail, hover, Escape, close tests | page-script tests of S4, no layout | 048 S4; S3, S7, S8 are on previewStylesGutter |
| 049 S3, S6 | tocColumn left-out headings, comment chip, list items off | they assert S2 | 049 S2 |
| 051 S3 | previewStyles toolbar rows; visual v30 | neither sends a non-true value | new test "only the value true enables Back and Next" |
| 052 S2, S6, S8, S9, S12 | navigationHistory (cap, depart, restore), runtimeScroll history move, studioTabNavigation fixed preview | titles of other scenarios | 052 S10, S8, S3, S4; S6 has a new test, S9 is on the per-panel history test |
| 053 S4, S8 | toolbarReq "Enter or Space on a link" | neither the host nor frontmatter | 053 S1, S3 |
| 054 S1, S3, S9, S12 | toolbarReq no observer; eventFanOut search; linkNavigation rescan, xmpp, discovery | titles of other scenarios | 054 S4, S5, S6, S1; S9 is on the failed discovery test |
| 057 S3 | previewNavigator second folder | no symbolic link in it | 057 S1 stays; S3 on the symlink test |
| 058 S2 | previewNavigator "discovers bare wikilinks before accepting an active-root sibling" | it asserts S4 | 058 S4 |
| 059 S2, S6 | previewNavigation.holes blocked link; empty fragment | 056 behaviour; no frontmatter marker | 056 S2 and 059 S4 stay |
| 061 S1, S2, S7 | core toolbarReq initial state; pageStateMessages validators | initial state is S2; validators are not initial state | 061 S2; S7 is on the session alignment test |
| 062 S3 | runtimeScroll "marks editor selection", visual v31 | both have the setting on | 062 S4, S6; S3 on pageSettings and settingsRegistry |
| 065 S2 | previewStyles toolbar rows | static markup, no command | 065 S1 stays |
| 005 S2 (StRS) | visual layout-width/v85 | the StRS path is walked by the walk | walk and acceptance |
