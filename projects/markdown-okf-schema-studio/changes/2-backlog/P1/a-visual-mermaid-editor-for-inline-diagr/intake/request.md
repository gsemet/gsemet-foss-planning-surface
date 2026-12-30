# A visual Mermaid editor for inline diagrams and mmd files

# A visual Mermaid editor, for inline diagrams and .mmd files

Asked by the user (2026-12-30): P1 of the next batch. A Mermaid editor inside Studio, for diagrams written in Markdown and in their own .mmd files, as powerful as the one shown in the user's demo video (Stately's Mermaid editor, stately.ai/mermaid; the video stays on the user's machine, not published).

What the video shows:
- paste Mermaid, get a diagram; code and diagram side by side;
- edit on the diagram and the code updates itself, comments and formatting kept: colors, texts, shapes, reconnecting and adding arrows;
- put things exactly where you want them, with alignment guides; one key for auto-layout;
- step through state machines;
- sequence diagrams: actors, drawing messages, dragging them into order.

The user's lead: fine placement is Mermaid's big weakness, and https://github.com/RohanAdwankar/oxdraw seems to allow it. Read on 2026-12-30: MIT, Rust with a WASM layout and a React editor, stores positions as comments inside the .mmd file, flowcharts first. Standard Mermaid ignores those comments, so other renderers would not show the placement: to study (study first: where positions live, what Studio renders, what to reuse).

Related: CR-753 (text edit of boxes and arrow labels) and the .mmd text edit follow-up.
