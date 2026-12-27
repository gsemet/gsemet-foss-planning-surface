"""Writes the fixtures of the diagrams walks (CR-704): python -I make_fixtures.py <worktree>."""
import json
import pathlib
import sys

OUT = pathlib.Path(sys.argv[1]) / "test" / "integration" / "fixtures" / "acceptance" / "diagrams"


def write(name, text):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_bytes(text.encode("utf-8"))


def doc(*blocks):
    return "\n\n".join(blocks) + "\n"


def fence(info, *lines):
    return "\n".join(["```" + info, *lines, "```"])


def uml(*lines):
    return "@startuml\n" + "\n".join(lines) + "\n@enduml"


def scene(text):
    base = {"angle": 0, "strokeColor": "#1e1e1e", "fillStyle": "solid", "strokeWidth": 2,
            "strokeStyle": "solid", "roughness": 1, "opacity": 100, "groupIds": [], "frameId": None,
            "version": 1, "isDeleted": False, "boundElements": None, "updated": 1, "link": None,
            "locked": False}
    return json.dumps({"type": "excalidraw", "version": 2, "source": "tests", "elements": [
        {**base, "id": "box", "type": "rectangle", "x": 10, "y": 10, "width": 260, "height": 50,
         "backgroundColor": "#a5d8ff", "roundness": {"type": 3}, "seed": 1001, "versionNonce": 2001},
        {**base, "id": "words", "type": "text", "x": 20, "y": 80, "width": 220, "height": 30,
         "backgroundColor": "transparent", "roundness": None, "seed": 1002, "versionNonce": 2002,
         "text": text, "originalText": text, "fontSize": 24, "fontFamily": 5, "textAlign": "left",
         "verticalAlign": "top", "containerId": None, "lineHeight": 1.25, "autoResize": True},
    ], "appState": {"viewBackgroundColor": "#ffffff"}, "files": {}}, separators=(",", ":"))


def cell(ident, value, style, x, y, width=120, height=60):
    return (f'<mxCell id="{ident}" value="{value}" style="{style}" vertex="1" parent="1">'
            f'<mxGeometry x="{x}" y="{y}" width="{width}" height="{height}" as="geometry"/></mxCell>')


def model(*cells):
    return ('<mxGraphModel><root><mxCell id="0"/><mxCell id="1" parent="0"/>' + "".join(cells)
            + "</root></mxGraphModel>")


def mxfile(*pages):
    return ('<mxfile host="app.diagrams.net">'
            + "".join(f'<diagram name="{name}" id="{name}">{body}</diagram>' for name, body in pages)
            + "</mxfile>\n")


BOX = "rounded=0;whiteSpace=wrap;html=1;"
DECISION = "shape=mxgraph.flowchart.decision;whiteSpace=wrap;html=1;"
HOSTILE = "Hostile&lt;img src=x onerror=window.hostileRan=1&gt;&lt;script&gt;window.hostileRan=2&lt;/script&gt;"

# DIAG-001 S1: the reader adds the starter flowchart.
write("starter.md", doc("# A starter flowchart", "Add the diagram after this paragraph."))
# DIAG-001 S2
write("mermaid-invalid.md", doc("# A Mermaid diagram with a mistake", fence("mermaid", "flowchart TD", "  A[Start] --> ]["),
                               "The text after the diagram stays readable."))
# DIAG-002 S1
write("plantuml-builtin.md", doc(
    "# PlantUML, drawn by the built-in engine",
    fence("plantuml", uml("FenceAlice -> FenceBob: drawn from a fence")),
    fence("{plantuml}", uml("DirectiveAlice -> DirectiveBob: drawn from a directive")),
    "The text after the diagrams stays readable."))
# DIAG-002 S2: the walk writes huge.puml, of more than 1 MiB.
write("plantuml-refused.md", doc(
    "# PlantUML the built-in engine does not draw",
    fence("plantuml", uml("!include <C4/C4_Context>", 'Person(user, "User")')),
    fence("plantuml", uml("!include https://example.invalid/shared.puml", "Alice -> Bob: from a URL")),
    fence("{uml} huge.puml"),
    fence("plantuml", uml("Alice -> Bob: <:smile:>")),
    "The text after the diagrams stays readable."))
# DIAG-003 S1: three diagrams that no other walk draws.
write("plantuml-jar.md", doc(
    "# PlantUML, drawn by the built-in engine and then by the JAR",
    *[fence("plantuml", uml(f"Jar{word}Caller -> Jar{word}Callee: call {word}")) for word in ("One", "Two", "Three")],
    "The text after the diagrams stays readable."))
# DIAG-004 S1
write("plantuml-include.md", doc("# PlantUML with an included file",
                                fence("plantuml", uml("!include shared.puml", "Alice -> Carol: after the include"))))
write("shared.puml", "Alice -> Bob: text of the included file\n")
# DIAG-004 S2
write("plantuml-files.md", doc("# PlantUML files", fence("{uml} sequence.puml"), "![The classes](classes.puml)"))
write("sequence.puml", uml("Writer -> Reader: from the sequence file") + "\n")
write("classes.puml", uml("class ClassFromTheFile") + "\n")

# DIAG-005 S1
revenue = {"title": "Revenue by region",
           "data": {"values": [{"region": "North", "revenue": 28}, {"region": "South", "revenue": 55},
                               {"region": "East", "revenue": 43}]},
           "mark": "bar",
           "encoding": {"x": {"field": "region", "type": "nominal", "title": "Region"},
                        "y": {"field": "revenue", "type": "quantitative", "title": "Revenue"}}}
vega = {"$schema": "https://vega.github.io/schema/vega/v5.json", "width": 200, "height": 100,
        "title": "Parcels by depot",
        "data": [{"name": "table", "values": [{"depot": "West", "parcels": 7}, {"depot": "Centre", "parcels": 12}]}],
        "scales": [{"name": "x", "type": "band", "domain": {"data": "table", "field": "depot"}, "range": "width",
                    "padding": 0.1},
                   {"name": "y", "domain": {"data": "table", "field": "parcels"}, "range": "height", "zero": True}],
        "axes": [{"orient": "bottom", "scale": "x"}, {"orient": "left", "scale": "y"}],
        "marks": [{"type": "rect", "from": {"data": "table"}, "encode": {"enter": {
            "x": {"scale": "x", "field": "depot"}, "width": {"scale": "x", "band": 1},
            "y": {"scale": "y", "field": "parcels"}, "y2": {"scale": "y", "value": 0}}}}]}
from_csv = {"title": "Sales from a file", "data": {"url": "sales.csv"}, "mark": "bar",
            "encoding": {"x": {"field": "month", "type": "nominal"}, "y": {"field": "sales", "type": "quantitative"}}}
linked = {"title": "Bars by letter", "data": {"values": [{"letter": "A", "count": 3}, {"letter": "B", "count": 9}]},
          "mark": "bar",
          "encoding": {"x": {"field": "letter", "type": "nominal"}, "y": {"field": "count", "type": "quantitative"}}}
write("charts.md", doc(
    "# Live chart",
    "A Vega-Lite bar chart:",
    fence("vega-lite", json.dumps(revenue, indent=2)),
    fence("vega", json.dumps(vega)),
    fence("{vega-lite}", json.dumps(from_csv)),
    "![Bars by letter](letters.vl.json)"))
write("sales.csv", "month,sales\nJanuary,4\nFebruary,11\n")
write("letters.vl.json", json.dumps(linked) + "\n")

# DIAG-005 S2
HOSTILE_SVG = ('<script>window.hostileRan = true</script>',
               '<image href="https://example.invalid/pixel.png" width="10" height="10"/>')


def svg(label):
    return "\n".join([
        f'<svg viewBox="0 0 300 80" width="300" role="img" aria-label="{label}">',
        *HOSTILE_SVG,
        '<rect x="8" y="10" width="284" height="60" rx="8" fill="var(--surface)" stroke="var(--border)"/>',
        f'<text x="150" y="46" text-anchor="middle" fill="var(--text)">{label}</text>',
        "</svg>"])


write("svg.md", doc("# SVG pictures", fence("svg", svg("From a fence")), "Text between the two pictures.",
                    svg("From raw markup"), "End of the page."))

# DIAG-006 S1
write("excalidraw.md", doc(
    "# Excalidraw drawings", fence("excalidraw", scene("Write, then review")), fence("{excalidraw}", scene("Then merge")),
    "The text after the drawings stays readable."))
# DIAG-006 S2
write("excalidraw-file.md", doc("# A drawing in its own file", fence("{excalidraw} scene.excalidraw"),
                               "![The same drawing](scene.excalidraw)"))
write("scene.excalidraw", scene("Kept in a file") + "\n")
# DIAG-006 S3
write("excalidraw-broken.md", doc(
    "# Drawings that cannot be drawn",
    fence("excalidraw", '{"type": "excalidraw", "elements": [ {"id": }'),
    fence("excalidraw", '{"nodes": []}'),
    fence("excalidraw", '{"type":"excalidraw","version":2,"elements":[],"appState":{},"files":{}}'),
    fence("excalidraw", '{"type":"excalidraw","version":2,"elements":[null],"appState":{},"files":{}}'),
    "The text after the drawings stays readable."))
write("excalidraw-engine.md", doc("# A drawing", fence("excalidraw", scene("Write, then review"))))

# DIAG-007
write("diagram-files.md", doc(
    "# Diagrams kept in files", fence("{mermaid} flow.mmd"), "![The greeting](greeting.puml)",
    fence("{mermaid} later.mmd")))
write("flow.mmd", "flowchart LR\n  A[Client] --> B[Server]\n")
write("greeting.puml", uml("Host -> Guest: welcome") + "\n")
write("diagram-options.md", doc("# The options of a diagram file", fence("{mermaid} flow.mmd"),
                               fence("{drawio} pages.drawio"),
                               "The text that follows runs beside a floating figure. " * 6))
write("diagram-click.md", doc("# A diagram one can open", fence("{mermaid} flow.mmd"), "Text after the diagram."))

# DIAG-008
write("drawio.md", doc(
    "# draw.io diagrams",
    fence("drawio", model(cell("a", "FenceStart", BOX, 40, 40), cell("b", "Sure?", DECISION, 240, 30, 120, 80),
                          cell("h", HOSTILE, BOX, 440, 40))),
    fence("{drawio}", model(cell("a", "BodyBox", BOX, 40, 40))),
    fence("{drawio} box.drawio"),
    "![The box of a file](box.drawio)",
    "The text after the diagrams stays readable."))
write("box.drawio", mxfile(("Box", model(cell("a", "FileBox", BOX, 40, 40)))))
write("pages.drawio", mxfile(
    ("Overview", model(cell("a", "OverviewStart", BOX, 40, 40))),
    ("Flow", model(cell("s", "FlowBegin", BOX, 40, 40), cell("d", "FlowOk?", DECISION, 40, 140, 120, 80))),
    ("Network", model(cell("n", "NetworkNode", BOX, 40, 40)))))
write("drawio-pages.md", doc(
    "# Pages of a draw.io file", fence("{drawio} pages.drawio"),
    fence("{drawio} pages.drawio", ":page: Flow"), fence("{drawio} pages.drawio", ":page: 3")))
write("drawio-broken.md", doc(
    "# draw.io diagrams that cannot be drawn",
    fence("drawio", "not a diagram"),
    fence("{drawio} pages.drawio", ":page: Missing"),
    fence("drawio", model()),
    fence("{drawio} absent.drawio"),
    "The text after the diagrams stays readable."))
write("drawio-viewer.md", doc("# A diagram", fence("drawio", model(cell("a", "FenceStart", BOX, 40, 40)))))

print(f"{len(list(OUT.iterdir()))} files in {OUT}")
