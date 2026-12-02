# Spec critic, round 2 (2026-12-01)

Five findings. The Chief of Staff's decision follows each; all applied in 03-change-spec.md, on this CR's side only (the sister's spec, final, is unchanged).

1. plantUmlBases collection. CR-526 (include-fix) collects the bases in the "plantuml diagram" rule of mystNormalize.ts (passing a `plantUmlBases` set through NodeVisit/normalizeNode/walk); this CR deletes that rule. The spec cited mystRenderer.ts:209/:292 as the collection points: they only set `plantUmlBase` on the node.
   Decision: collect wherever include-fix finally does; if still the normalize rule, move the collection to the step that writes `data-plantuml-base` (per-kind step's `diagramAttributes` or the "diagram figures" pass) and remove the `plantUmlBases` argument from normalize. Fix the line references. include-fix's test 1 guards the result.
   Applied: A2, "Relation to include-fix" (collection in the "diagram figures" conversion where it merges `diagramAttributes`), "Architecture and size", AC7.
2. `:alt:` on the drawn picture. The page modules hard-code the alt (mermaidPreview.ts:101 "Mermaid diagram", plantumlDiagram.ts:212 "PlantUML diagram"); `data-diagram-alt` never reaches the picture.
   Decision: each page module of the four kinds copies `data-diagram-alt` to its picture, the old texts as default; Vega's inline svg gets `role="img"` and `aria-label`. A page test per kind in AC4.
   Applied: "Sizing and alt", decision 9 (Vega default "Chart diagram", the div's aria-label), DIAG-135 row, AC4.
3. PlantUML through the JAR (`useJar`): the host draws in injectPlantUmlDiagrams (plantUmlRenderer.ts:465-498); no page module runs, so `sizeDrawnDiagram` and the alt copy never apply, and A4's "no data-render-state from the host" is false there.
   Decision: the host copies `data-okf-width` and the alt onto the injected img (same result as sizeDrawnDiagram); add a render test; exempt the JAR path from A4's sentence explicitly.
   Applied: A4, "Sizing and alt", DIAG-105, AC4.
4. PlantUML errors. The spec's "error box with myst-diagram-error" does not fit PlantUML: the built-in engine's syntax error is its own picture with state `error` and no box (DIAG-032, 63977dfe..011f0f5e).
   Decision: the error picture stays as is (state error, no box, source panel shown). The message case (`p.myst-plantuml-error`, from showMessage and the JAR path) also gets `myst-diagram-error`, keeps the old class, stays a `p`. AC8 says what a broken `.puml` file shows and that the class check applies to the message case.
   Applied: "Error display", DIAG-032, DIAG-105, AC8, AC12.
5. Source panel on error for the file and image-link forms. contentBlockStyles.ts:459-461 are sibling rules (diagram `~` details); inside `a.myst-diagram-file` the details is no longer a sibling of the diagram div.
   Decision: make sure a rule (the sister's in diagramStyles.ts if it covers it, else one this CR adds) shows the source `details` in error/unavailable for the direct and the `figure > a.myst-diagram-file > .myst-diagram` shapes, four kinds; name the selector. AC8 checks the computed display in the visual scenario or a stylesheet test.
   Applied: "Error display" (selector named: a sibling rule on `.myst-diagram` and `a.myst-diagram-file:has(> .myst-diagram:is(...)) ~ details.myst-diagram-source`), AC8 (stylesheet test plus visual `shownSource`).

## Round 3 (2026-12-01)

No blocking finding. The Chief of Staff applied the four should-fix points: the source panel relies on CR-527's rule (no CSS here, AC8 adjusted); the sister is named CR-527 by its batch folder; include-fix is committed at `ced2f570`; DIAG-023 moved to the DIAG-032 wording; Vega's drawn element is the `svg` inside `live.host`; the empty `{plantuml}` message is listed as a behaviour change. Spec final.
