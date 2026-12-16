Short name: `studio-share`

# Answers

1. studio-share-Q1 (2026-12-16): **Form of the shared report.** The user: "A et dans tous les cas D". A: okf-schema delivers the page bodies without head, header and footer, map included, plus a JSON manifest describing each page; the host adds its own frame. And in any case D: the JSON report is a documented, stable contract too.
2. studio-share-Q2 (2026-12-16): **Scope names.** A: in the bundle's `config.yml`: title, description, order and "apart" (a scope shown apart, such as Studio's `delivery`). Every project gets it, and Studio drops its own list.
3. studio-share-Q3 (2026-12-16): **Publication.** The user: "c'est une bonne idée ça, pour montrer l'intégration simple, tu vas en faire 2 sorties : read the doc, en respectant le thème, et une brute avec le thème built-in (qui doit être proche de ce que markdown studio propose, mais sans l'accent crème, background blanc suffirait)". Two outputs: one inside the Read the Docs documentation, in the documentation's theme, which also shows how simple the embedding is; one plain site with the built-in theme, close to Studio's look but on a white background, without the cream.
4. studio-share-Q4 (2026-12-16): **Compatibility.** A: a format number. An addition does not change it; a removal or a rename raises it, and the release notes say so. A host that does not know the number stops its build with a clear message.
5. studio-share-Q5 (2026-12-16): **Where the plain site goes.** B: GitHub Pages, at its own address. Carried by `okfreq-white-theme-publish-report`.
6. studio-share-Q6 (2026-12-16): **Dark mode.** A: the version inside Read the Docs follows the documentation's light/dark button; the plain site stays white. The report's colours become settings a host can replace; Studio keeps its cream that way.
7. studio-share-Q7 (2026-12-16): **Split.** A, three CRs: (1) scope titles, order and "apart", absorbing the existing backlog CR on scope descriptions; (2) embeddable pages and manifest, this CR; (3) white theme and publication of both outputs. The Griller widened the existing CR `okfreq-a-description-per-scope-in-config` in place as (1), so nothing is abandoned.
8. studio-share-Q8 (2026-12-16): **Version.** B: hold 0.20.0 so that it includes this work; what is already prepared waits.
9. studio-share-Q12 (2026-12-16): **Shape, and grilled enough.** The user proposed a third output and accepted it: `okfreq generate-report --html-chunks <dir>`, beside `--html-single` and `--html-site`. It writes one HTML file per page body, in the site's tree, with `manifest.json`, the stylesheet, the script and the search data. The manifest points to the body files; it does not contain the bodies. Read the Docs (the publication CR) uses it as the real example; GitHub Pages uses `--html-site`. The user: B, specify for the running batch.
10. Points from Studio's second answer (`evidence/studio-answer-2-2026-12-16.md`), restated to the user before Q12 with no objection: overall figures and generation date in the manifest; documented names for the History and Search hooks; a frozen example of the manifest before the release.

Destination: running batch batch-02.

Spec critic: yes, it sets a public contract that another project depends on.

Third series, after the spec critic (2026-12-16, shown as mockups; the user: "A partout", A everywhere):

11. studio-share-Q14: **Diagrams of use cases.** A: the host draws them from the source; `mermaid.min.js` (5.8 MB) is not delivered with the bodies. A host that draws nothing shows the text.
12. studio-share-Q15: **Scope colours.** A: replaceable settings too, like the other colours, so that a host can lighten them on a dark page.
13. studio-share-Q16: **A scope's description in the manifest.** A: both forms, `description` (the inline Markdown source) and `description_html` (converted, safe to insert as it is).
14. studio-share-Q17: **The `/` key.** A: it opens the search by default; a documented setting lets the host turn it off, and the button still opens the search. Sphinx uses `/` for its own search. `/` and Escape are documented and covered by the format number.

Fixes from the spec critic (checked by the Griller at `f9d4df9`), no choice for the user:
- The example's schema is written by the recipe from `manifest_schema()`; test 7 compares the manifest with the command's output and the schema with that function.
- `refresh-okfreq-examples` recreates the example bundle and `just preflight` runs it: the recipe itself must create the diagram and the retired requirement, with fixed UUIDs; the reports in `dist/` are regenerated; the evidence is checked after the recipe has run.
- Links from a body to source files stay absolute GitHub addresses at the built commit when `origin` is on GitHub, plain text otherwise; the test of links inside the folder covers links between pages only.

Fourth series (2026-12-16, shown as mockups; the user: "A partout", A everywhere):

15. studio-share-Q18: **A page's `title` and `description` in the manifest.** A: the title alone (`Pay an order`), since `level` and the identifier are given beside it. The description is the user need for a use case and the `config.yml` description for a scope page (`null` when there is none, no fallback to the home page's sentence). The breadcrumb is the site's and starts with `Areas`.
16. studio-share-Q19: **Retired requirement.** A: its scope, `active: false` and `path: null`.
17. studio-share-Q20: **What the JSON report's contract covers.** A: what its JSON Schema describes, once the schema also describes the keys a host needs: a requirement's title, description and lifecycle, and the scopes' configuration in `scan`. `marker_coverage` and `legacy` are documented as outside the contract.
18. studio-share-Q21: **Frozen example.** A: the manifest and its schema, checked in. The Chief of Staff gives Studio the link once this change is merged.
19. Told to the user with these questions, no objection: names and shape as in section 4 of the specification, `manifest.json`, format number starting at 1; the schema sits beside the example and is not written in the folder at each run.

No open question is left from the spec critic or the first specification.
