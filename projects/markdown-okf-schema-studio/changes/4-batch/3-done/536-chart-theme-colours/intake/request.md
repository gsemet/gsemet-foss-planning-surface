# Hierarchy and flow charts in the theme colours, documented in the skill

**Graphiques hiérarchiques et de flux aux couleurs du thème, documentés dans le skill**
Faire suivre le thème de l'aperçu (clair, sombre) :
- Vega : `range.heatmap` et `range.ramp` (du fond vers l'accent), et une couleur atténuée pour `path`, `shape` et `rule`.
- Mermaid : `cScale0`–`cScale11` pris dans la palette des graphiques (le treemap sort aujourd'hui noir en sombre).
- Sankey Mermaid : liens en `gradient` sans `mix-blend-mode: multiply` (noirs en sombre aujourd'hui), nœuds repeints avec la palette après le tracé.

Ajouter au skill `writing-for-markdown-okf-schema-studio` un exemple prêt à copier de heatmap (Vega-Lite), treemap et arbre (Vega), Sankey et treemap (Mermaid, avec la mention « beta »), sans couleur en dur, et la limite « Sankey Mermaid : pas d'accents dans les noms ». Vérifier chaque exemple en clair et en sombre, dans l'export HTML et en mode restreint (test visuel du groupe `diagrams`).