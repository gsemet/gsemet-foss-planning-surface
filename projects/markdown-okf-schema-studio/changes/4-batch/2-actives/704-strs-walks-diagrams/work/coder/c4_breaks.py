"""C4: break one path at a time in src/, rebuild, run its walk, restore the file byte for byte.

Usage: python c4_breaks.py <worktree> <first> <last>
"""
import os
import pathlib
import re
import subprocess
import sys

BREAKS = [
    ("DIAG-001 S1", "the Mermaid action adds", "src/page/modules/blockEditActions.ts",
     'A[Start] --> B[End]\\n```", "Start");', 'A[Start] --> B[End]\\n```", "End");',
     "the Mermaid action selects End, not Start"),
    ("DIAG-001 S2", "a Mermaid fence with a mistake", "src/page/modules/mermaidError.ts",
     'details.setAttribute("class", "myst-mermaid-error-details");',
     'details.setAttribute("class", "myst-mermaid-error-details");\n  details.open = true;',
     "the parser error is unfolded"),
    ("DIAG-002 S2", "the built-in engine cannot draw shows", "src/page/modules/plantumlDiagram.ts",
     "return `The built-in PlantUML engine could not render this diagram: ${cleaned",
     "return `The engine could not render this diagram: ${cleaned",
     "the engine's own failure message is reworded"),
    ("DIAG-003 S1", "a real Java draws", "src/core/render/plantUmlRenderer.ts",
     "export const PLANTUML_MAX_CONCURRENT_RENDERS = 2;", "export const PLANTUML_MAX_CONCURRENT_RENDERS = 3;",
     "three Java runs at once"),
    ("DIAG-004 S1", "includes a file follows", "src/session/features/plantUml.ts",
     "preview.plantUml.includeWatch.remember(manager.canonicalPath(answer.watch));", "",
     "the included file is not remembered for the watch"),
    ("DIAG-004 S2", "a uml directive and an image link", "src/core/render/diagramKinds.ts",
     'extensions: [".puml"],', 'extensions: [".plantuml"],',
     "an image link to a .puml file is no diagram"),
    ("DIAG-005 S1", "Vega-Lite and Vega charts are live", "src/page/modules/vegaPreview.ts",
     "if (lastObservedChartThemeJson !== undefined && next.themeJson === lastObservedChartThemeJson) return;",
     "if (lastObservedChartThemeJson !== undefined) return;",
     "a chart is not drawn again on a theme change"),
    ("DIAG-005 S2", "svg pictures are drawn inline", "src/core/render/svgPictures.ts",
     'setHast(node, "figure", { class: "myst-svg-figure", ...sourcePositionProperties(node, line) }, [root]);',
     'setHast(node, "figure", { class: "myst-svg-figure" }, [root]);',
     "an svg picture carries no source position"),
    ("DIAG-006 S3", "a scene that cannot be drawn", "src/page/modules/excalidrawPreview.ts",
     'if (elements.length === 0) throw new Error("The Excalidraw drawing is empty.");', "",
     "an empty scene is drawn instead of refused"),
    ("DIAG-007 S1", "diagram files are drawn as figures", "src/core/render/diagramFiles.ts",
     "      dependencies.add(read.candidate);\n", "",
     "a missing diagram file is no dependency of the render"),
    ("DIAG-007 S2", "the options of a diagram directive", "src/core/render/diagramFigures.ts",
     'const ALIGNMENTS = new Set(["left", "center", "right"]);', 'const ALIGNMENTS = new Set(["left", "center"]);',
     ":align: right is refused"),
    ("DIAG-007 S3", "a click on a diagram opens", "src/core/render/diagramFigures.ts",
     'const content = drawing.file\n', 'const content = drawing.file && kind.id === ""\n',
     "a diagram of a file is not inside a link to it"),
    ("DIAG-008 S2", "each draw.io diagram shows the page", "src/page/modules/drawioPreview.ts",
     'if (wanted === undefined || wanted === "") return pages[0]!;',
     'if (wanted === undefined || wanted === "" || pages.length > 0) return pages[0]!;',
     "the :page: option is ignored"),
    ("DIAG-008 S3", "a draw.io diagram that cannot be drawn", "src/page/modules/drawioPreview.ts",
     'throw new Error(`The draw.io file has no page "${wanted}". Its pages: ${pages.map((page) => page.name).join(", ")}.`);',
     "return pages[0]!;",
     "a page that does not exist draws the first one"),
]


def run(worktree: str, args: list[str], env: dict[str, str]) -> subprocess.CompletedProcess:
    return subprocess.run(args, cwd=worktree, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")


def main() -> None:
    worktree = sys.argv[1]
    first, last = int(sys.argv[2]), int(sys.argv[3])
    env = dict(os.environ, STUDIO_REQUIRE_CHROMIUM="1",
               STUDIO_PLANTUML_JAR=str(pathlib.Path(__file__).parent / "standin" / "plantuml.jar"))
    for name, pattern, file, old, new, what in BREAKS[first:last]:
        path = pathlib.Path(worktree) / file
        original = path.read_bytes()
        text = original.decode("utf-8")
        newline = "\r\n" if "\r\n" in text else "\n"
        old_text, new_text = old.replace("\n", newline), new.replace("\n", newline)
        if text.count(old_text) != 1:
            print(f"{name}: SEARCH FOUND {text.count(old_text)} TIMES", flush=True)
            continue
        try:
            path.write_bytes(text.replace(old_text, new_text).encode("utf-8"))
            for script in ("compile", "bundle"):
                built = run(worktree, ["fnm", "exec", "--", "npm", "run", script], env)
                if built.returncode != 0:
                    print(f"{name}: {script} failed\n{built.stdout[-1500:]}{built.stderr[-1500:]}", flush=True)
                    break
            else:
                walked = run(worktree, ["fnm", "exec", "--", "node", "--import", "./scripts/register-myst-patches.mjs",
                                        "--test", f"--test-name-pattern={pattern}", "out/test/walks/diagrams.test.js"], env)
                out = walked.stdout
                counts = " ".join(re.findall(r"(?:pass|fail|skipped) \d+", out))
                failure = out[out.find("failing tests:"):] if "failing tests:" in out else ""
                lines = [line.strip() for line in failure.splitlines()[3:14] if line.strip() and not line.strip().startswith("at ")]
                print(f"{name} [{what}] {file}: exit {walked.returncode}, {counts}\n    " + " / ".join(lines)[:600], flush=True)
        finally:
            path.write_bytes(original)


main()
