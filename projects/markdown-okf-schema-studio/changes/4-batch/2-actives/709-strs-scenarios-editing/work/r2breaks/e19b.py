T = ["page/runtimeEmptyDocument.test.ts"]
BREAKS = [
 ("first-below-props", "src/page/features/insertPoints.ts", "+ (standalone && !rt.blocks.propertiesSection() ? \" sphinx-preview-insert-point--first\" : \"\")", "+ (standalone ? \" sphinx-preview-insert-point--first\" : \"\")", T),
]
