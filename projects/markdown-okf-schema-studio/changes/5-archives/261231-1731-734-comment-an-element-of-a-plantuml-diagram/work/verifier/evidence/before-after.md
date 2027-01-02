# CR-734 before and after

Before: base 1afa4b3368286fe65be7f7bfafb23b14f69624b5 (`1afa4b3`). After: head 23e14bb659e2bebd0e4fd1a2c3c8f466e939fb7b (`23e14bb`).
Real web host page bundle and built-in engine, in Chromium. One document shows the same component diagram
written in a `plantuml` fence (top) and kept in `parts.puml` (bottom, three lines above `@startuml`).

| Pair | Before | After | What it shows |
| --- | --- | --- | --- |
| Box, light | before-light-file-box-click.png | after-light-file-box-click.png | Base: no outline, no button on the file's diagram. Head: the box is outlined with the Comment button |
| Box, dark | before-dark-file-box-click.png | after-dark-file-box-click.png | The same, dark preview theme |
| Arrow | (none on the base) | after-light-file-arrow-click.png, after-dark-file-arrow-click.png | The arrow of the file's diagram picked |
| Highlight | (none on the base) | after-light-highlighted.png, after-dark-highlighted.png | Stored threads on a box and an arrow of each diagram: same look written and in the file |

CI visual job of the head (run 52970678291, scenarios v81 and v82): ci-v81-written-and-file-light.png,
ci-v82-written-and-file-dark.png.

Reproduce: build each checkout (`npm run compile`, `npm run bundle`, `npm run bundle:web-host`), then
`node --import file:///ROOT/scripts/register-myst-patches.mjs ../probe.cjs ROOT before|after OUTDIR light,dark`
with `STUDIO_REQUIRE_CHROMIUM=1`. Logs: ../probe-before.log, ../probe-after.log (light),
../probe-before-dark.log, ../probe-after-dark.log (dark). The `dark` rows of the first two logs ran in a
light preview (the host theme alone does not turn it dark): only the `-dark` logs and images are dark.

Not shown: a real PlantUML JAR or command (P3).

Look: each image opened once, no username and no home folder in any.
