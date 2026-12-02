# Clip: Mermaid, PlantUML and Vega-Lite drawn from their own files

The owner asked, on 2026-12-02, for diagrams kept in their own files: "support des directives
fichiers externes pour puml, vega (avec des jolis diagrammes genre sankey)". The feature shipped in
v1.14.0 (`{mermaid} file.mmd`, `{uml} file.puml`, `{vega-lite} file.vl.json`, with the shared options
`:alt:`, `:width:`, `:align:`, `:caption:`, `:label:` or `:name:`). Then he said "Faisons les clips".

This change makes one feature clip that shows it, by the feature clip process of the repository
(`docs/demo-video/guidelines/feature-clip-process.guidelines.md`):

- a Mermaid Sankey (`sankey-beta`) kept in a `.mmd` file: the pretty centre of the clip;
- a PlantUML diagram kept in a `.puml` file;
- a Vega-Lite chart kept in a `.vl.json` file;
- each drawn by its own directive with a caption, in the colours of the theme.

The clip is `diagram-files-mermaid-plantuml-vega`: 5 to 30 seconds (aim: under 20), filmed on the
Marketplace v1.14.1 (or a later 1.14.x patch), in Cream, with the text editor beside Studio so the
three directives show. The owner reviews the storyboard before the take, then the clip in the pull
request.

> [!NOTE]
> The Sankey is Mermaid's, not Vega's: the shipped Vega and Vega-Lite have no Sankey. The owner
> chose to show the three kinds together.

Where it goes: the GIF in two docs pages, Mermaid and charts; the WebM on the site's Videos
page (automatic). The release v1.14.1 is already published, so, in the owner's words, "it goes with
the next release": its GIF in that release's notes and its MP4 in the GitHub release and the
announcement. This change itself writes no release notes.

What does not change: no product code, no requirement, no writing-skill text.
