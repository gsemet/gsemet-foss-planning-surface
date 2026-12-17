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

Second series, after the spec critic (2026-12-16, shown as mockups; the user: "A partout", A everywhere). The numbers are those of this list, not those of the first specification:

8. publish-report-Q1: **White values.** A: white page, very light grey cards (the table of section 1).
9. publish-report-Q2: **Counts beside headings.** A: the readable secondary grey `#595959`. The pale grey stays for lines and separators, which the 4.5:1 text check does not cover.
10. publish-report-Q3: **One-page report (`--html-single`).** A: white too, one look everywhere.
11. publish-report-Q4: **Place in Read the Docs.** A: `/requirements-report/`, one entry in Reference and a card on the home page; its pages are outside the sidebar tree and the documentation's search, the report has its own search.
12. publish-report-Q5: **What must be green before GitHub Pages is updated.** A: the Linux `preflight` job.
13. publish-report-Q6: **Turning GitHub Pages on.** A: the user does it, Settings > Pages > Source "GitHub Actions", just before the merge. The Chief of Staff reminds the user before the merge and checks `has_pages`.
14. publish-report-Q7: **A diagram in one of our own requirements.** A: not here; the example bundle proves the drawing.
15. Told to the user with these questions, no objection: with the button on "auto", a diagram already drawn stays light when the computer turns dark, until the page is reloaded. It is a known limit of `sphinxcontrib-mermaid` 2.0.2 (it watches `class`, `style` and `data-theme`, not the system). The evidence row reloads the page for the diagram.

Binding from `okfreq-embeddable-report`, studio-share-Q22 (2026-12-16): a host may restyle anything in the bodies, the class names are part of the contract, and a host's plain rule wins over the delivered stylesheet. Its specification is being updated; its `02-answers.md`, item 20, is the authority. The Read the Docs version is the example of this and uses only documented names.

No open question is left.

Binding from `okfreq-embeddable-report`, studio-share-Q23 (2026-12-16): a host's rules for bare elements (Furo's on `h1`, `h2`, `a`, `code`, `table`) do not change the report. Furo's rules with a class or a state, such as `a:visited` and `a:hover`, still reach it: the Read the Docs stylesheet corrects those with rules on the report's classes. The passage of this specification that says Furo's bare-element rules win is corrected accordingly.
studio-share-Q25: Studio makes its trial after the merge and before 0.20.0 is released; the release waits for it.
The fade of retired requirements (70 %, secondary text about 3.4:1) stays out of scope.

## Approval (2026-12-17)

publish-report-Q8: A. The user approves this specification after the fact: it was coded and merged before the approval was given. The neutral default theme of `okfreq-neutral-default-theme-and-a-guide` changes its warm ink, link and focus colours.
