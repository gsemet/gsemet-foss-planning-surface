# CR-704 diagnosis, PR #845 at 9dbb2be (runs 52141670547, 52141737466)

1. VSIX walks, proven: `.cache/apt-archives/*.deb` (64 files) is packaged; `.vscodeignore` lacks `.cache/**`.
2. diag-005-s2 SVG, test issue: the walk asserts a luminance on the host VS Code theme's text colour.
   This branch's theme change (`watchPreviewTheme`) plays no part.
3. DIAG-003 S1 JAR, test probe fails: `-version` exits non-zero with empty stderr; `-pipe` was never run.
open:
- "Failure 2": why that window's foreground is Abyss's #6688cc.
- "Failure 3": why `-version` fails, and whether the product's `-pipe -tsvg` works with Ubuntu's JAR.

## Proof and reproduction

Log lines: `<CR folder>/evidence/ci-52141737466-diagrams-failures.txt`. Nothing was run here (no test,
gate or packaging): the proof is the CI logs, artifacts and code reading.

## Failure 1: VSIX (proven)

- Log: `328 files, 249.55 MB`, then `package content check: unexpected entry extension/.cache/apt-archives/*.deb`,
  `64 of 328 entries on no pattern`, `ACCEPTANCE FAILED: diagrams.vsix.acceptance`.
- Cause: `just dev-ci plantuml` keeps apt archives in the checkout; vsce ignores `.gitignore` (`/.cache/`).
  trust-security passes because its shard runs plain `just dev-ci` and restores no `.cache`.
- Fix: add `.cache/**` to `.vscodeignore`. It also protects a developer's local VSIX.
- Reproduce (Linux, not run): `just dev-ci plantuml`, then `node scripts/package-extension.mjs`.
- Next: the two VSIX walks (`installed-diag-006-s3`, `installed-diag-008-s3`) run on CI for the first
  time; per the coder notes they passed on Windows.

## Failure 2: diag-005-s2-svg

- `test/integration/acceptance/diagrams.acceptance.ts` l.384-390. Timeout on the dark theme,
  both texts `rgb(102, 136, 204)`.
- It is the first pass (`themes=0`, no click yet): after a click the page is in Studio's dark or white
  mode, whose text colours are #d4d4d4 and #1f1f1f. So the colour is `--vscode-editor-foreground`
  (mode "current" after `pinStoredWorkspaceChoices`).
- The picture's `var(--text)` is pure CSS (`svgSanitizer.ts` SVG_THEME_VARIABLES): no product bug seen.
- #6688cc: among VS Code 1.151.1 built-ins, only Abyss's editor.foreground (luminance 0.25, the test
  wants > 0.5). Nothing in the repo or test profile sets a theme; the trust-security window shows
  2026 Dark colours (#191A1B side bar). Source not found.
- Fix, independent of the theme, in that loop:
  - read, per picture text, `fill` and `getComputedStyle(text.closest("figure")).color`; wait for equal;
  - after `changeTheme` (Studio's own palette) also require a fill different from the first pass and
    keep the luminance check there only;
  - put `workbench.colorTheme` (`vscode.workspace.getConfiguration("workbench")`) in the wait's label,
    so a further failure names the theme.
- Next, never reached on CI: the theme toggle pass, then edit mode (click each picture, editor holds its
  `aria-label`, Escape closes). The walk bench twin (`test/walks/diagrams.test.ts`) passes on Linux.

## Failure 3: DIAG-003 S1 (visual-3 and acceptance)

- `test/shared/plantUmlJar.ts`: `java -Djava.awt.headless=true -jar jar -version`, status not 0, stderr
  empty, 0.3 s (walk) and 1 s (acceptance). Status and stdout are not reported.
- The product never runs `-version`: `plantUmlRenderer.ts` runs `-pipe -tsvg`. No CI job had run the
  real JAR before (other jobs use fakes or the `plantuml` wrapper), so nothing shows either way whether
  a user with this JAR and temurin-25 is affected.
- Unproven guess: PlantUML 1.2020.2's `-version` self-test dislikes Graphviz 14.1.2 and says so on stdout.
- Fix in `findPlantUmlJar` (serves both suites):
  - probe as the product runs it: `-jar jar -pipe -tsvg`, input `@startuml\nA -> B\n@enduml\n`,
    require status 0 and `<svg` in stdout;
  - on failure report `status`, `signal`, `error`, stderr and the start of stdout;
  - read `version` from `-version` stdout without requiring status 0.
- If `-pipe` also fails on CI, it is a user-facing fault or a too old JAR, and no round is left. Check it
  on a CI run before the last push is final; fallback (a CI choice): `dev-ci plantuml` downloads a pinned
  upstream JAR with its sha256 and sets `STUDIO_PLANTUML_JAR`.
- Next, never reached: preview leaves the built-in engine (60 s), pictures contain
  `JarOneCaller`/`JarTwoCaller`/`JarThreeCaller`, differ from the built-in ones, exactly 3 Java starts
  with `-jar <jar>`, at most 2 at once. A 2020 JAR's SVG is the main unknown there.

## Job times, heavy run 52141737466

| Job | Total | Set-up | Test step |
| --- | --- | --- | --- |
| acceptance (diagrams), failed | 4m02 | 40 s (apt from cache) | 3m11 |
| acceptance (trust-security) | 1m34 | 26 s | 1m04 |
| acceptance (rendering-core) | 1m51 | 38 s | 1m08 |

Diagrams launches: trusted 71 s (includes a 22 s timeout), VSIX 111 s (packaging 250 MB). A healthy
shard should take about 4 min or less, test step about 3 min (estimate: no green run yet). A cold apt
cache adds download time to set-up. Today's limits: job 30 min, test step 20 min.
