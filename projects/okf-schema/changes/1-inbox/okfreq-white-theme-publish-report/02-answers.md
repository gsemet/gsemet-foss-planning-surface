# Answers

Short name: `publish-report`

1. studio-share-Q3 (2026-12-16): **Publication.** Two outputs: one inside Read the Docs, in the documentation's theme, to show the simple integration; one plain, with the built-in theme, close to Studio's look but on a white background, without the cream.
2. studio-share-Q5 (2026-12-16): **Where the plain site goes.** B: GitHub Pages, at its own address.
3. studio-share-Q6 (2026-12-16): **Dark mode.** A: the Read the Docs version follows the light/dark button, the plain site stays white.
4. studio-share-Q8 (2026-12-16): **Version.** 0.20.0 is held to include this work.
5. studio-share-Q9 (2026-12-16): **When GitHub Pages is updated.** B: at each merge into `main`. It may show requirements that are not in a released version yet.
6. studio-share-Q12 (2026-12-16): the Read the Docs version is built from `okfreq generate-report --html-chunks <dir>` (CR `okfreq-embeddable-report`), as the real example of a host; GitHub Pages uses `--html-site`.
7. studio-share-Q13 (2026-12-16): **Grilled enough.** The user: A, specify for the running batch.

Spec critic: yes, it changes the default look for every user and publishes a public site at each merge.

Destination: running batch batch-02.

Decided in `okfreq-embeddable-report` on 2026-12-16, and binding here:
- studio-share-Q14: the bodies come without the Mermaid script. The Read the Docs version draws the diagrams with the documentation's own tool (`sphinxcontrib.mermaid` is already in `docs/source/conf.py`).
- studio-share-Q15: scope colours are replaceable; the dark version of Read the Docs lightens them.
- studio-share-Q17: the Read the Docs version turns the report's `/` key off, since Sphinx uses it for its own search; the button opens the report's search.

Fixes from the spec critic (checked by the Griller at `f9d4df9`), no choice for the user:
- The white values also replace the cream in the site's own frame (page background, top bar), wherever the embeddable report puts those rules; the "no cream value" test covers them.
- The HTML reports are in no released version (latest tag v0.19.0): the text for the release notes presents them as new, white, with the two public addresses, and does not mention the cream.
- `docs/source/_ext/okfreq_report.py` joins the `style`, `style-check`, `lint` and `typecheck` recipes of the `justfile`, named in section 4.
- All 37 requirements are `proposed` and none is approved: adding a diagram to one needs no new approval. The wording of that question is corrected.
