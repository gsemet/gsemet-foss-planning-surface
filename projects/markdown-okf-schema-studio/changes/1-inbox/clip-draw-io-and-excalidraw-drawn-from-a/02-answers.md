# Answers: Clip of draw.io and Excalidraw drawn from an external file

Source: the owner's word "Faisons les clips" (2026-12-02), and earlier "support de drawio et
excalidraw directement (fichier externe)". There was no grill with the owner: the six rulings below
are the Chief of Staff's, given 2026-12-02 when this change request was handed to the Spec-writer.
Each is recorded as given, with its why.

## A1. The clip (Chief of Staff, 2026-12-02)

Clip name `drawio-excalidraw-files`. One clip, 5 to 30 s, aiming under 15 s, in the guideline's
format: MP4, WebM and GIF in Git LFS, the poster and the evidence files. It shows both directives
(`{drawio}` and `{excalidraw}`) with an external file, the drawings in the theme's colours, and one
change of a file that draws again. The demo files are small, readable and pretty: a flow for
draw.io, a hand-drawn sketch for Excalidraw; neutral content, no personal data.

Why: the owner asked for "the clips" of the external-file support; one clip for the two directives
keeps it in one view and within the guideline's length (section 2 of the guideline: 5 to 30 s, most
under 12 s); the file change is what "external file" adds over a fence.

## A2. The version filmed (Chief of Staff, 2026-12-02)

The features shipped in v1.14.0 and are on the Marketplace in v1.14.1 (published 2026-12-02). The
take uses the Marketplace (no `--vsix`), and `check.json` names the version. If the machine's
display cannot take it (`just clip drawio-excalidraw-files doctor`), the Driver stops and reports;
no fallback.

Why: the guideline films a released feature from the Marketplace (section 1, `setup`) and shows
"the version the clip says" (section 6); the display rule has no workaround in the kit, and the
floor forbids a fallback.

## A3. The order of work (Chief of Staff, 2026-12-02)

The guideline's "storyboard first": the Driver writes the storyboard draft and one trial take with
its key pictures in the CR's work folder (outside the repository, before any branch), then hands
back `blocked approval: storyboard`, and the owner edits the on-screen rows. Only then the take,
render, check, and the pull request with `clip.md`, `scenario.mjs`, `stage/`, the outputs, and the
GIF inline in the PR body. The specification states this as steps with the hand-back points. The
Driver edits no project file itself: a coder writes the scenario.

Why: the guideline's first rule is that the maintainer always has an up-to-date storyboard and
corrects the clip on paper before anything is filmed ("The storyboard first", steps 1 to 5); the
chantier roles keep project files in the coder's hands.

## A4. Destination (Chief of Staff, 2026-12-02)

Changed since the owner's first word, because v1.14.1 is already published: the GIF goes in
`docs/user/drawio.md` and `docs/user/excalidraw.md` under the feature (the embed rule of the
guideline, section 4); the WebM is picked up by the site's Videos page; the MP4 is for the owner's
post. The notes of the next release may carry the clip (guideline section 4, release-process steps
3 and 7.1). This CR changes no release notes, and no CHANGELOG line beyond what the project rule asks
for a docs or clip change (the Spec-writer checks the rule and says it).

Why: the intake's destination was the notes of v1.14.1, which were published without the clip
(the v1.14.1 release CR-540 kept an unapproved clip out, never holding the Open VSX fix); the docs
pages and the Videos page take a clip at any time, and the next release's notes are that release's
decision.

## A5. Takes and other app-window work (Chief of Staff, 2026-12-02)

A take opens a real VS Code window and overwrites the clipboard: it never runs while another change
runs app-window tests on the same machine (`local-worktree.guidelines.md`). The second clip CR,
`clip-mermaid-plantuml-and-vega-drawn-fro`, takes after this one: the specification says so
(`after`).

Why: two app-window runs on one machine fight for focus and the clipboard (guideline section 1, last
paragraph; local-worktree guideline); one clip at a time keeps each take reproducible.

## A6. Requirements, writing skill, tests (Chief of Staff, 2026-12-02)

No requirements change (a clip films a feature, it adds no SwRS); no writing-skill change. The
Spec-writer checks what the constitution says about a clip change (CHANGELOG, tests) and says it.
`just clip-kit-test` runs in `just check` on the shipped `clip.md`: the specification says so.

Why: constitution section 1 ties an SwRS to a feature or fix of the product, section 6 ties the
writing skill to a rendered syntax; a clip changes neither. The storyboard parser's tests are the
check a shipped `clip.md` gets in `just check` (guideline section 2).
