# Answers

1. Dark mode: not part of this CR (Studio has none today); the chunks' neutral default theme is overridden by the cream through the `--okfreq-*` variables (bg, paper, soft, line, faint, code-bg, quote-bg, alt) on `.okfreq-report` and `.okfreq-report.search`.
2. Diagrams: use okf-schema's SVG diagrams drawn at generation time (extra `okf-schema[diagrams]`, `--require-diagrams`, colours as `var(--okfreq-diagram-*)`), set to the cream; if 0.20.0 does not ship them, keep the Mermaid step and say so in the PR (the owner decides then). Drop Mermaid, the Chromium diagram build and `test/site/requirementsViewer/useCaseDiagram.ts` only when the delivered SVG replaces them.
3. Folder links: use `--folder-links` (`links: "folder"`) only where the current site links folders.
4. Proof: compare 10 pages in light mode before and after (pixel diff, screenshots in the PR); differences are listed, wording and kind tags may differ (EMBED-001 was 5.93 % in the trial).
5. Delete the custom model, pages, layout, map, viewer and styles the report replaces, with their tests; move the scope list to `requirements/config.yml`; raise the minimum okf-schema version in `pyproject.toml` and the lock file to 0.20.0.
6. Performance: no claim.
7. Placement: batch-15, after the release stack; it does not hold CR-640 (if not ready, it is simply not in 1.18.0).

## Answers of the Chief of Staff to the spec-writer's questions (2026-12-18, routine and technical points)

8. A site SwRS that no longer holds as written: (a) the wrapper restores the behaviour; where that is impossible the coder stops and reports it as a gap (c), the PR names the SwRS and a follow-up CR is filed. No SwRS text is rewritten in this CR (intent: requirement texts out of scope).
9. Markers of what okf-schema now produces (map, Play, search, History, scenario lists): they go on Studio's wrapper code, with tests that check the built site; no `annotation_exemption`.
10. Colour settings: confirmed, the coder sets every `--okfreq-*` value the pixel diff shows is needed (ink, link, focus, path and kind colours, scope colours, fonts), generated from `SITE_TOKENS`, and drops the rest.
11. Light only (answer 1 wins over the request's light-and-dark line).
