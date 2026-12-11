# Answers

Short name: `embed`

Owner's order given with the grill request (2026-12-11): schedule right after the performance tests (CR-592 and CR-593 of batch-14) and before the rework that follows from them. The size may justify several stacked CRs.

## Series 1 (2026-12-11)

1. embed-Q1: **Engines in v1.** All three: draw.io, Excalidraw and the built-in PlantUML, each a separate chunk of the consuming build.
2. embed-Q2: **Issue 413.** This CR absorbs `browser-capable-host` (https://github.com/gsemet/markdown-okf-schema-studio/issues/413); the old CR is closed. The standalone harness (web-host-Q2) becomes the Vite sample application.
3. embed-Q3: **Split.** Four stacked CRs: (1) core and session build for the browser; (2) standalone page (transport, theme, fonts, engines loaded without URL); (3) web host, `createStudio`, undo/redo; (4) package on the GitHub release and sample application under the CSP.
4. embed-Q4: **`.comments.json` threads.** Not shown ("Non affichés"): the web application ignores the sidecar file; the API gets no write.
