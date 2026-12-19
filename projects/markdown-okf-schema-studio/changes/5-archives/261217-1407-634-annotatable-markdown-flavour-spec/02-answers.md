# Answers

Short name: `annotation-spec`

## Series 1 (2026-12-16, the owner)

1. annotation-spec-Q1, name: none of the offered names. The owner, verbatim: "faut trouver un meilleur sigle en 3 lettre qui fini par FM" (a better three-letter acronym ending in FM). Open: see the next series.
2. annotation-spec-Q2, scope: "Tout ce que le Studio ajoute": everything the Studio adds to GFM (radio lists, directives, diagrams and so on), not only the annotations.
3. annotation-spec-Q3, diagrams: "Décrire l'existant (Recommended)": a thread on a whole diagram as today; a target on an element of a diagram is announced as not defined yet.
4. annotation-spec-Q4, versioning: "Version propre, dès 0.1": the specification's own version, independent of the Studio's, starting as a 0.1 draft whose format may still break.

## Series 2 (2026-12-16, the owner)

5. annotation-spec-Q5, acronym (closes answer 1): "CFM, Collaborative": **Collaborative Flavored Markdown (CFM)**. Told to the owner: a small clash with Collaborizm's CFM; web search only, no check of npm, trademarks or domains.
6. annotation-spec-Q6, what the Studio did not invent (MyST directives, Mermaid, PlantUML, Vega, Excalidraw, draw.io): "Renvoyer et préciser (Recommended)": the specification lists what is supported, with one example each and the deviations, and links to the upstream source for the rest. It defines in full only what the Studio invented (threads, targets, radio lists, colour spans, checkboxes outside lists).
7. annotation-spec-Q7, partial adoption: "Oui, par modules (Recommended)": one page, divided into modules (annotations, interactive elements, directives, diagrams); a tool may claim "CFM 0.1, Annotations module".
8. annotation-spec-Q8, raw Markdown: "Deux adresses jumelles (Recommended)": the HTML page and the same text at a neighbouring `.md` address, announced by the page to tools and agents, with "Copy raw text" and "Download .md" buttons. Accepted limit: a plain request to the HTML address still gets HTML. This replaces the request's "when it is pointed to or downloaded it serves the plain Markdown source".

## Series 3 (2026-12-16, the owner)

9. annotation-spec-Q9, specification and Studio disagree: "Un test échoue (Recommended)": every example of the specification is run by the tests; a Studio change that breaks one fixes the code, or changes the specification and its version, in the same pull request. No list of tolerated deviations.
10. annotation-spec-Q10, how an example is shown: "Source et rendu côte à côte (Recommended)": the Markdown beside what the Studio really displays (highlight, open thread, frames), produced when the site is built. The `.md` keeps the source and one sentence describing the result.
11. annotation-spec-Q11, legacy formats (`<!-- THREAD`, `.comments.json`): "Ne pas en parler": the specification does not mention them.
12. annotation-spec-Q12, front matter: "Oui, un module Propriétés": a Properties module (front matter, OKF schemas) is part of CFM. This adds a module to answer 7.

## Series 4 (2026-12-16, the owner)

13. annotation-spec-Q13, does the specification also fix what a reading tool must do: "pas compris, de quel deplacement tu parles. je pense que decrire le format seul est suffisant": **the format alone**. The move meant was: lines added above a commented code passage make its stored line and column stale; explained to the owner after this answer.
14. annotation-spec-Q14, licence of the specification text: "CC BY 4.0 (Recommended)".
15. annotation-spec-Q15, older versions: "Une adresse par version (Recommended)": `/cfm/` shows the latest version, `/cfm/0.1/` stays online for good.
16. annotation-spec-Q16, delivery: "Un seul changement": one change, version 0.1 with the five modules (Annotations, Interactive elements, Directives, Diagrams, Properties).

## Series 5 (2026-12-16, the owner)

17. annotation-spec-Q17, social card picture: "Source et rendu (Recommended)": a few lines of commented Markdown on the left; on the right the same text highlighted with its thread open. 1200 x 630.
18. annotation-spec-Q18, social card text: "A, centré commentaires (Recommended)": title "Collaborative Flavored Markdown (CFM)"; description "Comment threads on text, code and images, stored in the Markdown file itself. An open specification, with examples."
19. annotation-spec-Q19, grilled enough after a full restatement: "Oui, prochain batch (Recommended)". Start the spec-writer and the critic, then mark it ready.

Destination: next batch (3-ready).

Spec critic: yes; a public, versioned format other tools may adopt, and kept addresses, so a mistake lasts.

## Series 6 (2026-12-16, the owner; after the spec critic)

20. annotation-spec-Q20, syntax with no module (GitHub alerts, footnotes, wiki links, `{toctree}`, `{include}`, some HTML): "mais ce sont pas des extensions myst ? notes de bas de page, include je crois que c'est du myst. html aussi. toc je crois que c'est github ou gitlab qui le supporte. liens wiki tu parles des wikilinks? donc je pnse toc => GFM; note de bas de page, include, html => MyST; et les autres => nouveau scope extension. montre moi ce que ca donnerait". Open: the resulting split is to be shown to the owner.
21. annotation-spec-Q21, what the page says of its GFM base: "liste moi les ecarts". Open: the list is to be shown first.
22. annotation-spec-Q22, checking what the page draws: "À chaque pull request (Recommended)": every pull request displays every example in a real Chromium, in an existing job.
23. annotation-spec-Q23, external image: "Fichier à côté (Recommended)": image files beside the document and SVG written in it; a web image is announced as not defined yet.

## Series 7 (2026-12-16, the owner, by message; the question card was closed unanswered)

"fait une CR pour combler le manques du GFM, en y incluant les slash command, icones ... cette CR comblera les écarts identifié juste apres. donc on déclare les écarts et il ne faudra pas oublier de combler apres. attention svg => ca va dans extension non ? pose moi les questions qui te restent"

24. annotation-spec-Q24, modules (closes answer 20): the proposed table was shown and corrected on one point, so it is taken with it: GFM base (raw HTML included); **Annotations**; **Extensions** (replaces Interactive elements: radio lists, checkboxes outside lists, colour spans, GitHub alerts, `[TOC]` and `[[_TOC_]]`, wikilinks, context tags, and **SVG**: the `svg` fence and the raw `<svg>` block); **MyST** (replaces Directives; also footnotes, `{include}`, `{toctree}`, `{contents}`); **Diagrams**; **Properties**.
25. annotation-spec-Q25 (closes answer 21): CFM 0.1 declares the deviations from GFM: bare e-mail, `mailto:` and `xmpp:` not linked; `~x~` literal; `~~~x~~~` struck with a tilde left on each side; `www.` opened as `https://`; disallowed HTML removed instead of shown as text. A separate change closes them right after.

## Series 8 (2026-12-16, the owner)

26. annotation-spec-Q26, rendering beside each example: "Capture du vrai Studio (Recommended)": a capture of the real Studio page, made again at each site build.
27. annotation-spec-Q27, six minor points: "Oui, les six (Recommended)": (1) the Markdown addresses are `/cfm/index.md` and `/cfm/0.1/index.md`; (2) a wording fix keeps the version, a changed rule or example result changes it; (3) the tests follow the latest version, and an older version keeps its frozen pictures; (4) old bold alerts (`> **Note**`) are not mentioned; (5) the licence credits "the Markdown OKF-Schema Studio project", no person's name; (6) the new StRS "A tool author learns the Studio's Markdown from its specification" is approved by the owner.

Follow-up: `close-the-gfm-gaps` closes the deviations of answer 25 right after this change, in the same next batch (its answers 1 and 2).
