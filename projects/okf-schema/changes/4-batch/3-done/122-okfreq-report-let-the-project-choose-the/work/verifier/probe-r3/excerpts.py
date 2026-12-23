"""Excerpts against the real files, through the installed okfreq. Run: <venv python> -I excerpts.py."""

import html
import re
import shutil
import subprocess
import sys
from pathlib import Path

from ruamel.yaml import YAML

HERE = Path(__file__).resolve().parents[2] / "scratch" / "v3"
EXE = str(HERE / "v" / "Scripts" / "okfreq.exe")
C = HERE / "c"
IMPL = "@implements_req"
TEST = "@tests_req"
STRS = "StRS-default-001"


def ok(*args):
    r = subprocess.run([EXE, *map(str, args)], capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, (args, r.stdout, r.stderr)
    return r.stderr


BODY = """## Behaviour

### Normative behavior

The tool SHALL export the manifest.

### Scenario S1: Export a manifest

- GIVEN a shipment
- WHEN the clerk exports it
- THEN the manifest holds every parcel
"""


def rewrite(document, fields, body):
    yaml = YAML()
    _, front, _ = document.read_text(encoding="utf-8").split("---\n", 2)
    data = yaml.load(front)
    data.update(fields)
    with document.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write("---\n")
        yaml.dump(data, handle)
        handle.write("---\n" + body)


def rich(i):
    return (
        '"""Export the manifest."""\n'
        "\n"
        f"# {IMPL} {i}\n"
        "@cached\n"
        "def export_manifest(parcels, limit=250):\n"
        "    # keep the order of the parcels\n"
        "    class Row:\n"
        '        kind = "parcel"\n'
        "    return [Row for p in parcels if p and not p.lost][: limit + 3]\n"
        "\n"
        "TOTAL = 42\n"
        "END = None\n"
    )


FILES = {
    # name of the case: (file, content of the file given the ID)
    "colours": ("src/manifest.py", rich),
    "blank leading lines": ("src/blank.py", lambda i: f"\n\n\n\nX = 1\n# {IMPL} {i}\nY = 2\nZ = 3\n"),
    "marker on the first line": ("src/first.py", lambda i: f"# {IMPL} {i}\nA = 1\nB = 2\n"),
    "excerpt inside a long string": ("src/longstr.py", lambda i: (
        'BANNER = """\nline one of the text\nline two of the text\nline three def not code 12\n'
        f'# {IMPL} {i}\nstill inside the string\n"""\nAFTER = 7\n')),
    "unknown file type": ("src/notes.zzz", lambda i: f"alpha def 1\n# {IMPL} {i}\nbeta <b> 'x' 2\ngamma\n"),
    "source holding HTML": ("src/markup.py", lambda i: (
        f'# {IMPL} {i}\n# </code></pre><script>alert(1)</script>\n'
        'S = "<img src=x onerror=alert(2)> &amp; &lt;"\n'
        'T = 1 < 2 > 0 & 3\n')),
    "CRLF file with a BOM": ("src/crlf.py", lambda i: f"\ufeff\r\nq = 1\r\n# {IMPL} {i}\r\nr = 'z'\r\n"),
    "form feed in the file": ("src/feed.py", lambda i: f"a = 1\n\x0c\nb = 2\n# {IMPL} {i}\nc = 3\n"),
}

shutil.rmtree(C, ignore_errors=True)
C.mkdir()
subprocess.run(["git", "init", "-q", str(C)], check=True)
root = C / "requirements"
ok("init", root)
ok("new", "strs", "Export", "--path", root, "--project", "demo",
   "--description", "The team SHALL receive an export.", "--user-need", "Offline review.")
cases = {}
for number, (case, (name, content)) in enumerate(FILES.items(), start=1):
    ident = f"SwRS-default-{number:03d}"
    ok("new", "swrs", f"Export {number}", "--path", root, "--project", "demo",
       "--description", "When asked, the tool SHALL export.", "--derives-from", STRS)
    rewrite(next(root.rglob(ident + ".md")),
            {"scenarios": [{"id": "S1", "title": "Export a manifest"}]}, BODY)
    (C / "src").mkdir(exist_ok=True)
    (C / "tests").mkdir(exist_ok=True)
    (C / name).write_bytes(content(ident).encode("utf-8"))
    (C / "tests" / f"test_{number}.py").write_text(
        f'# {TEST} {ident}#S1\ndef test_export_{number}():\n    assert export() == "ok"  # 1\n',
        encoding="utf-8", newline="\n")
    cases[case] = (ident, name, number)
ok("lint", root)
CONFIG = root / "config.yml"
BASE = CONFIG.read_text(encoding="utf-8")
fails = []
PRE = re.compile(r'<pre class="req-code"([^>]*)><code>(.*?)</code></pre>', re.S)
LINE = re.compile(r'<span class="req-line( req-mark)?" data-line="(\d+)">(.*?)\n</span>'
                  r'(?=<span class="req-line|\Z)', re.S)
HEAD = re.compile(r'<p class="req-kind">In the (?:code|test)[^<]*<code>([^<]+):(\d+)</code></p>')

shutil.rmtree(C / "out", ignore_errors=True)
for case, (ident, name, number) in cases.items():
    CONFIG.write_text(f"{BASE}report_example: {ident}\n", encoding="utf-8", newline="\n")
    out = C / "out" / str(number)
    err = ok("generate-report", root, "--html-site", out / "s", "--html-chunks", out / "c")
    page = (out / "s" / "index.html").read_text(encoding="utf-8")
    card = page[page.index('<article class="req-example">'):]
    card = card[: card.index("</article>")]
    pres = PRE.findall(card)
    heads = HEAD.findall(card)
    good = "report_example" not in err and len(pres) == 2 and len(heads) == 2
    print(f"== {case}: {ident} {name}; excerpts {len(pres)}; headings {heads}")
    for (attrs, code), (file, marker), keyword in zip(pres, heads, (IMPL, TEST)):
        lines = (C / file).read_bytes().decode("utf-8-sig").replace("\r\n", "\n")
        lines = lines.removesuffix("\n").split("\n")
        marker = int(marker)
        rows = LINE.findall(code)
        numbers = [int(n) for _, n, _ in rows]
        marked = [int(n) for m, n, _ in rows if m]
        text = [html.unescape(re.sub(r"<[^>]+>", "", body)) for _, _, body in rows]
        expected = list(range(max(1, marker - 1), min(len(lines), marker + 6) + 1))
        real_marker = next(k for k, l in enumerate(lines, 1) if keyword in l and ident in l)
        checks = {
            "numbers": numbers == expected,
            "text equals file lines": text == [lines[n - 1] for n in numbers],
            "one marked line, the marker": marked == [real_marker] == [marker],
            "rebuilt length": len(rows) == code.count('class="req-line'),
            "no style or script": not re.search(r"style=|<script|<img|onerror=\"", code),
            "only req- classes": all(c.startswith("req-") for v in re.findall(r'class="([^"]+)"', code)
                                     for c in v.split()),
            "region and label": 'tabindex="0" role="region" aria-label="Marker in ' in attrs,
        }
        bad = [k for k, v in checks.items() if not v]
        good = good and not bad
        classes = sorted(set(re.findall(r'class="(req-(?:comment|keyword|string|number|name))"', code)))
        print(f"  {file}: marker {marker} of {len(lines)} lines; shown {numbers}; marked {marked}; "
              f"classes {classes}; failed checks {bad}")
        if file == name:
            for row in re.findall(r'<span class="req-line[^\n]*', code)[:8]:
                print("    |", row[:230])
    chunk = (out / "c" / "index.html").read_text(encoding="utf-8")
    same = PRE.findall(chunk) == pres
    print("  chunks excerpts identical to the site:", same)
    if not (good and same):
        fails.append(case)
    print("  RESULT", "PASS" if good and same else "FAIL")
CONFIG.write_text(f"{BASE}report_example: SwRS-default-001\n", encoding="utf-8", newline="\n")
ok("generate-report", root, "--html-site", C / "site", "--html-chunks", C / "chunks")
print("FAILS:", fails)
sys.exit(1 if fails else 0)
