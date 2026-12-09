# Interview answers

Short name: `mermaid-size`

1. mermaid-size-Q1: **Default size.** C, natural size but tightened: Mermaid's font size and spacings are reduced by default (Mermaid config), no scale-to-fit and no height cap.
2. mermaid-size-Q2: **Elegance.** A, node text centered, edge labels without the offset beige frame, lighter borders and shadows, colours taken from the active theme (light, dark, high contrast).
3. mermaid-size-Q3: **Explicit user size.** A, always respected; the tightened default applies only when the user set no size.
Destination: running batch batch-13.
Spec critic: no (a styling change checked by visual tests; the user may flip it).
4. mermaid-size-Q4: **Target values** (Chief of Staff's decision, routine gap): 14px text (from 16px), spacings about 60% of Mermaid's defaults; the test requires the two screenshot diagrams to be at least 20% smaller in width and height.
5. mermaid-size-Q5: **`:width:` reading** (Chief of Staff's decision): the simpler reading; `:width:` only sets the shown width, the drawing keeps the tightened values; a diagram's own Mermaid config (font size, spacings) still wins.
6. mermaid-size-Q6: **Shadows** (from the user's Q2 answer "lighter borders and shadows"): lighter, not removed.

6. mermaid-Q4: **Reaching -20% (owner, 2026-12-09, after the Driver measured that elk ignores the spacings).** Keep the natural layout; raise the font size in the source and scale the diagram down uniformly on display; floor of 12px effective text; stop and report if -20% cannot be reached with that floor.
