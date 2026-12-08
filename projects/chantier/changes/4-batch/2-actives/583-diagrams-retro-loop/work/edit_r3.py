"""Round 3: remove the crossings the Verifier and a wider measure found. Applied once.

Usage: python edit_r3.py <worktree>/docs
"""

import pathlib
import re
import sys

DOCS = pathlib.Path(sys.argv[1]).resolve()


def read(name: str) -> str:
    return (DOCS / name).read_bytes().decode("utf-8")


def write(name: str, text: str) -> None:
    (DOCS / name).write_bytes(text.encode("utf-8"))


def sub(text: str, old: str, new: str, count: int = 1) -> str:
    found = text.count(old)
    if found != count:
        raise SystemExit(f"{old!r}: found {found}, expected {count}")
    return text.replace(old, new)


def eol(text: str) -> str:
    return "\r\n" if "\r\n" in text else "\n"


# 1. cr-lifecycle: the PAUSE panel holds the close note under "your word"; what is below moves down.
def cr_lifecycle() -> None:
    down = 24
    svg = read("cr-lifecycle.svg")
    svg = sub(svg, 'viewBox="0 0 1720 1752" width="1720" height="1752"', 'viewBox="0 0 1720 1776" width="1720" height="1776"')
    svg = sub(svg, '<rect width="1720" height="1752"', '<rect width="1720" height="1776"')
    svg = sub(svg, 'width="1672" height="992"', f'width="1672" height="{992 + down}"')
    svg = sub(svg, 'y="1322" width="1632" height="104"', f'y="1322" width="1632" height="{104 + down}"')
    svg = sub(svg, 'y="1466" width="1632" height="142"', f'y="{1466 + down}" width="1632" height="142"')
    svg = sub(svg, '<text x="130" y="1488">RETRO LOOP</text>', f'<text x="130" y="{1488 + down}">RETRO LOOP</text>')
    for old, new in ((1408, 1415), (1422, 1429), (1436, 1443)):
        svg = sub(svg, f'<text x="1600" y="{old}"', f'<text x="1600" y="{new}"')
    # The release retro's line starts at the border of work/retro.md, not inside the box.
    svg = sub(svg, 'd="M1555,1086 H1618 V1536 H1574"', f'd="M1565,1086 H1618 V{1536 + down} H1574"')

    head, mark, tail = svg.partition("<!-- ============ RETRO LOOP ============ -->")
    if not mark:
        raise SystemExit("no retro loop section")
    tail = re.sub(r' y="(1[4-6]\d\d)"', lambda m: f' y="{int(m[1]) + down}"', tail)
    tail = sub(tail, ' y="1454.5"', f' y="{1454.5 + down}"')
    tail = sub(tail, ' y="1526.5"', f' y="{1526.5 + down}"')
    for old, new in (
        ("M600,1387 V1450 H1470 V1492", f"M600,1387 V{1450 + down} H1470 V{1492 + down}"),
        ("M1370,1536 H1334", f"M1370,{1536 + down} H1334"),
        ("M1100,1536 H1064", f"M1100,{1536 + down} H1064"),
        ("M850,1536 H814", f"M850,{1536 + down} H814"),
        ("M590,1536 H554", f"M590,{1536 + down} H554"),
        ("M390,1522 H30 V400 H74", f"M390,{1522 + down} H30 V400 H74"),
        ("M390,1566 H344", f"M390,{1566 + down} H344"),
    ):
        tail = sub(tail, f'd="{old}"', f'd="{new}"')
    write("cr-lifecycle.svg", head + mark + tail)


# 2. surface-server: "fetch" and "push" either side of the arrow, between the two borders.
def surface_server() -> None:
    svg = read("surface-server.svg")
    label = 'font-size="11.5" fill="#475569" text-anchor="middle"'
    svg = sub(
        svg,
        f'<text x="958" y="534" {label}>fetch · push</text>',
        f'<text x="967" y="534" {label}>fetch</text>{eol(svg)}  <text x="967" y="555" {label}>push</text>',
    )
    svg = sub(svg, f'<text x="958" y="199" {label}>events</text>', f'<text x="967" y="199" {label}>events</text>')
    write("surface-server.svg", svg)
    texts = read("surface-server-texts.md")
    write("surface-server-texts.md", sub(texts, "fetch · push", f"fetch{eol(texts)}push"))


# 3. cr-folder-lifecycle: the 6-trash line sat 0.7 px from its box's borders.
def cr_folder() -> None:
    svg = read("cr-folder-lifecycle.svg")
    box = re.findall(r'<rect x="40" y="1058" width="440"', svg)
    if len(box) != 1:
        raise SystemExit("no 6-trash box")
    svg = sub(svg, '<rect x="40" y="1058" width="440"', '<rect x="40" y="1058" width="460"')
    svg = sub(svg, '<text x="260" y="1082"', '<text x="270" y="1082"')
    svg = sub(svg, '<text x="260" y="1102"', '<text x="270" y="1102"')
    write("cr-folder-lifecycle.svg", svg)


# 4. cr-lifecycle-simple: say that a project point goes to the intake.
def simple() -> None:
    svg = read("cr-lifecycle-simple.svg")
    nl = eol(svg)
    old = '<text x="36" y="897" font-size="12.5" fill="#b91c1c">a chantier point: a GitHub issue,</text>'
    svg = sub(
        svg,
        old,
        f'<text x="36" y="870" font-size="12.5" font-weight="700" fill="#b91c1c">a project point → the intake</text>{nl}'
        '  <text x="36" y="897" font-size="12.5" fill="#b91c1c">a chantier point instead: a GitHub issue,</text>',
    )
    before = "go back to the intake (a point about chantier itself becomes a GitHub issue, posted on your yes)."
    after = (
        "go on: a project point to the intake, filed in 1-inbox/, while a point about chantier itself"
        " becomes a GitHub issue instead, posted on your yes."
    )
    svg = sub(svg, before, after)
    texts = read("cr-lifecycle-simple-texts.md")
    texts = sub(texts, before, after)
    texts = sub(
        texts,
        "a chantier point: a GitHub issue,",
        f"a project point → the intake{eol(texts)}a chantier point instead: a GitHub issue,",
    )
    write("cr-lifecycle-simple.svg", svg)
    write("cr-lifecycle-simple-texts.md", texts)


# 5. how-chantier-works: the retro critic's arrow leaves the steering session; the demo explorer's
# title leaves its box's border.
def how() -> None:
    svg = read("how-chantier-works.svg")
    nl = eol(svg)
    svg = sub(
        svg,
        '<line x1="915" y1="360" x2="915" y2="344" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow)"/>',
        '<path d="M710,420 H915 V344" stroke="#334155" stroke-width="1.6" fill="none" marker-end="url(#arrow)"/>'
        f'{nl}  <g font-size="12" fill="#475569" text-anchor="middle">'
        '<text x="812" y="413">the steering session</text><text x="812" y="436">(either mode)</text></g>',
    )
    svg = sub(svg, 'd="M690,228 V262 H718"', 'd="M690,228 V262 H712"')
    svg = sub(svg, '<rect x="722" y="236" width="126"', '<rect x="716" y="236" width="132"')
    head, mark, tail = svg.partition("<!-- Demo explorer")
    part, end, rest = tail.partition("<!-- Retro critic")
    part = sub(part, '<text x="730"', '<text x="724"', 6)
    svg = head + mark + part + end + rest
    before = "At a batch's pause the steering session starts a read-only retro critic"
    after = "At a batch's pause the steering session, in either mode, starts a read-only retro critic"
    svg = sub(svg, before, after)
    write("how-chantier-works.svg", svg)
    texts = read("how-chantier-works-texts.md")
    nl = eol(texts)
    texts = sub(texts, before, after)
    heading = "## Arrows Chief of Staff <-> Foreman mode"
    block = nl.join(
        ["## Arrow steering session -> Retro critic", "", "```md", "the steering session", "(either mode)", "```", "", ""]
    )
    write("how-chantier-works-texts.md", sub(texts, heading, block + heading))


# Old crossing: the Verifier step's "pushed head" filled its box from border to border.
def line() -> None:
    svg = read("cr-lifecycle-line.svg")
    match = re.search(r'( *)<text x="751.5" y="220"([^>]*)>pushed head</text>', svg)
    if not match:
        raise SystemExit("no pushed head")
    indent, rest = match[1], match[2]
    svg = svg.replace(
        match[0],
        f'{indent}<text x="751.5" y="220"{rest}>pushed</text>{eol(svg)}{indent}<text x="751.5" y="238"{rest}>head</text>',
    )
    write("cr-lifecycle-line.svg", svg)
    texts = read("cr-lifecycle-line-texts.md")
    nl = eol(texts)
    write("cr-lifecycle-line-texts.md", sub(texts, f"at the{nl}pushed head", f"at the{nl}pushed{nl}head"))


# Old crossing: the time gridlines ran behind labels; each line now stops around the label.
def release() -> None:
    gaps = {
        330: [(726, 779)],
        480: [(246, 265)],
        630: [(608, 645)],
        930: [(826, 846)],
        1080: [(227, 247), (826, 846)],
        1230: [(227, 265), (826, 846)],
        1380: [(287, 325), (876, 896), (924, 944)],
        1530: [(227, 247), (317, 337), (977, 997)],
    }
    svg = read("release-driver.svg")
    for x, holes in gaps.items():
        style = 'stroke="#cbd5e1" stroke-width="1" stroke-dasharray="2 5"'
        starts = [205] + [bottom for _, bottom in holes]
        ends = [top for top, _ in holes] + [1100]
        d = " ".join(f"M{x},{a} V{b}" for a, b in zip(starts, ends))
        svg = sub(
            svg,
            f'<line x1="{x}" y1="205" x2="{x}" y2="1100" {style}/>',
            f'<path d="{d}" fill="none" {style}/>',
        )
    write("release-driver.svg", svg)


for step in (cr_lifecycle, surface_server, cr_folder, simple, how, line, release):
    step()
    print(f"{step.__name__}: done")
