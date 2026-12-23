"""Matrix 'setting x output', through the installed okfreq only. Run: <venv python> -I matrix.py."""

import re
import shutil
import subprocess
import sys
from pathlib import Path

from ruamel.yaml import YAML

HERE = Path(__file__).resolve().parents[2] / "scratch" / "v3"
EXE = str(HERE / "v" / "Scripts" / "okfreq.exe")
STAMP = re.compile(r"\d{4}-\d\d-\d\dT[\d:.+]+")
CARD = re.compile(
    r'<article class="req-example">\s*<p class="req-kind">(?:<a [^>]*>)?<code>([^<]+)'
)
IMPL = "@implements_req"
TEST = "@tests_req"
AUTO = "SwRS-default-001"
NAMED = "SwRS-default-002"
STRS = "StRS-default-001"
fails = []


def run(*args, cwd=None):
    r = subprocess.run([EXE, *map(str, args)], capture_output=True, text=True, cwd=cwd,
                       encoding="utf-8", errors="replace")
    return r.returncode, r.stdout, r.stderr


def ok(*args):
    code, out, err = run(*args)
    assert code == 0, (args, out, err)
    return out


def rewrite(doc, fields, body=None):
    yaml = YAML()
    text = doc.read_text(encoding="utf-8")
    _, front, rest = text.split("---\n", 2)
    data = yaml.load(front)
    data.update(fields)
    if data.get("scenarios") == []:
        del data["scenarios"]
    if data.get("annotation_exemption"):
        data["exemption_reason"] = "Checked by review only."
    if fields.get("req_lifecycle") == "deprecated" and "status" in data:
        data["status"] = "deprecated"
    with doc.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write("---\n")
        yaml.dump(data, handle)
        handle.write("---\n" + (rest if body is None else body))


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


BODY = """## Behaviour

### Normative behavior

The tool SHALL work.

### Scenario S1: Write it

- GIVEN a thing
- WHEN it runs
- THEN it works
"""
FLAT_BODY = "## Behaviour\n\n### Normative behavior\n\nThe tool SHALL work.\n"


def doc(root, ident):
    return next(root.rglob(ident + ".md"))


def behaviour(project, root, ident, code=True, test=True, scenario=True, **fields):
    if scenario:
        rewrite(doc(root, ident), {"scenarios": [{"id": "S1", "title": "Write it"}], **fields}, BODY)
    else:
        rewrite(doc(root, ident), {"scenarios": [], **fields}, FLAT_BODY)
    name = ident.lower().replace("-", "_")
    if code:
        write(project / "src" / (name + ".py"), f"# {IMPL} {ident}\ndef write():\n    return 1\n")
    if test:
        write(project / "tests" / ("test_" + name + ".py"),
              f"# {TEST} {ident}#S1\ndef test_write():\n    pass\n")


def new_project(folder, titles):
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(folder)], check=True)
    root = folder / "requirements"
    ok("init", root)
    ok("new", "strs", "Export", "--path", root, "--project", "demo",
       "--description", "The team SHALL receive an export.", "--user-need", "Offline review.")
    for title in titles:
        ok("new", "swrs", title, "--path", root, "--project", "demo",
           "--description", "When asked, the tool SHALL work.", "--derives-from", STRS)
    return root


# ---- the main project: two usable requirements and one per reason ----
P = HERE / "p"
root = new_project(P, ["Write", "Named", "Retired", "Flat", "Exempt", "Unwritten", "Untested",
                       "RetiredFlatExempt", "FlatExempt", "ExemptBare", "Bare"])
ids = {n: f"SwRS-default-{i:03d}" for i, n in enumerate(
    ["auto", "named", "retired", "flat", "exempt", "unwritten", "untested",
     "rfe", "fe", "eb", "bare"], start=1)}
behaviour(P, root, ids["auto"])
behaviour(P, root, ids["named"])
behaviour(P, root, ids["retired"], req_lifecycle="deprecated")
behaviour(P, root, ids["flat"], scenario=False)
behaviour(P, root, ids["exempt"], annotation_exemption=True)
behaviour(P, root, ids["unwritten"], code=False)
behaviour(P, root, ids["untested"], test=False)
behaviour(P, root, ids["rfe"], scenario=False, req_lifecycle="deprecated", annotation_exemption=True)
behaviour(P, root, ids["fe"], scenario=False, annotation_exemption=True)
behaviour(P, root, ids["eb"], code=False, test=False, annotation_exemption=True)
behaviour(P, root, ids["bare"], code=False, test=False)
rewrite(doc(root, STRS), {"scenarios": [{"id": "S1", "title": "Write it"}]})
write(P / "src" / "use_case.py", f"# {IMPL} {STRS}\n")
for title in ["NoScenario", "OldCase", "ExemptCase"]:
    ok("new", "strs", title, "--path", root, "--project", "demo",
       "--description", "The team SHALL receive an export.", "--user-need", "Offline review.")
rewrite(doc(root, "StRS-default-002"), {"scenarios": []})
rewrite(doc(root, "StRS-default-003"), {"scenarios": [], "req_lifecycle": "deprecated",
                                        "annotation_exemption": True})
rewrite(doc(root, "StRS-default-004"), {"scenarios": [], "annotation_exemption": True})
for n in range(1, 5):
    body = doc(root, f"StRS-default-{n:03d}").read_text(encoding="utf-8")
    assert "### Scenario" not in body, n
ok("lint", root)
CONFIG = root / "config.yml"
BASE = CONFIG.read_text(encoding="utf-8")


def set_entry(value):
    """value None: no entry; else the YAML text written after 'report_example:'."""
    text = BASE if value is None else f"{BASE}report_example: {value}\n"
    CONFIG.write_text(text, encoding="utf-8", newline="\n")


O = HERE / "o"
shutil.rmtree(O, ignore_errors=True)
O.mkdir()
counter = [0]


def generate(r, *outputs):
    counter[0] += 1
    base = O / str(counter[0])
    base.mkdir()
    targets = {"site": base / "s", "chunks": base / "c", "single": base / "1.html"}
    args = []
    for name in outputs:
        args += ["--html-" + name, targets[name]]
    code, out, err = run("generate-report", r, *args)
    seen = {}
    for name in outputs:
        page = targets[name] / "index.html" if name != "single" else targets[name]
        if not page.exists():
            seen[name] = ("MISSING", "")
            continue
        text = page.read_text(encoding="utf-8")
        found = CARD.search(text)
        seen[name] = (found.group(1) if found else ("card?" if 'class="req-example"' in text
                                                     else "no-card"), text)
    return code, out, err, seen


def cell(label, outputs, expect_card, expect_err, r=root):
    code, out, err, seen = generate(r, *outputs)
    cards = {n: c for n, (c, _) in seen.items()}
    want = {n: ("no-card" if n == "single" else expect_card) for n in outputs}
    good = code == 0 and cards == want and err == expect_err
    if not good:
        fails.append(label)
    print(f"{'PASS' if good else 'FAIL'} | {label} | --html-{' --html-'.join(outputs)} | exit {code} "
          f"| card {cards} | stderr {err!r}")
    return seen


def warning(shown, reason, instead=f"{AUTO} instead"):
    return f"okfreq: report_example {shown} cannot be shown: {reason}. The report shows {instead}.\n"


print("== not set")
set_entry(None)
for output in ("site", "chunks"):
    cell("not-set", [output], AUTO, "")
plain = cell("not-set", ["single"], AUTO, "")["single"][1]
print("single page bytes", len(plain), "req-example" in plain)

print("== usable, not the automatic choice:", NAMED)
set_entry(NAMED)
for output in ("site", "chunks"):
    cell("usable", [output], NAMED, "")
single = cell("usable", ["single"], NAMED, "")["single"][1]
same = STAMP.sub("", single) == STAMP.sub("", plain)
print("single page equals the not-set one (times removed):", same)
if not same:
    fails.append("single differs")
cell("usable, three together", ["single", "site", "chunks"], NAMED, "")

NOT_ID = "the value is not a requirement ID"
UNUSABLE = [
    ("not an ID: empty string", '""', '""', NOT_ID),
    ("not an ID: empty value", "", '""', NOT_ID),
    ("not an ID: list", f"[{AUTO}]", f'["{AUTO}"]', NOT_ID),
    ("not an ID: number", "12", "12", NOT_ID),
    ("no requirement", "SwRS-default-999", "SwRS-default-999", "no requirement has this ID"),
    ("retired", ids["retired"], ids["retired"], "it is retired"),
    ("no scenario", ids["flat"], ids["flat"], "it has no scenario"),
    ("exempt, with markers", ids["exempt"], ids["exempt"], "it is exempt from markers"),
    ("no code marker", ids["unwritten"], ids["unwritten"], "it has no code marker"),
    ("no test marker", ids["untested"], ids["untested"], "it has no test marker"),
    ("StRS, declared scenarios and a code marker", STRS, STRS, "it has no code marker"),
    ("StRS, no declared scenario", "StRS-default-002", "StRS-default-002", "it has no code marker"),
    ("StRS, retired", "StRS-default-003", "StRS-default-003", "it is retired"),
    ("StRS, exempt", "StRS-default-004", "StRS-default-004", "it is exempt from markers"),
    ("not text: map with date keys", "{2026-01-01: a}", "{...}", NOT_ID),
    ("not text: list holding itself", "&a [*a]", "[null]", NOT_ID),
    ("not text: map holding itself", "&a {k: *a}", '{"k": null}', NOT_ID),
    ("not text: number too long to write", "0x" + "f" * 5000, "...", NOT_ID),
    ("not text: map", "{a: 1}", '{"a": 1}', NOT_ID),
    ("not text: boolean", "true", "true", NOT_ID),
    # parse_yaml turns an unquoted date into ISO text, so it is an ID nobody has.
    ("unquoted date, loaded as text", "2026-01-01", "2026-01-01", "no requirement has this ID"),
    ("text on several lines", "|-\n  SwRS-default-002\n  x", '"SwRS-default-002\\nx"', NOT_ID),
    ("several: retired+flat+exempt", ids["rfe"], ids["rfe"], "it is retired"),
    ("several: flat+exempt", ids["fe"], ids["fe"], "it has no scenario"),
    ("several: exempt+no markers", ids["eb"], ids["eb"], "it is exempt from markers"),
    ("several: no code+no test", ids["bare"], ids["bare"], "it has no code marker"),
]
print("== unusable")
for label, value, shown, reason in UNUSABLE:
    set_entry(value)
    print(f"-- report_example: {value[:40]!r} ({label})")
    for output in ("site", "chunks"):
        cell(label, [output], AUTO, warning(shown, reason))
    page = cell(label, ["single"], AUTO, warning(shown, reason))["single"][1]
    if STAMP.sub("", page) != STAMP.sub("", plain):
        fails.append(label + " single differs")
        print("FAIL single page differs from the not-set one")
    seen = cell(label + ", three together", ["single", "site", "chunks"], AUTO, warning(shown, reason))

print("== unusable x no HTML output")
for label, value, _, _ in UNUSABLE:
    set_entry(value)
    for args in ([], ["--output-json", O / "r.json"], ["--output-summary-md", O / "r.md"],
                 ["--output-json", O / "r.json", "--output-summary-md", O / "r.md"]):
        code, out, err = run("generate-report", root, *args)
        good = code == 0 and err == "" and "report_example" not in out
        if not good:
            fails.append("no html " + label)
        print(f"{'PASS' if good else 'FAIL'} | no HTML | {label} | "
              f"{[a for a in args if str(a).startswith('--')]} | exit {code} | stderr {err!r}")

print("== lint and validate with and without the entry")
COMMANDS = [["lint"], ["lint", "--check"], ["lint", "--diff"], ["lint", "--prose"],
            ["lint", "--check-links"], ["validate"]]
set_entry(None)
reference = {tuple(c): run(*c, root) for c in COMMANDS}
for c, (code, out, err) in reference.items():
    print(f"without entry | {' '.join(c)} | exit {code} | stdout {len(out)} chars "
          f"{out.strip().splitlines()[-1:]} | stderr {len(err)} chars")
for label, value, _, _ in UNUSABLE:
    set_entry(value)
    differ = [" ".join(c) for c in COMMANDS if run(*c, root) != reference[tuple(c)]]
    if differ:
        fails.append("lint " + label)
    print(f"{'PASS' if not differ else 'FAIL'} | {label} | differing commands: {differ}")
set_entry(None)

# ---- a project with no automatic choice ----
print("== unusable, no automatic choice")
Q = HERE / "q"
qroot = new_project(Q, ["Untested"])
behaviour(Q, qroot, "SwRS-default-001", test=False)
ok("lint", qroot)
QCONFIG = qroot / "config.yml"
QBASE = QCONFIG.read_text(encoding="utf-8")
cell("no automatic, not set", ["site"], "no-card", "", r=qroot)
for value, shown, reason in [("SwRS-default-001", "SwRS-default-001", "it has no test marker"),
                             ("SwRS-default-999", "SwRS-default-999", "no requirement has this ID"),
                             ('""', '""', NOT_ID)]:
    QCONFIG.write_text(f"{QBASE}report_example: {value}\n", encoding="utf-8", newline="\n")
    for outputs in (["site"], ["chunks"], ["single", "site", "chunks"]):
        cell("no automatic " + value, outputs, "no-card",
             warning(shown, reason, "no example"), r=qroot)
QCONFIG.write_text(QBASE, encoding="utf-8", newline="\n")

print("== okfreq init keeps the entry")
set_entry(NAMED)
code, out, err = run("init", root, "--force")
kept = f"report_example: {NAMED}" in CONFIG.read_text(encoding="utf-8")
print("init --force exit", code, "entry kept:", kept)
shutil.rmtree(HERE / "p2", ignore_errors=True)
ok("init", HERE / "p2" / "requirements")
print("new project writes the entry:",
      "report_example" in (HERE / "p2" / "requirements" / "config.yml").read_text(encoding="utf-8"))
print("generate runs:", counter[0])
print("FAILS:", fails)
sys.exit(1 if fails else 0)
