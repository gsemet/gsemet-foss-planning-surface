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

Fifth exchange (2026-12-16), on the final specification:

20. studio-share-Q22: **The user agrees with one change: everything must be easy to override.** The user: "ok mais [...] il faut que tout soit surchargeable facilement (css,...) pour que adapte change directement et facilement (il le fera faire par un agent) les chunk html. ca doit etre decrit dans le skill egalement, normalement avec ces chunks s'ils sont bien faits, n'importe quel agent peut finir la personnalisation tout seul. en gros, tu vas fournir des chunks, et on verra bien dans markdown studio si celui ci est capable de regenerer exactement sa sortie avec juste en customisant les chunks que tu fournis."
    - A host may restyle anything inside the bodies, not only the colours: fonts, sizes, spacing, borders, corners, layout, hidden parts. This replaces the line of section 7 that says a host does not style the classes inside the bodies.
    - So the class names of the bodies are part of the contract: each is documented with what it marks, and covered by the format number (added: no change; removed or renamed: raised). The guard test covers them.
    - A host's plain rule wins over the delivered stylesheet, without `!important`, whatever the order in which the two load. A host may also leave `viewer.css` out and bring its own stylesheet. No appearance is fixed in an inline style that a host stylesheet cannot override.
    - A host may also transform the HTML of a body at build time: documented as allowed, with what must stay for the script to work.
    - The installed skill `okfreq` explains the customisation completely, so that an agent in another project can do it alone, with the command, the folder and the skill, without this repository or its documentation site: steps, names, recipes (colours, fonts, a block's layout, hiding a part, own stylesheet, dark mode, diagrams, wrapping in a frame), and how to check the result.
    - Acceptance target: Markdown OKF Studio regenerates its present output exactly by customising the chunks only. The trial itself is Studio's, started by its owner, not part of this change. In this change, the evidence is an agent that gets only the installed skill and a chunks folder, and restyles and wraps the example bundle's report to a given look.
    - Griller's check at okf-schema `f9d4df9` and Studio `230f888f`: the rules of the two `viewer.css` that style the report are identical line for line; okf-schema only adds base rules, a page header and about ten rules at the end, and the same class names appear in both generators. The target is realistic; the new specification must not rename these classes.

The specification is updated for this point, then the changed part is shown to the user again.

Sixth series (2026-12-16, the first two shown as mockups; the user: "A partout", A everywhere):

21. studio-share-Q23: **A host's general rule for bare elements** (`ul { margin: 0 }`, a reset on `*`). A: it does not change the report; a host rule that names a class of the report wins.
    - Limit found by the Griller and told to the user: a host rule on its own class or a state, such as `.content h2` or Furo's `a:visited`, is as strong as a rule on a report class, so it can still reach the report. No order-free stylesheet can avoid this. The documentation and the skill say it and give the correction (a rule on the report's class).
22. studio-share-Q24: **`!important`.** A: two delivered rules keep it, the one that hides retired requirements while History is off and the one that hides the closed search box. A host can do without them with its own stylesheet.
23. studio-share-Q25: **When Studio makes its trial.** A: after this work is merged and before 0.20.0 is released, against the merged, unreleased code. What Studio misses is corrected without a new format number. 0.20.0 waits for the result. The user starts the trial.

No open question is left.

## Approval (2026-12-16)

- **studio-share-Q26. Is the specification approved, for the running batch batch-02?** A: yes.
  The user saw the same body in three looks (delivered, Studio's cream, a dark site in two columns)
  and the known limit. No second critic pass.
- For the Chief of Staff: after the merge, give Studio the link to the frozen example
  (`studio-handoff.md`). The user starts Studio's trial, and 0.20.0 waits for its result.

Destination: running batch batch-02.
