# Intent: Clip of draw.io and Excalidraw drawn from an external file

## What the owner asked (verbatim)

- Earlier: "support de drawio et excalidraw directement (fichier externe)", the request the
  features of v1.14.0 answered (Excalidraw: CR-527, PR #561; draw.io: CR-535, PR #570; both from GitHub issue #557).
- 2026-12-02: "Faisons les clips".

## Why

Since v1.14.0 Studio draws a draw.io diagram and an Excalidraw drawing kept in their own files,
from a `{drawio}` or `{excalidraw}` directive, in the preview theme's colours, and draws them again
when the file changes. Nothing shows it in motion: the docs pages (`docs/user/drawio.md`,
`docs/user/excalidraw.md`) are text only. A feature clip of a few seconds shows a reader what the
feature does before they read the page, and gives the owner a video for a post.

## Outcome

One feature clip, `drawio-excalidraw-files`, made by the project's feature clip process
(`docs/demo-video/guidelines/feature-clip-process.guidelines.md`): the storyboard first, reviewed by
the owner before the take; then the take of the published extension (Marketplace 1.14.1) in a real
VS Code window; the MP4, WebM and GIF in Git LFS with the poster and the evidence; the GIF embedded
in the two docs pages under the feature; one pull request the owner reviews with the GIF inline.
No product code, requirement, writing-skill or release-note change.
