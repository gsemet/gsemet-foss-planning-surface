# Spec critic, round 1 (2026-12-01)

Read: intake/request.md, 01-intent.md, 02-answers.md, 03-change-spec.md, evidence/charts-theme-proto.html;
origin/main 0e7bcf5f (fetched, equal to HEAD); node_modules at Mermaid 12.2.0, Vega 6.4.0, Vega-Lite
6.5.0; CR-527's spec and branch head 1d051819 (PR 561); CR-528's and CR-535's specs.

Verified and correct: every line number and quote of `vegaChart.ts` (35-44, 109), `chartTheme.ts`,
`mermaidPreview.ts` (72-82, 83-95, 98-105, 135), `mermaidCache.ts` (`diagramKey` =
`JSON.stringify([themeVariables, source])`), `vegaPreview.ts` (key holds `JSON.stringify(theme)`);
`takeExportSnapshot` / `localizeChartReferences` in `exportSnapshot.ts`; `sphinx/` has no Mermaid or
Vega; SwRS DIAG-005 (S1-S5), DIAG-009, DIAG-123, DIAG-128 exist and are proposed; StRS DIAG-001 and
DIAG-006 exist; `MERMAID_THEME_TOKENS` in `themeTokens.test.ts`; `FAMILIES` and `MAX_SKILL_LINES = 160`
in `writingSkill.test.ts`; SKILL.md rows 43/44 and the PlantUML bullet at line 151; `diagrams/v22` is
the highest id; `chartPage.ts` can bundle the Mermaid runtime. Mermaid facts: the base theme's
`calculate` re-applies given variables after `updateColors` (chunk-DSNLSHJZ.mjs 552-564), so
`cScale*`/`cScalePeer*`/`cScaleLabel*` stay as given; the treemap draws `rect.treemapSection`
(`fill-opacity` 0.6) and `rect.treemapLeaf` (0.3) as attributes and writes label `fill:` inline from
`cScaleLabel`; the Sankey uses `scaleOrdinal(schemeTableau10)` (the spec's 10 hex values and order are
right), `nodeColors`, gradient stops, inline `mix-blend-mode: multiply` on `g.link` plus the CSS rule;
the root gets `aria-roledescription="sankey"`. `themeCSS` from `mermaid.initialize` is not passed
through `sanitize` (only directives are), so `>` in `.links > .link` survives. The contrast table is
right: I recomputed it with the leaf drawn over its section (light 6.46/5.21 -> 11.49/9.07, dark
3.14/2.42 -> 7.46/5.07). `rampLow` at 10% gives #eaf0f8 / #262c32, close to the prototype's constants.

CSP: the Sankey repaint is safe. `DOMParser("image/svg+xml")` builds an inert document (no script
runs, no style applies), `XMLSerializer` returns a string, the result stays in a `data:` image
(`img-src data:` already allowed); the CSP has no Trusted Types. `themeCSS` goes into the SVG's own
`<style>` through the same `CSSStyleSheet` path Mermaid already uses. No page style is added.

Blocking: 1 to 3.

## Blocking

1. **The treemap `!important` rule breaks an invariant of the intent.** 01-intent.md: "a colour the
   author writes in the chart or diagram source still wins". Mermaid appends an author `classDef`/
   `style` label colour (`color:` rewritten to `fill:`) and `fill-opacity` to the same inline `style`
   after its own values (diagram-CBK3MWTC.mjs 330-339, 402-415). A stylesheet `!important` beats both,
   so the author's label colour and opacity are lost. The spec admits it ("Only the label colour and
   the two opacities are forced") but the intent says the opposite. Fix, one of:
   - opacities: drop `!important`. `fill-opacity` is a presentation attribute, which a plain
     stylesheet rule already beats, while an author's inline style still beats the rule;
   - labels: do not force them by CSS. Rewrite only Mermaid's default label `fill` in the post-draw
     pass that already parses the Sankey (a treemap root has `aria-roledescription="treemap"`): set
     the default `fill` of `.treemapLabel`, `.treemapValue`, `.treemapSectionLabel` and
     `.treemapSectionValue` to the foreground and keep any later author `fill`;
   - or a written CoS ruling that amends 01-intent.md ("except the treemap label colour and tints"),
     with a known-issue line in DIAG-005.
   Add an acceptance row: a treemap `classDef` fill and label colour, a Vega spec's own
   `config.range.heatmap`, and a Sankey `nodeColors` entry each still win.

2. **Decision 5 makes labels unreadable in the light theme.** The `cScaleLabel` rule (white in
   light) puts white text on solid palette fills in mindmap, timeline and kanban. Against the light
   palette, white gives 5.28, 2.93, 3.48, 5.24, 5.27, 3.34, 3.41, 4.83: four of eight colours are
   below 4.5:1 (orange 2.93). Today those sections are light greys with dark text, so this is a
   readability regression in light. The spec holds the treemap to 4.5:1 but not these.
   Fix: choose `cScaleLabel<i>` for each colour, picking the one with the higher contrast of white
   and the foreground. Light: white, fg, fg, white, white, fg, fg, white gives at least 4.74.
   Dark: the editor background on the dark palette already gives at least 5.83. Put the rule and a
   test in `mermaidPreviewEntry.test.ts`, and state the bound in DIAG-005 S6.
   Also: radar (`diagram-RJA3I4VV.mjs:281`) reads `cScale<i>` as well. Name it with mindmap, timeline
   and kanban in the side effect, the CHANGELOG line and S6. "Out of scope" says other types keep
   their colours.

3. **`mermaidTheme.test.ts` "in a DOM environment" has no environment.** Unit tests run in Node with
   `node:test` and the fake `entryHarness`. The repository has no jsdom, happy-dom or linkedom, so
   `DOMParser`/`XMLSerializer` do not exist there. Constitution section 5 allows a new dependency
   only when the task allows it, and the spec does not. AC4's checker cannot run as written.
   Fix, one of:
   - `recolourSankey(svg, categories, xml = { parse, serialize })` with the browser defaults, unit
     tested with a minimal stub;
   - or test it in Chromium, in `chartCsp.test.ts` through `chartPage.ts` with `runtime: "mermaid"`.
   Also say what the `mermaidPreviewEntry.test.ts` harness does when a fake render returns a Sankey
   SVG: provide the parser, or keep Sankey cases out of that file.

## Non-blocking

- **SKILL.md budget.** The test counts `split("\n").length`, which is 159 today, not 158, so only
  +1 line is left. CR-527, CR-528 and CR-535 all edit the file. Make this CR net 0: fold the limit
  into an existing Limits bullet (for example, rename line 151 to a "Diagrams:" bullet). Do not add
  a line.
- **Overlap table.**
  - CR-535 (draw.io, queued after CR-527) is missing. It edits SKILL.md row 43, `examples.md`,
    `FAMILIES`, DIAG-128 S1, `e2eGroups.ts` and `diagrams` ids.
  - Row 43 is edited in place by four CRs, which is a same-line conflict, not "an append or a
    separate hunk".
  - CR-527 does not reword DIAG-128 S1; its spec says S1 "gains an Excalidraw drawing".
  - This CR's line 135 is near CR-528's sizing call after `showImage` (line 140). Expect a small
    conflict.
  - The "glossary: yes" cell has no matching change in the spec body.
- **PERF-07 is not an SwRS.** It is a tag in code comments and in `mermaidCache.test.ts` test names.
  Write "SwRS DIAG-009 (PERF-07 in the code comments)" and drop "the PERF-07 link stays".
- **The `cScale0` test.** `cScale0` is the accent (`chartCategories[0] = theme.accent`), not
  `DARK_CATEGORIES[0]`. Assert `cScale1` = `#f0a85c` for "dark palette", or set no accent variable.
- **Heatmap assertions.** Vega-Lite interpolates continuous colour in HCL and samples several legend
  stops, and it may write `rgb()`. Change "its stops are [rampLow, accent]" to "first stop = rampLow,
  last = accent (normalized)". Change "lie between" to "luminance between the endpoints'". Define
  "near-black" for the treemap check (for example a relative luminance below 0.03).
- **Restricted Mode scenario.** `readOnlyImagesScenarios.ts` uses only `restrictedReads: true`. No
  visual scenario uses `trusted: false` yet (`renderFixtures.ts` 158/178 support it). Mermaid and
  Vega bundles are injected regardless of `allowExternalScripts` (`webview.ts` 316-332), so the
  scenario should draw. Fix the "as in" reference.
- **Reader adapter.** `chartThemeFrom` wants `read(name) => ""` when unset, and `themeVariable` takes
  a fallback. Write `(name) => themeVariable(name, "")` so the system-keyword filter still applies.
- **DIAG-005 S4** lists the fallbacks "#f0f0f0, #1f1f1f, #808080 and #ffffff". The new accent and
  palette fallbacks should be added there, or listed in S6.
- **No-colour test scope.** Limit the no-hex/`rgb(`/`scheme` check to the `mermaid`, `vega` and
  `vega-lite` fences of the new section. `references/svg.md` mentions `rgb()` in prose.
- **Recolour order.** Run `recolourSankey` after `normalizeSvgForDataImage` (or confirm the Sankey
  SVG has no `<br>`). Otherwise a stray HTML `<br>` makes the XML parse fail, and the repaint is
  skipped without a word.

## The three autonomous decisions

- **Treemap label colour and tints (Settled 2).** The goal is right and the figures are right. The
  lighter tints are needed for dark leaves to reach 4.5:1. The mechanism is wrong: see blocking 1.
- **Sankey repaint by Tableau10 index (Settled 3).** Agreed. Its real advantage is that author
  `nodeColors` are kept. The "same colour on every draw" reason is weak: the prototype's
  order-of-appearance map is just as deterministic for one source, since d3's ordinal scale assigns
  in `graph.nodes` order. Known edges, to name in S7 or known issues:
  - an author colour that equals a Tableau10 hex is repainted;
  - with more than 8 nodes the 10-to-8 fold repeats colours unevenly (node 9 = node 1, node 11 =
    node 1).
- **Mindmap, timeline and kanban take the palette (Settled 5).** Acceptable, and in dark it is a fix:
  today their sections are near-black too. It needs the per-colour label rule of blocking 2, and
  radar added to the list.
