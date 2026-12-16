# Answers

Short name: `scope-description`

(A first series, scope-description-Q1..Q4, was sent on 2026-12-15; no answer to it is recorded here.)

1. studio-share-Q2 (2026-12-16): **Scope names.** A: in the bundle's `config.yml`: title, description, order and "apart" (a scope shown apart, such as Studio's `delivery`). Every project gets it, and Studio drops its own list.
2. studio-share-Q7 (2026-12-16): **Split.** A: this CR is absorbed in the first of the three CRs of the sharing strategy. It is widened in place: title, order and "apart" join the description.
3. studio-share-Q8 (2026-12-16): **Version.** 0.20.0 is held to include this work.
4. studio-share-Q10 (2026-12-16): **Scope not described in `config.yml`.** A: no error and no warning; it shows its identifier, after the described scopes. Describing a scope that does not exist is reported by `okfreq lint`.
5. studio-share-Q11 (2026-12-16): **Grilled enough.** The user: B, specify for the running batch.

Destination: running batch batch-02.

Spec critic: yes, it changes the public configuration and what every report shows.

6. scope-description-Q5 (2026-12-16): **Order.** A: the order of the entries in the file. The keys sit in the scope's own entry under `scopes`; no `order` key.
7. scope-description-Q6 (2026-12-16): **Described scope that no requirement uses.** A: a warning that does not change the exit code, except that nothing is reported while the bundle has no requirement at all. A wrong value (an empty title, for example) is an error in every case.
8. scope-description-Q7 (2026-12-16): **Letter case.** B, against the recommendation: `payments` in `config.yml` and `Payments` in a requirement are two scopes; the warning names the near match so that the author corrects the letter case.
9. scope-description-Q8 (2026-12-16): **"Apart".** A: a separate list under the others on the home page, with one neutral colour; in the tables the scope keeps its place.
10. scope-description-Q9 (2026-12-16): **Markdown report.** A: two more columns (title, description) and the file's order, only when at least one scope is described; otherwise the report is unchanged.
11. scope-description-Q10 (2026-12-16): **Markup in a description.** The user, in their own words: "mais il faut la conversion en html" (but it must be converted to HTML). Neither option as written: a description is inline Markdown (emphasis, code, links); the Markdown report keeps it as Markdown and the HTML reports convert it to HTML. Reading by the Griller, told to the user: a title stays plain text, and raw HTML in a description is never passed through to the pages. The JSON report carries the source text.
12. studio-share-Q4 (2026-12-16), settled in `okfreq-embeddable-report`: an addition does not change a format number, so the JSON report's `format_version` stays 3.

Fixes from the spec critic (2026-12-16, 5 points; checked by the Griller at `origin/main`), no choice for the user:
- The example's `config.yml` is generated: the `refresh-okfreq-examples` recipe of the `justfile` rewrites the `Core` scope line, and `just preflight` runs it. The recipe must write the description of `Core`, and the evidence is checked after the recipe has run.
- `format_version` is decided (12 above), no longer proposed.
- The spec's statement that descriptions are shown as plain text, and that a project's setup gets early warnings, follow answers 7 and 11.

Third series (2026-12-16, shown as mockups; the user: "A partout", A everywhere):

13. scope-description-Q11: **Links in a description.** A: only `http://` and `https://` become links; any other link shows its text.
14. scope-description-Q12: **Heading of the separate list.** A as asked to the user: "Other areas" (short, true for any project). This is not the spec-writer's recommendation.
15. scope-description-Q13: **Neutral colour.** A: `#78716c`, which no area uses.
16. Told to the user with these questions, no objection: in a home page row with a description, the title is the link to the area and not the whole row; a description is readable in full, on narrow screens too.

17. scope-description-Q14 (2026-12-16): **Specification approved.** The user: A. Destination unchanged: running batch batch-02.
