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
