# Validate and integrate PR 706: faster rendering, less memory

Take over pull request #706 and validate it through the normal flow, the long CI included, before any merge.

- PR (draft): https://github.com/gsemet/markdown-okf-schema-studio/pull/706, title "perf: accelerate large document rendering and cut memory usage".
- Branch `t3/optimize-studio-rendering-memory`, head ad9405e4b10aad5d48289810be5036eb104b42f4, 41 files, +3175/-460 (read on 2026-12-15).
- Made outside chantier by a T3 thread on antigravity/gemini-4-neon, at the owner's request.

Owner's words in that thread (2026-12-14): "A la fin tu pousses ta PR et tu donneras un CR au chief of staff qui reference la PR et le Cos va la faire reprendre et bien valider (longue ci) par le flux normal".

Goal as stated by the thread: much faster live rendering and opening of large documents and lower memory use, with no visual change, no new dependency and no lost feature or security guarantee. Its figures are its own and are not verified.

What it reports changing: direct AST to HTML writing; incremental render and sanitization by sections with bounded LRU caches; delta content patch that keeps comment highlights; fewer forced layouts in the page; viewport-first cooperative diagram scheduling.

Checks it reports: the pull request CI is green; `just check`, `just preflight` and `npm run test:breakout` pass locally. The heavy CI (integration, acceptance, perf, stress: `gh workflow run ci.yml --ref t3/optimize-studio-rendering-memory -f heavy=true`) has not been run.

To check in the review, noted by the Chief of Staff: the incremental sanitizer is security code, its output must equal the full sanitization.

Related items, to fold or keep at the grill: backlog `make-every-edit-cost-follow-the-changed-` (P1, same aim, left to the owner to run with gemini-4-neon on 2026-12-12); inbox `make-a-page-patch-cost-follow-the-change`, `draw-diagrams-when-they-come-near-the-vi`, `open-a-block-and-toggle-edit-mode-under-`, `find-why-leaving-edit-mode-can-take-14-t`.
