"""Checks evidence/signal-investigation.md against the probe's stored results, the probe's scripts,
the engine, the requirement and the specification.

Usage, from the worktree root:  python -I -B <this file>
Each sentence, bullet or table row of the record that says "every", "all", "none", "only", "no",
"same", "each" and the like, or that gives a number, is pinned: `pin(text, ok)` fails if the record
does not hold the text word for word or if what the text states is not found (`ok`). `logic(text)`
pins a sentence that is a definition, a quote of the specification or an inference from other pinned
sentences: nothing but its wording is checked. At the end, a word or number of that list outside
every pinned text is a failure. It prints one line per failed check; the last line is
`failed checks N` (exit status 1 if N is not 0).
"""
import collections
import csv
import gzip
import hashlib
import html
import importlib.util
import json
import pathlib
import re
import subprocess
import sys
import xml.dom.minidom

here = pathlib.Path(__file__).resolve().parent
folder = here.parent.parent.parent
coder = folder / "work" / "coder"
out = coder / "out"


def read(path):
    return pathlib.Path(path).read_text(encoding="utf-8")


def load(name):
    return json.loads(read(out / name))


record = read(folder / "evidence" / "signal-investigation.md")
spec = read(folder / "03-change-spec.md")
bundle = pathlib.Path("node_modules/@plantuml/core/plantuml.js").read_bytes()
results = load("results.json")
cases = {c["id"]: c for c in results["cases"]}
renders = results["renders"]
themes = results["themes"]
pictures = {}
with gzip.open(out / "pictures.jsonl.gz", "rt", encoding="utf-8") as packed:
    for line in packed:
        entry = json.loads(line)
        pictures[entry["key"]] = entry["svg"]
rows = list(csv.DictReader(read(out / "candidates.tsv").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE))
analysis = load("analysis.json")
counts = load("counts.json")
repeat = load("repeat-and-export.json")
probe = read(coder / "probe" / "probe.ts")
run_sh = read(coder / "probe" / "run.sh")
run_log = read(coder / "run.log").splitlines()
explore = read(here / "explore.mjs")
requirement = read("requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-032.md").split("\n")
modes = ("light", "dark")
kinds = ["banner", "unsupported", "json", "yaml", "ebnf"]
failures = []
pins = collections.Counter()


def check(ok, what):
    if not ok:
        failures.append(what)
        print("FAIL", what)


def line(number):
    return requirement[number - 1]


def git(*arguments):
    done = subprocess.run(["git", *arguments], capture_output=True, text=True, encoding="utf-8")
    return done.returncode, done.stdout.strip()


# ---- The record flattened, and the pins ---------------------------------------------------------

def squeeze(text):
    return re.sub(r"\s+", " ", text)


flat = squeeze(re.sub(r"(?m)^[ \t]*> ?", "", re.sub(r"(?ms)^```.*?^```$", " ", record)))
covered = bytearray(len(flat))


def pin(text, ok, kind="checked"):
    text = squeeze(text).strip()
    at = flat.find(text)
    check(at >= 0, f"not in the record: {text}")
    check(bool(ok), f"not shown: {text}")
    while at >= 0:
        covered[at:at + len(text)] = b"\x01" * len(text)
        at = flat.find(text, at + 1)
    pins[kind] += 1


def logic(text):
    pin(text, True, "wording only")


# ---- Helpers over the results -------------------------------------------------------------------

def ids(pattern):
    """The ids a pattern with {a,b} and <kind> stands for."""
    brace = re.search(r"\{([^{}]*)\}", pattern)
    if brace:
        found = []
        for part in brace.group(1).replace(" ", "").split(","):
            found += ids(pattern[:brace.start()] + part + pattern[brace.end():])
        return found
    if "<kind>" in pattern:
        return [x for k in kinds for x in ids(pattern.replace("<kind>", k, 1))]
    return [pattern]


def lines_of(identifier):
    return cases[identifier]["lines"]


def source(identifier):
    return "\n".join(lines_of(identifier))


def svg(identifier, mode="light"):
    return pictures[f"{identifier}@{mode}"]


def state(identifier, wanted):
    return all(renders[f"{identifier}@{m}"]["state"] == wanted for m in modes)


def truth(identifier, wanted):
    return all(renders[f"{identifier}@{m}"]["truth"] == wanted for m in modes)


def group(identifier):
    return cases[identifier]["group"] if identifier in cases else None


def grouped(identifiers, wanted):
    return all(group(i) == wanted for i in identifiers)


def without_pi(text):
    return re.sub(r"<\?plantuml-src [^?]*\?>", "", text)


def marks(text):
    """The string without the instruction and without the text of <text>."""
    return re.sub(r"(<text\b[^>]*>)[^<]*(</text>)", r"\1\2", without_pi(text))


def pi_data(text):
    return re.search(r"<\?plantuml-src ?([^?]*)\?>", text).group(1).strip()


def texts(key):
    return [html.unescape(t) for t in re.findall(r"<text\b[^>]*>([^<]*)</text>", pictures[key])]


def squash(value):
    return re.sub(r"\s+", "", value)


def written(key):
    return squash("".join(texts(key)))


def tags(text):
    return re.findall(r"<[A-Za-z][^<>]*>", re.sub(r"<\?[^>]*\?>", "", text))


def attributes(tag):
    return {k: html.unescape(v) for k, v in re.findall(r'\s([\w:-]+)="([^"]*)"', tag)}


def root_of(text):
    return re.match(r"<svg\b[^>]*>", text).group(0)


def outside_text(text):
    """Everything but the instruction and the content of <text>: where injected markup would act."""
    return marks(text)


def row(kind, mark):
    return next((r for r in rows if r["kind"] == kind and r["mark"] == mark), None)


def verdict(kind, mark, wanted, witness=None):
    found = row(kind, mark)
    if found is None or found["verdict"] != f"fails {wanted}":
        return False
    column = {"R1": "R1 lacking failure", "R2": "R2 carrying drawing", "R3": "R3 carrying drawn source"}[wanted]
    return witness is None or found[column] == f"{witness}@light"


def failed_of(kind):
    return [i for i, c in cases.items() if c["group"] == "fail" and truth(i, f"error picture {kind}")]


fail_ids = [i for i, c in cases.items() if c["group"] == "fail"]
drawn_ids = [i for i, c in cases.items() if c["group"] == "drawn"]
r3_ids = [i for i, c in cases.items() if c["group"] == "r3"]
twin_ids = sorted(i for i, c in cases.items() if c["group"] == "twin")
include_ids = [i for i in cases if i.startswith("inc_")]
by_kind = {k: failed_of(k) for k in kinds}
has = {k: (lambda pattern, kind=k: [i for i in by_kind[kind] if any(re.search(pattern, svg(i, m)) for m in modes)])
       for k in kinds}

# ---- Facts that no single sentence holds ---------------------------------------------------------

check(set(pictures) == set(renders) == {f"{i}@{m}" for i in cases for m in modes}, "a case, render or picture is missing")
check(all(renders[k]["sha256"] == hashlib.sha256(v.encode("utf-8")).hexdigest() for k, v in pictures.items()),
      "pictures differ from the digests of results.json")
check(sum(len(v) for v in by_kind.values()) == len(fail_ids), "a failure without one of the five kinds")
for name in sorted({n for t in re.findall(r"`([^`]+)`", flat)
                    if t.startswith(("base_", "s1_", "s2_", "s3_", "s4_", "s5_", "s6_", "s7_", "s8_", "s9_", "r_", "r3_",
                                     "k14", "k15", "inc_", "valid_", "twin_", "chtfail_", "chtdrawn_", "fix_", "theme_"))
                    and "*" not in t
                    for n in ids(re.sub(r"@(light|dark)$", "", t))}):
    if "<" not in name:
        check(name in cases, f"case id named in the record: {name}")

# ---- Verdict ------------------------------------------------------------------------------------

all_fail = all(r["verdict"] in ("fails R1", "fails R2", "fails R3") for r in rows) and all(
    analysis[k]["survivorsR1R2AndImitations"] == [] for k in kinds)
twins_match = all(marks(svg(f"twin_{k}", m)) == marks(svg(f"base_{k}", m)) for k in kinds for m in modes)
twins_drawn = all(group(f"twin_{k}") == "twin" and state(f"twin_{k}", "rendered") for k in kinds)
bases_fail = all(truth(f"base_{k}", f"error picture {k}") for k in kinds)
empty_pi = sorted({k.rsplit("@", 1)[0] for k, v in pictures.items() if pi_data(v) == ""})
pi_taken = all(renders[k]["piSource"] == "taken from the source" for k, v in pictures.items() if pi_data(v) != "")
bases_pi = all(pi_data(svg(i, m)) and renders[f"{i}@{m}"]["piSource"] == "taken from the source"
               for k in kinds for i in (f"base_{k}", f"twin_{k}") for m in modes)

pin("## Verdict: none", all_fail)
pin("No candidate passes R2 to R6 with R1 holding for any of the specification's four kinds: banner, unsupported, "
    "JSON/YAML and EBNF. This record counts JSON and YAML apart, so it speaks of five.",
    all_fail and {r["kind"] for r in rows} == set(kinds))
pin("For each of the five, the SVG of one drawn diagram (a \"twin\") equals the SVG of a reference failure "
    "(`base_<kind>`), in the light and the dark mode, in everything outside the `plantuml-src` processing instruction "
    "and the text of `<text>`:", twins_match and twins_drawn and bases_fail)
logic("| kind | drawn twin | what differs from `base_<kind>` | elements | does a drawing of C-drawn carry every mark "
      "that all failures of the kind share? |")
for kind, label, how, start, example in (
        ("banner", "banner", " (mind map)", "@startmindmap", None),
        ("unsupported", "unsupported", " (boxless mind map node)", "@startmindmap", None),
        ("json", "JSON", " (creole)", "@startcreole", "k149_function_twice_json"),
        ("yaml", "YAML", " (creole)", "@startcreole", "k149_function_twice_yaml"),
        ("ebnf", "EBNF", " (creole)", "@startcreole", "chtdrawn_00")):
    only_pi = {without_pi(svg(f"twin_{kind}", m)) == without_pi(svg(f"base_{kind}", m)) for m in modes}
    differs = {True: "the instruction only", False: "the instruction and the text of `<text>`"}[only_pi == {True}]
    sizes = {(len(tags(svg(f"base_{kind}", m))), len(tags(svg(f"twin_{kind}", m)))) for m in modes}
    base_size, twin_size = next(iter(sizes))
    carriers = analysis[kind]["drawingsWithAllSharedMarks"]
    answer = "none does" if example is None else f"yes: `{example}`"
    pin(f"| {label} | `twin_{kind}`{how} | {differs} | {base_size} / {twin_size} | {answer} |",
        len(only_pi) == 1 and len(sizes) == 1 and lines_of(f"twin_{kind}")[0] == start and
        (kind != "unsupported" or any(l.strip().startswith("*_:") or "*_" in l for l in lines_of("twin_unsupported")))
        and (not carriers if example is None else any(c.startswith(example + "@") for c in carriers)
             and group(example) == "drawn"))
pin("The argument. A signal may not read the text of `<text>` (the specification), and may not decide from the content "
    "of the instruction, which, where it is not empty, is text taken from the source (R3, R6).",
    "Text a picture writes (`<text>` content) is never a candidate" in squeeze(spec) and pi_taken and bases_pi)
logic("A signal of a kind must hold on every failure of the kind (R1), so on `base_<kind>` (for JSON/YAML, on "
      "`base_json` and on `base_yaml`).")
pin("Whatever else it reads there, the twin has too, so it also holds on a drawn diagram, and fails R3.",
    twins_match and twins_drawn)
logic("This covers single marks, sets of marks and absences alike. \"signal\" and \"partial\" are both excluded.")
pin("The twins are not cases of C-drawn.", len(twin_ids) == 5 and not set(twin_ids) & set(drawn_ids))
logic("The last column of the table says what C-drawn alone does with the marks that all failures of a kind share (R2).")
pin(f"The mark-by-mark examination below agrees: of {len(rows)} kind and mark pairs, none is left unrefuted.", all_fail)

# ---- What was read ------------------------------------------------------------------------------

version = json.loads(read("node_modules/@plantuml/core/package.json"))["version"]
size = f"{len(bundle):,}".replace(",", " ")
pin(f"- Engine: `@plantuml/core` **{version}**, `node_modules/@plantuml/core/plantuml.js`, {size} bytes, sha256 "
    f"`{hashlib.sha256(bundle).hexdigest()}`.", version == "1.2026.9")
head, main_commit, merged = "e9223d00f41b53b715ccad61ad6372981fde107f", "011f0f5e", "860e9424"
added = git("diff", "--name-only", main_commit, head)[1].split("\n")
pin(f"- Commit of the worktree: **`{head}`**, the head that was read of CR-524's branch "
    "`chantier/batch-11/cr-524-correct-swrs-diag-032-after-cr-521-s-mer`: `011f0f5e` of `main` plus two files of "
    "`requirements/`.",
    git("rev-parse", "HEAD")[1] == head and git("merge-base", "--is-ancestor", main_commit, "origin/main")[0] == 0
    and git("merge-base", "--is-ancestor", main_commit, head)[0] == 0 and len(added) == 2
    and all(f.startswith("requirements/") for f in added))
# The pull request number was read with `gh pr view 559`, outside this script (no network here).
pin("During this CR, CR-524 (PR #559) merged as `860e9424` on `main`, with a tree identical to that of `e9223d00`.",
    git("merge-base", "--is-ancestor", merged, "origin/main")[0] == 0
    and git("rev-parse", merged + "^{tree}") == git("rev-parse", head + "^{tree}")
    and git("rev-parse", merged + "^{tree}")[0] == 0)
known = [n for n, text in enumerate(requirement, 1) if text.startswith("- Known issue:")]
pin("- DIAG-032's S8 rows and Known issues were read from this commit "
    "(`requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-032.md`, lines 120 to 150).",
    line(120).startswith("### Scenario S8") and line(137) == "### Known issues" and known[-1] == 150
    and git("diff", "--quiet", "HEAD", "--", "requirements")[0] == 0)

# ---- Run it again -------------------------------------------------------------------------------

files = re.search(r'files="([^"]+)"', run_sh).group(1).split()
pin("It type checks and bundles the probe into the git-ignored `out/cr525/`, runs it twice (`out/cr525/results`, "
    "`out/cr525/results-b`; each run draws the corpus twice), and compares eleven result files with each other and "
    "with `work/coder/out/`.",
    "for name in results results-b; do" in run_sh and "[[1, cases], [2, [...cases].reverse()]]" in probe
    and len(files) == 11 and git("check-ignore", "-q", "out/cr525")[0] == 0 and "tsc " in run_sh and "esbuild" in run_sh)
pin("- `type check of the probe: exit 0`;", "type check of the probe: exit 0" in run_log)
summary_line = (f"exit 0 (cases {len(cases)}; renders per run {len(renders)}; differ between runs "
                f"{len(repeat['differentBetweenRuns'])}; export pictures differing "
                f"{len(repeat['exportDifferentFromPreview'])}; mismatches "
                f"{len(read(out / 'mismatches.txt').split(chr(10))) - 1})")
pin(f"- two lines `probe into out/cr525/<folder>: {summary_line}`, with `results` and `results-b` as `<folder>`;",
    all(f"probe into out/cr525/{n}: {summary_line}" in run_log for n in ("results", "results-b")))
pin("- `both invocations: same <file>` and `against the record: same <file>` for "
    + ", ".join(f"`{f}`" for f in files) + ";",
    all(f"{a}: same {f}" in run_log for a in ("both invocations", "against the record") for f in files))
totals = [x for x in run_log if re.match(r"(banner|unsupported|json|yaml|ebnf)\tfails R[123]\t\d+$", x)]
logged = collections.Counter()
for x in totals:
    k, v, n = x.split("\t")
    logged[k, v] = int(n)
pin("- the candidate totals per kind and verdict, with no `NOT REFUTED` line;",
    logged == collections.Counter((r["kind"], r["verdict"]) for r in rows)
    and not any("NOT REFUTED" in x for x in run_log))
pin("- no line from `git status --porcelain`.",
    run_sh.rstrip().endswith("git status --porcelain") and all(
        re.match(r"(type check|probe into|both invocations: same|against the record: same|"
                 r"(banner|unsupported|json|yaml|ebnf)\tfails)|$", x) for x in run_log))
pin("More sources (format as in `work/coder/probe/extra-example.json`; `group` is `fail` or `drawn`, `kind` is one of "
    "`banner`, `unsupported`, `json`, `yaml`, `ebnf` for a failure):",
    {e["group"] for e in json.loads(read(coder / "probe" / "extra-example.json"))} == {"fail", "drawn"}
    and 'group: "fail" | "drawn"; kind?: Kind' in probe)
pin("With `--extra` there is no comparison with the record.", 'if [ "$#" -eq 0 ]; then\n  for file in $files' in run_sh)
logic("The `@start` kinds, and what each of their draws showed outside the SVG:")
logic("To check this record against `work/coder/out/`, the probe's scripts, the engine and the worktree (its pinned "
      "statements; last line `failed checks 0`):")
pin("| `probe/corpus.ts` | the sources of the corpus and their tags |", all("spec" in c for c in cases.values()))
pin("| `out/results.json` | each case (id, group, tags, source lines) and each render (page state, what the engine "
    "drew, SHA-256 of the SVG) |",
    all({"id", "group", "spec", "lines"} <= set(c) for c in cases.values())
    and all({"state", "truth", "sha256"} <= set(r) for r in renders.values()))
pin("| `out/candidates.tsv` | the candidate marks per kind, with the criterion each fails and a case |",
    all(r["verdict"].startswith("fails R") for r in rows))
pin(f"| `out/pictures.jsonl.gz` | the {len(pictures)} SVG strings of the first run, one JSON line per `<case>@<mode>` |",
    "first.get(key)" in probe and len(pictures) == len(renders))
differing_samples = ["r3_font_attribute.light", "theme_blueprint_fail_banner.light"]
sample_names = sorted([f"{p}_{k}.{m}.svg" for p in ("base", "twin") for k in kinds for m in modes]
                      + [f"{s}.run{n}.svg" for s in differing_samples for n in (1, 2)])
pin("| `out/svg/` | sample pictures: the references and twins, and both runs of two renders that differ between runs |",
    sorted(p.name for p in (out / "svg").iterdir()) == sample_names
    and all(s.replace(".", "@") in repeat["differentBetweenRuns"] for s in differing_samples))
logic("| `out/start-kinds.txt`, `out/start-kinds-outside.json` | the start kinds run: the answer to each source; what "
      "each draw showed outside the SVG |")

# ---- Method -------------------------------------------------------------------------------------

diagram = read("src/page/modules/plantumlDiagram.ts")
pin("It reads each SVG from the `data:` URL of the figure's image, which the page builds from the string the engine "
    "passed to `onSuccess`, whatever the page's state.",
    'querySelector("img.myst-plantuml-image")' in probe and "data:image/svg+xml" in diagram
    and "showImage(diagram, result.svg, source);" in diagram and "onSuccess: (svg: string) => void" in diagram
    and 'isEngineErrorPicture(svg, source) ? "error" : "rendered"' in diagram
    and {renders[k]["state"] for k in renders} == {"error", "rendered"} and set(pictures) == set(renders))
pin("- Each source runs in the light and the dark mode.", set(renders) == {f"{i}@{m}" for i in cases for m in modes})
pin("In each invocation the corpus is drawn twice, the second time with the cases and the modes in reverse order (the "
    f"{len(include_ids)} include cases keep their order).",
    "[[1, cases], [2, [...cases].reverse()]]" in probe and "[...MODES].reverse()" in probe
    and "await drawIncludes(mode, run, asked);" in probe)
pin("For each batch the HTML export is built and its SVGs compared with the preview's; the include cases are not.",
    repeat["exportPictures"] == (len(cases) - len(include_ids)) * 4
    and "buildHtmlExport" not in probe.split("async function drawIncludes")[1].split("// ---- Features")[0])
prefixes = set(re.findall(r"features\.add\([`\"]([a-zA-Z0-9-]+)", probe))
prefixes |= {"defs"} if 'features.add(element.children.length === 0 ? "defs:empty"' in probe else set()
pin("- The SVGs of the first run are parsed.", "[...first.values()].map((render) => render.svg)" in probe
    and repeat["unparsableSvg"] == [])
pin("childless elements; first and last child; runs of two and three children; child and element counts; group depth.",
    {"comment", "comment-in", "pi", "pi-in", "cdata-in", "textin", "el", "tree", "attrset", "attr", "val", "anyattr",
     "anyval", "root", "style", "root-style", "defs", "childless", "first", "last", "bigram", "seq3", "childcount",
     "count", "gdepth"} <= prefixes)
pin("- Not read as marks: the text of `<text>` (the specification) and the content of the `plantuml-src` instruction "
    "(see R6).",
    {r["mark"] for r in rows if "plantuml-src" in r["mark"]} == {"pi:plantuml-src", "pi-in:g>plantuml-src"}
    and not any(r["mark"].startswith(("textin:text", "val:text>")) for r in rows))
pin("Attribute order and other details of how the string is written are not marks of their own; the twins of the "
    "verdict are compared as whole strings.", ".map((attribute) => attribute.name).sort()" in probe and twins_match)
consistent = True
for r in rows:
    first_failed = next((n for n, column in (("R1", "R1 lacking failure"), ("R2", "R2 carrying drawing"),
                                             ("R3", "R3 carrying drawn source")) if r[column] != "pass"), None)
    r1, r2, r3 = (r[c].split("@")[0] for c in ("R1 lacking failure", "R2 carrying drawing", "R3 carrying drawn source"))
    pools = {"R1": (r1, set(by_kind[r["kind"]])), "R2": (r2, set(drawn_ids)), "R3": (r3, set(twin_ids + r3_ids))}
    consistent &= r["verdict"] == f"fails {first_failed}" and all(w == "pass" or w in p for w, p in pools.values())
pin("- A candidate of a kind is a mark that some failure of the kind carries. It fails R1 if a failure of the kind "
    "lacks it, R2 if a drawing of C-drawn carries it, R3 if a twin or an R3 source carries it.",
    consistent and "const candidates = [...failureUnion]" in probe)
repository = [i for i in fail_ids if i.startswith(("fix_", "chtfail_"))]
pin("- The words a picture writes are used to check that each case of C-fail and C-drawn drew what its set expects (an "
    "error picture, or a drawing; the drawing of a source that writes the JSON, YAML or EBNF message may hold that "
    f"message), and to give their kind to the {len(repository)} failures taken from the repository.",
    "entry.kind ?? shown[0]" in probe and '|| !entry.writes' in probe
    and not any(cases[i].get("kind") for i in repository)
    and all(cases[i].get("kind") for i in fail_ids if i not in repository))

# ---- Corpus -------------------------------------------------------------------------------------

per_mode = {m: collections.Counter((cases[k.rsplit("@", 1)[0]]["group"], v["truth"])
                                   for k, v in renders.items() if k.endswith("@" + m)) for m in modes}
pin(f"{len(cases)} cases, {len(renders)} renders per run.", len(renders) == 2 * len(cases))
pin("Counts are per mode; light and dark have the same counts.", per_mode["light"] == per_mode["dark"])
numbers = [len(by_kind[k]) for k in kinds]
pin(f"| C-fail | **{len(fail_ids)}**: banner {numbers[0]}, unsupported {numbers[1]}, JSON {numbers[2]}, YAML "
    f"{numbers[3]}, EBNF {numbers[4]} |", sum(numbers) == len(fail_ids))
words = collections.Counter()
for i in drawn_ids:
    start = next((re.search(r"@start([A-Za-z0-9]*)", l) for l in lines_of(i) if "@start" in l), None)
    words[start.group(1) if start else "?"] += 1
explains = {w for w in words if w.startswith("explain")}
singles = ["chart", "gantt", "nwdiag", "packetdiag", "project", "regex"]
listed = {"uml", "uml5", "ebnf", "ebnf2", "json", "json5", "yaml", "salt", "salt5", "creole", "mindmap", "wbs",
          "yamlx", *singles, *explains}
pin(f"| C-drawn | **{len(drawn_ids)}**, by start word: uml {words['uml'] + words['uml5']} ({words['uml5']} of them "
    f"`uml5`), ebnf {words['ebnf'] + words['ebnf2']} ({words['ebnf2']} `ebnf2`), json "
    f"{words['json'] + words['json5']} ({words['json5']} `json5`), yaml {words['yaml']}, salt "
    f"{words['salt'] + words['salt5']} ({words['salt5']} `salt5`), creole {words['creole']}, mindmap "
    f"{words['mindmap']}, wbs {words['wbs']}, yamlx {words['yamlx']}; {', '.join(singles)} 1 each; {len(explains)} "
    "`explain<word>` forms 1 each |",
    set(words) == listed and all(words[w] == 1 for w in singles + sorted(explains)))
pin(f"| twins | {len(twin_ids)} |", True)
pin(f"| R3 sources | {len(r3_ids)}, one of them the control of the pragma case |",
    "r3_pragma_interactive_control" in r3_ids)
pin(f"JSON and YAML together are one kind of the specification (JSON/YAML: {numbers[2] + numbers[3]} failed cases per "
    "mode).", "**JSON/YAML**" in spec)
pin("In both modes of the first run, each case of C-fail was answered with an error picture of its kind, and each case "
    "of C-drawn with a drawing.",
    all(truth(i, f"error picture {cases[i]['kind']}") for i in fail_ids if cases[i].get("kind"))
    and all(truth(i, "drawing") for i in drawn_ids))
fixture = json.loads(read("test/page/modules/plantuml-fixtures/syntax-error-pictures.json"))
fixed = [f"fix_{n:02d}" for n in range(len(fixture))]
fix_groups = collections.Counter(group(i) for i in fixed)
pin("The fixture `test/page/modules/plantuml-fixtures/syntax-error-pictures.json`: "
    f"{len(fixture)} entries (`fix_00` to `fix_{len(fixture) - 1}`; {fix_groups['fail']} failed, "
    f"{fix_groups['drawn']} drawn).",
    sum(1 for i in cases if i.startswith("fix_")) == len(fixture) and all(
        source(i) == "\n".join(re.split(r"\r\n|\r|\n", e["source"])) and
        group(i) == ("drawn" if e["state"] == "rendered" else "fail") for i, e in zip(fixed, fixture)))
cht_fail = sorted(i for i in cases if i.startswith("chtfail_"))
cht_drawn = sorted(i for i in cases if i.startswith("chtdrawn_"))
pin(f"`test/page/plantumlErrorPicture.test.ts`: {len(cht_fail)} failed (`chtfail_00` to `{cht_fail[-1]}`) and "
    f"{len(cht_drawn)} drawn (`chtdrawn_00` to `{cht_drawn[-1]}`).",
    cht_fail == [f"chtfail_{n:02d}" for n in range(len(cht_fail))]
    and cht_drawn == [f"chtdrawn_{n:02d}" for n in range(len(cht_drawn))]
    and grouped(cht_fail, "fail") and grouped(cht_drawn, "drawn") and "chromiumTestCases(ROOT)" in probe)

# ---- Themes -------------------------------------------------------------------------------------

engine_themes = read("node_modules/@plantuml/core/themes.js")
named_themes = [t.strip() for t in re.search(r"The \d+ bundled themes: (.*?)\.", flat).group(1).split(",")]
pin(f"The {len(themes)} bundled themes: " + ", ".join(named_themes) + ".",
    [t.strip("`") for t in named_themes] == themes and "PLANTUML_THEMES" in probe
    and all(t in engine_themes for t in themes))
others = [t for t in themes if t != "_none_"]
row_of = {}
for t in themes:
    row_of[t] = tuple(counts.get(f"THEME-{t} {k} failed", {}).get("light", 0) for k in kinds) + (
        counts[f"THEME-{t} drawn"]["light"],)
    check(all(counts.get(f"THEME-{t} {k} failed", {}).get("light") == counts.get(f"THEME-{t} {k} failed", {}).get("dark")
              for k in kinds) and counts[f"THEME-{t} drawn"]["light"] == counts[f"THEME-{t} drawn"]["dark"],
          f"theme {t}: modes differ")
shape = [f"theme_{{t}}_drawn_{n}" for n in ("uml", "json", "yaml", "ebnf")] + ["theme_{t}_empty"] + [
    f"theme_{{t}}_writes_{k}" for k in kinds]
pin(f"| each of {len(others)} themes | " + " | ".join(str(n) for n in row_of[others[0]][:5])
    + f" | {row_of[others[0]][5]} (`@startuml`, JSON, YAML, EBNF, empty `@startuml`, five that write a message) |",
    len({row_of[t] for t in others}) == 1 and all(grouped([p.format(t=t) for p in shape], "drawn") for t in others))
pin(f"| `_none_` | {row_of['_none_'][0]} (with the empty `@startuml`) | " +
    " | ".join(str(n) for n in row_of["_none_"][1:5]) + f" | {row_of['_none_'][5]} |",
    group("theme__none__empty") == "fail" and truth("theme__none__empty", "error picture banner"))
messages = {"banner": "[From textarea (line 3) ]",
            "unsupported": "Diagram not supported by this release of PlantUML Sorry, but the following directive",
            "json": "Your data does not sound like JSON data", "yaml": "Your data does not sound like YAML data",
            "ebnf": "Syntax error!"}
signs = {"banner": r"\[From[^\[\]]*\(line\d+\)\]", "unsupported": "DiagramnotsupportedbythisreleaseofPlantUML",
         "json": "YourdatadoesnotsoundlikeJSONdata", "yaml": "YourdatadoesnotsoundlikeYAMLdata",
         "ebnf": "Syntaxerror!"}
theme_ids = {f"theme_{t}_{s}" for t in themes for s in
             [f"fail_{k}" for k in kinds] + ["inside_unsupported", "empty"] +
             [f"drawn_{n}" for n in ("uml", "json", "yaml", "ebnf")] + [f"writes_{k}" for k in kinds]}
pin("Ids: `theme_<theme>_fail_<kind>`, `theme_<theme>_inside_unsupported`, `theme_<theme>_drawn_{uml,json,yaml,ebnf}` "
    "(they write no message), `theme_<theme>_writes_<kind>` (they write the message of the kind), "
    "`theme_<theme>_empty`.",
    {i for i in cases if i.startswith("theme_")} == theme_ids
    and not any(re.search(s, squash(source(f"theme_{t}_drawn_{n}"))) for t in themes for s in signs.values()
                for n in ("uml", "json", "yaml", "ebnf"))
    and all(messages[k] in source(f"theme_{t}_writes_{k}") for t in themes for k in kinds))


def themed_after_start(t, k):
    got = lines_of(f"theme_{t}_fail_{k}")
    if k == "unsupported":
        return got[0] == f"!theme {t}" and got[1] == "@startmath"
    return got[0].startswith("@start") and got[1] == f"!theme {t}"


pin("- `theme_<theme>_fail_<kind>` puts `!theme <theme>` after the `@start` line for banner, JSON, YAML and EBNF, and "
    "before `@startmath` for unsupported.", all(themed_after_start(t, k) for t in themes for k in kinds))
pin("`theme_<theme>_inside_unsupported` puts it after `@startmath`.",
    all(lines_of(f"theme_{t}_inside_unsupported")[:2] == ["@startmath", f"!theme {t}"] for t in themes))
themed_unsupported = sorted(i for i in by_kind["unsupported"] if "!theme" in source(i))
rest = ["chtfail_32", "fix_50"] + ids("s8_unsupported_{before_theme,blueprint,sketchy_shapes,title_header_legend_blueprint}")
pin(f"- The {len(themed_unsupported)} unsupported failures of the corpus whose source holds `!theme` (those two forms, "
    "`chtfail_32`, `fix_50`, `s8_unsupported_{before_theme,blueprint,sketchy_shapes,title_header_legend_blueprint}`) "
    "each give, in both modes, the SVG of `base_unsupported` of the same mode but for the `plantuml-src` instruction.",
    themed_unsupported == sorted(rest + [f"theme_{t}_{s}" for t in themes
                                         for s in ("fail_unsupported", "inside_unsupported")])
    and all(without_pi(svg(i, m)) == without_pi(svg("base_unsupported", m)) for i in themed_unsupported for m in modes))
unsupported_anywhere = [k for k, v in pictures.items() if "Diagram not supported by this release" in " ".join(texts(k))
                        and group(k.rsplit("@", 1)[0]) == "fail" and "!theme" in source(k.rsplit("@", 1)[0])]
pin("No unsupported source tried shows a theme acting on that picture.",
    len(unsupported_anywhere) == 2 * len(themed_unsupported))
differ = {k: {m: [t for t in themes if marks(svg(f"theme_{t}_fail_{k}", m)) != marks(svg(f"base_{k}", m))]
              for m in modes} for k in kinds}
same_both = all(differ[k]["light"] == differ[k]["dark"] for k in kinds)
not_ebnf = [t for t in themes if t not in differ["ebnf"]["light"]]
pin("- For the other kinds, `theme_<theme>_fail_<kind>` differs from `base_<kind>` outside the instruction and the text "
    f"of `<text>`, in each mode, under {len(differ['banner']['light'])} themes for banner (all but `_none_`), "
    f"{len(differ['json']['light'])} for JSON and {len(differ['yaml']['light'])} for YAML "
    f"({', '.join(differ['json']['light'])}), and {len(differ['ebnf']['light'])} for EBNF (all but "
    f"{', '.join('`_none_`' if t == '_none_' else t for t in not_ebnf)}).",
    same_both and differ["banner"]["light"] == others and differ["json"] == differ["yaml"])
pin("R1 is computed over the C-fail cases of a kind, the themed ones among them.",
    all(analysis[k]["failures"] == 2 * len(by_kind[k]) and f"theme_blueprint_fail_{k}" in by_kind[k] for k in kinds))

# ---- S8 rows ------------------------------------------------------------------------------------

signature = {123: "banner drawn plain or by hand", 124: "Diagram not supported", 125: "does not parse",
             126: "EBNF grammar", 127: "the start line read as the engine reads it", 128: "trims it off",
             129: ".puml file", 130: "more than its message", 131: "also writes its message",
             132: "a drawn diagram that writes", 133: "of another kind", 134: "suffixed start word", 135: "include"}
section = record.split("### S8 rows of DIAG-032")[1].split("Row 132 names places")[0]
table = [x for x in section.split("\n") if re.match(r"\| 1\d\d,", x)]
check(sorted({int(x[2:5]) for x in table}) == list(range(123, 136)), "S8 rows 123 to 135 in the table")
state_wrong = []
places = ("json_value yaml_value title json_title note message salt creole mindmap_root wbs_root mainframe header "
          "footer legend caption comment terminal special ebnf_comment").split()
for text in table:
    number = int(text[2:5])
    cells = text.split("|")[2]
    row_ids = []
    for token in re.findall(r"`([^`]+)`", cells):
        if (re.match(r"(base_|s\d_|r_|fix_|theme_|inc_|k14)", token) is None or "*" in token or "<theme>" in token
                or "<place>" in token):
            continue
        row_ids += ids(token)
    if "s5_char_U0001" in cells:
        row_ids += [f"s5_char_U{n:04X}" for n in range(1, 33) if f"s5_char_U{n:04X}" in cases]
    if "<theme>" in cells:
        row_ids += [i for i in theme_ids if re.search("_fail_|_inside_" if number == 130 else "_writes_", i)]
    if "r_<place>_<kind>" in cells:
        named = cells.split("`r_<place>_<kind>` for ")[1].split(";")[0].replace(" ", "").split(",")
        check(named == places, "the places of row 132")
        row_ids += [f"r_{p}_{k}" for p in named for k in kinds]
    row_ids = sorted(set(row_ids))
    tag = f"S8-{number - 122}"
    tagged = [i for i in row_ids if i in cases and not any(s == tag or s.startswith(tag + "-")
                                                          for s in cases[i]["spec"])]
    untagged = [i for i in tagged if not (i.startswith(("base_", "theme_", "fix_", "s9_")) and number != 133)]
    for i in row_ids:
        if i not in cases:
            continue
        if number == 128:
            wanted = "rendered" if i.endswith("_valid") else "error"
        elif number in (132, 133, 134) or i == "s9_unsupported_title" or i.endswith("_changed"):
            wanted = "rendered"
        else:
            wanted = "error"
        if not state(i, wanted):
            state_wrong.append((number, i))
    pin(text, signature[number] in line(number) and row_ids and all(i in cases for i in row_ids) and not untagged)
    if untagged:
        print("  untagged", number, untagged[:10])
logic("| S8 row (file line) | case ids |")
logic("`<kind>` is each of banner, unsupported, json, yaml, ebnf.")
pin("In both modes, the cases of this table get the page state their row gives, except `s9_unsupported_title` (see its "
    "row).", not state_wrong and state("s9_unsupported_title", "rendered"))
if state_wrong:
    print("  states", state_wrong[:20])
check("s5_char_U000A" not in cases and "s5_char_U000D" not in cases
      and sum(1 for i in cases if re.match(r"s5_char_U00[01]|s5_char_U0020", i)) == 30, "s5 characters U+0001 to U+0020")
check(grouped(ids("s6_{U2003,U3000,UFEFF,U202F}_{json_valid,uml_valid}"), "drawn")
      and grouped(ids("s6_{U2003,U3000,UFEFF,U202F}_{json,yaml,ebnf,json_spaces}"), "fail"), "s6 groups")
check(all(without_pi(svg("s9_unsupported_title", m)) == without_pi(svg("base_unsupported", m)) for m in modes)
      and "title" in source("s9_unsupported_title") and group("s9_unsupported_title") == "fail",
      "s9_unsupported_title picture")
pin("Row 132 names places, and styles or themes. The corpus does not cross each place with each of them:",
    {i for i in cases if i.startswith(("r_hand_", "r_style_"))}
    == {f"r_hand_{n}_{k}" for n in ("sketchy_outline", "option_handwritten", "skinparam_handwritten") for k in kinds}
    | {f"r_hand_ebnf_{n}_{k}" for n in ("sketchy_outline", "option_handwritten", "skinparam_handwritten") for k in kinds}
    | {f"r_style_{k}" for k in kinds} | {f"r_style_ebnf_{k}" for k in kinds}
    and {i for i in cases if i.startswith("theme_") and "_writes_" in i} == {f"theme_{t}_writes_{k}" for t in themes
                                                                           for k in kinds})
pin("- the `r_<place>_<kind>` cases set no style and no theme;",
    all(not re.search(r"<style>|!theme|skinparam|!option", source(f"r_{p}_{k}")) for p in places for k in kinds))
hand = {"sketchy_outline": "!theme sketchy-outline", "option_handwritten": "!option handwritten true",
        "skinparam_handwritten": "skinparam handwritten true"}


def in_title(i, k):
    got = lines_of(i)
    return got[0] == "@startuml" and f"title {messages[k]}" in got and any(l.startswith("class ") for l in got)


def in_comment(i, k):
    return lines_of(i)[0] == "@startebnf" and f"(* {messages[k]} *)" in lines_of(i)


pin("- by hand (`r_hand_*`: `!theme sketchy-outline`, `!option handwritten true`, `skinparam handwritten true`) and "
    "under a `<style>` block (`r_style_*`), each message is written in a class diagram title and in an EBNF comment; "
    "`fix_15` and `fix_16` write \"Syntax error!\" in an EBNF comment and title under a `<style>` block;",
    all(setting in lines_of(i) and test(i, k) for name, setting in hand.items() for k in kinds
        for i, test in ((f"r_hand_{name}_{k}", in_title), (f"r_hand_ebnf_{name}_{k}", in_comment)))
    and all("<style>" in lines_of(i) and test(i, k) for k in kinds
            for i, test in ((f"r_style_{k}", in_title), (f"r_style_ebnf_{k}", in_comment)))
    and all("<style>" in source(i) and t in lines_of(i) for i, t in
            (("fix_15", "(* Syntax error! *)"), ("fix_16", "title Syntax error!"))))
placed = all(in_title(f"theme_{t}_writes_{k}", k) for t in themes for k in ("banner", "unsupported")) and all(
    lines_of(f"theme_{t}_writes_{k}")[0] == f"@start{k}" and any(
        re.search(r":\s*\"?" + re.escape(messages[k]), l) for l in lines_of(f"theme_{t}_writes_{k}"))
    for t in themes for k in ("json", "yaml")) and all(
    f'a = "{messages["ebnf"]}" ;' in lines_of(f"theme_{t}_writes_ebnf") for t in themes)
pin(f"- under each of the {len(themes)} bundled themes (`theme_<theme>_writes_<kind>`), each message is written in one "
    "place: the banner and unsupported messages in a class diagram title, the JSON and YAML messages in a value, "
    "\"Syntax error!\" in a terminal.",
    placed and all(source(f"theme_{t}_writes_{k}").count(messages[k]) == 1 for t in themes for k in kinds))
writers = [(f"r_style_{k}", k) for k in kinds] + [(f"r_style_ebnf_{k}", k) for k in kinds] + [
    (f"theme_{t}_writes_{k}", k) for t in themes for k in kinds]
pin("Each `r_style_*` and `theme_<theme>_writes_<kind>` render is a drawing that writes its message once, with the page "
    "state `rendered`.",
    all(state(i, "rendered") and truth(i, "drawing") and all(
        written(f"{i}@{m}").count(squash(messages[k])) == 1 for m in modes) for i, k in writers))

# ---- Known issues on the word count -------------------------------------------------------------

logic("Failures said to count as drawn (C-fail), line 148:")
forms = {
    "a: legend, header, footer of JSON or YAML": ("k148a_{json,yaml}_{legend,header,footer}", "legend, header or footer"),
    "b: title or legend of an unsupported kind": ("s9_unsupported_title`, `k148b_unsupported_legend", "title or a legend"),
    "d: the data or rule that fails": ("k148d_<kind>", "data or rule that fails"),
    "e: after the line where the engine stopped": (
        "k148e_{banner,banner_title,json,yaml,ebnf_terminal,ebnf_title,ebnf_comment}", "after the line where"),
    "f: the `@start` line": ("k148f_<kind>", "on the @start line"),
    "g: a line before it outside a comment": ("k148g_<kind>_{plain,variable}", "before it outside a comment"),
    "h: after `@end`": ("k148h_<kind>", "after the @end line"),
    "i: variable or function never used": ("k148i_<kind>_{variable,function}", "never used"),
    "j: `!if` branch not taken": ("k148j_<kind>", "branch not taken"),
    "k: link tooltip": ("k148k_<kind>", "link tooltip"),
}
for label, (pattern, phrase) in forms.items():
    found = [i for part in pattern.split("`, `") for i in ids(part)]
    pin(f"| {label} | `{pattern}` |", grouped(found, "fail") and phrase in line(148))
c_failed = ids("k148c_empty_{variable,log,if,procedure}")
c_drawn = ids("k148c_empty_{title,legend,header,footer,caption,mainframe}_drawn") + ids(
    "k148c_empty_none_theme_{title,legend,header,footer,caption,mainframe}")
pin("| c: text of an empty `@startuml` | `k148c_empty_{variable,log,if,procedure}` (banner answered). The title, "
    "legend, header, footer, caption and mainframe forms drew no error picture, so they are in C-drawn: "
    "`k148c_empty_{title,legend,header,footer,caption,mainframe}_drawn`, "
    "`k148c_empty_none_theme_{title,legend,header,footer,caption,mainframe}` |",
    grouped(c_failed, "fail") and all(truth(i, "error picture banner") for i in c_failed)
    and grouped(c_drawn, "drawn") and all(truth(i, "drawing") for i in c_drawn))
alarm = ids("k149_participant_{banner,unsupported}") + ids("k149_{variable_twice,function_twice,joined}_<kind>") + ids(
    "inc_alarm_{uml,ebnf}_{first,memory}") + ids("k149_escape_{u,entity}_<kind>") + ["k149_terminals_ebnf"] + ids(
    "k149_split_{json,yaml}") + ids("k149_strings_{ebnf,json,uml}")
pin("Drawings said to count as failed (C-drawn), line 149, each in state `error`: "
    "`k149_participant_{banner,unsupported}`; `k149_{variable_twice,function_twice,joined}_<kind>`; "
    "`inc_alarm_{uml,ebnf}_{first,memory}`; `k149_escape_{u,entity}_<kind>`; `k149_terminals_ebnf`; "
    "`k149_split_{json,yaml}`; `k149_strings_{ebnf,json,uml}`.",
    grouped(alarm, "drawn") and all(state(i, "error") for i in alarm) and "counts as failed" in line(149)
    and {i for i in cases if i.startswith(("k149_", "inc_alarm_")) and not i.endswith("_changed")} == set(alarm))
logic("Drawn without an error picture (C-drawn), each in state `rendered`:")
empties = ids("k145_empty_{skinparam,style,scale,theme_plain,title,header,footer,caption,legend,mainframe}")
theme_empties = [f"theme_{t}_empty" for t in others]
pin("| line 145, empty `@startuml` with skinparam, style, scale, theme, or only a title, header, footer, caption, "
    "legend, mainframe | `k145_empty_{skinparam,style,scale,theme_plain,title,header,footer,caption,legend,mainframe}`, "
    f"the `k148c_empty_*` drawn forms above, `theme_<theme>_empty` ({len(theme_empties)} themes) |",
    all(group(i) == "drawn" and state(i, "rendered") and truth(i, "drawing")
        for i in empties + c_drawn + theme_empties))
pin("| line 150, a rule ending in two semicolons | `k150_double_semicolon` |",
    group("k150_double_semicolon") == "drawn" and state("k150_double_semicolon", "rendered")
    and "two semicolons" in line(150))
pin("| line 144, a YAML flow left open | `k144_yaml_flow_open`, `k144_yaml_flow_map_open` |",
    all(group(i) == "drawn" and state(i, "rendered") for i in ("k144_yaml_flow_open", "k144_yaml_flow_map_open"))
    and "YAML flow left open" in line(144))
pin("`k145_empty_pragma` (`!pragma layout smetana`) is drawn too; line 145 does not name that form.",
    "!pragma layout smetana" in lines_of("k145_empty_pragma") and state("k145_empty_pragma", "rendered")
    and truth("k145_empty_pragma", "drawing") and "pragma" not in line(145))
pin("`theme__none__empty` and `k148c_empty_none_theme_comment` answer the banner.",
    all(truth(i, "error picture banner") for i in ("theme__none__empty", "k148c_empty_none_theme_comment")))
pin("Line 144 says the crash picture could not be produced, and the corpus has no case of it: `@startcrash` "
    "(`s2_crash`) answers the unsupported picture.",
    "crashes could not be produced" in line(144) and "@startcrash" in source("s2_crash")
    and truth("s2_crash", "error picture unsupported"))
pin("The specification's list adds a failure reached only through an include, if CR-524 leaves that sentence. At this "
    "commit line 148 holds no such sentence.",
    "if CR-524 leaves that sentence" in squeeze(spec) and "include" not in line(148))
only_include = ids("inc_{json,yaml,ebnf}_{first,memory}")
pin("`inc_{json,yaml,ebnf}_{first,memory}` are such failures under the S8 include row (line 135), in state `error`.",
    all(group(i) == "fail" and state(i, "error") and truth(i, f"error picture {cases[i]['kind']}") for i in only_include)
    and "include" in line(135))
valid = ids("valid_{chart,creole,ebnf,gantt,json,mindmap,nwdiag,packetdiag,project,regex,salt,uml,wbs,yaml}")
more = ids("valid_uml_{activity,class,colored,component,creole_marks,deployment,handwritten,link,object,sequence_rich,"
           "state,usecase}")
explained = ids("valid_explain_{chart,ebnf,gantt,mindmap,nwdiag,packetdiag,project,regex,salt,uml,wbs}")
pin("One valid diagram of each kind drawn: `valid_{chart,creole,ebnf,gantt,json,mindmap,nwdiag, "
    "packetdiag,project,regex,salt,uml,wbs,yaml}`; " + f"{len(more)} more `@startuml` sources: "
    "`valid_uml_{activity,class,colored,component,creole_marks,deployment,handwritten,link,object, "
    "sequence_rich,state,usecase}`; the `@startexplain<word>` forms the engine draws: "
    "`valid_explain_{chart,ebnf,gantt,mindmap,nwdiag,packetdiag,project,regex,salt,uml,wbs}`.",
    {i for i in cases if i.startswith("valid_")} == set(valid + more + explained)
    and all(group(i) == "drawn" and state(i, "rendered") and truth(i, "drawing") for i in valid + more + explained))

# ---- Listed cases -------------------------------------------------------------------------------

mismatched = {k for k, r in renders.items()
              if cases[k.rsplit("@", 1)[0]].get("expect") not in (None, "any", r["state"])}
mismatch_lines = [x for x in read(out / "mismatches.txt").split("\n") if x]
seven = sorted({k.rsplit("@", 1)[0] for k in mismatched})
expected_seven = sorted(ids("k148e_ebnf_{terminal,title,comment}") + ["k148d_banner", "k148f_banner",
                                                                      "k148f_unsupported", "k148k_banner"])
pin("The engine answered each with the expected error picture, but the page's state is `error` where the Known issue of "
    "line 148 says the failure counts as drawn (`out/mismatches.txt`: "
    f"{len(mismatch_lines)} renders, {len(seven)} cases in 2 modes).",
    mismatched == {x.split(" ", 1)[0] for x in mismatch_lines} and seven == expected_seven
    and len(mismatched) == 14 and all(state(i, "error") and truth(i, f"error picture {cases[i]['kind']}") for i in seven))
pin("In each, the picture writes the message more often than its whole source does:",
    all(len(re.findall(signs[cases[i]["kind"]], written(f"{i}@{m}"))) >
        len(re.findall(signs[cases[i]["kind"]], squash(source(i)))) for i in seven for m in modes))
logic("| cases | the message the picture writes again |")


def writes(i, text):
    return all(any(text in t.replace("\xa0", " ") for t in texts(f"{i}@{m}")) for m in modes)


pin("| `k148d_banner` | under its \"[From textarea (line 2) ]\" banner, the failing line \"this is not plantuml [From "
    "textarea (line 3) ] (((\" |",
    writes("k148d_banner", "[From textarea (line 2) ]")
    and writes("k148d_banner", "this is not plantuml [From textarea (line 3) ] ((("))
pin("| `k148e_ebnf_terminal` | the texts \"Syntax error!\", \"b\", \"Syntax error!\" |",
    all(texts(f"k148e_ebnf_terminal@{m}") == ["Syntax error!", "b", "Syntax error!"] for m in modes))
after = {"k148e_ebnf_title": "title Syntax error!", "k148e_ebnf_comment": "(* Syntax error! *)"}
pin("| `k148e_ebnf_title`, `k148e_ebnf_comment` | \"Syntax error!\" twice; each source writes it once after the failing "
    "rule, in `title Syntax error!` and in `(* Syntax error! *)` |",
    all(all(texts(f"{i}@{m}") == ["Syntax error!"] * 2 for m in modes) and source(i).count("Syntax error!") == 1
        and lines_of(i).index('a = [ "x" ;') < lines_of(i).index(t) for i, t in after.items()))
pin("| `k148f_banner` | the `@start` line \"@startuml [From textarea (line 3) ]\" |",
    "@startuml [From textarea (line 3) ]" == lines_of("k148f_banner")[0]
    and writes("k148f_banner", "@startuml [From textarea (line 3) ]"))
pin("| `k148f_unsupported` | the `@start` line, \"@startmath Diagram not supported by this release ...\" |",
    lines_of("k148f_unsupported")[0].startswith("@startmath Diagram not supported by this release")
    and writes("k148f_unsupported", lines_of("k148f_unsupported")[0]))
tooltip = lines_of("k148k_banner")[1]
pin("| `k148k_banner` | the title line that holds the tooltip |",
    tooltip.startswith("title [[") and writes("k148k_banner", tooltip))
pin("So for these seven cases, line 148 does not describe what this engine and page answer.", len(seven) == 7)
pin("This CR changes no tracked file;", git("rev-parse", "HEAD")[1] == head and git("status", "--porcelain")[1] == "")
logic("whether the delivery CR rewords line 148 is not decided by the specification (see \"What the delivery CR must "
      "build\").")

# ---- Candidates examined ------------------------------------------------------------------------

pin("The full table is `out/candidates.tsv`: kind, family, mark, verdict (the first of R1, R2, R3 the mark fails), then "
    "a case for R1 (a failure lacking the mark), R2 (a drawing carrying it) and R3 (a twin or R3 source carrying it), "
    "or `pass`.", consistent and list(rows[0])[:4] == ["kind", "family", "mark", "verdict"])
logic("Case ids below are in the light mode unless said.")
pin(f"### Facts about the {len(pictures)} pictures of the first run", True)
roots = {k: attributes(root_of(v)) for k, v in pictures.items()}
styled_roots = collections.Counter(group(k.rsplit("@", 1)[0]) for k, a in roots.items() if "style" in a)
allowed = {"xmlns", "version", "viewBox", "width", "height", "style"}
# `xmlns` is a root attribute of the string; the others are what a root carries or not.
pin("- Root attributes: only `xmlns`, `version`, `viewBox`, `width`, `height`, `style` (`style` on "
    f"{styled_roots['fail']} renders of C-fail and {styled_roots['drawn']} of C-drawn).",
    set().union(*roots.values()) == allowed)
pin("No `data-*`, `class` or `id` on a root.",
    not any(n.startswith("data-") or n in ("class", "id") for a in roots.values() for n in a))
pin("- Each picture has one `<defs/>`, empty.", all(v.count("<defs") == 1 and "<defs/>" in v for v in pictures.values()))
pin("- No comment, no CDATA, no `<script>` element, no `<style>` element.",
    not any(re.search(r"<!|<script\b|<style\b", v) for v in pictures.values()))
pin("- Each picture has one processing instruction, `plantuml-src`, and no other.",
    all(re.findall(r"<\?([\w-]+)", v) == ["plantuml-src"] for v in pictures.values()))
data = collections.defaultdict(lambda: collections.defaultdict(set))
for k, v in pictures.items():
    for tag in tags(v):
        for name in attributes(tag):
            if name in ("class", "id") or name.startswith("data-"):
                data[group(k.rsplit("@", 1)[0])][name].add(k)
of_kind = {(k, name): {key for key in data["fail"].get(name, set()) if key.rsplit("@", 1)[0] in by_kind[k]}
           for k in kinds for name in ("class", "data-source-line")}
pin("- `data-*`, `class`, `id` on any element: C-fail pictures carry only `class` (JSON "
    f"{len(of_kind['json', 'class'])}, YAML {len(of_kind['yaml', 'class'])} renders; EBNF "
    f"{len(of_kind['ebnf', 'class'])}) and `data-source-line` (EBNF, the same {len(of_kind['ebnf', 'data-source-line'])} "
    "renders);",
    set(data["fail"]) == {"class", "data-source-line"}
    and of_kind["ebnf", "class"] == of_kind["ebnf", "data-source-line"] == data["fail"]["data-source-line"]
    and not of_kind["banner", "class"] and not of_kind["unsupported", "class"])
drawn_names = ["class", "id", "data-source-line", "data-entity-1", "data-entity-2", "data-entity-uid", "data-link-type",
               "data-qualified-name", "data-visibility-modifier"]
pin("C-drawn pictures carry " + ", ".join(f"`{n}`" for n in drawn_names) + ".", set(data["drawn"]) == set(drawn_names))


def stray_texts(text):
    found = []

    def walk(node, inside):
        for child in node.childNodes:
            if child.nodeType in (child.TEXT_NODE, child.CDATA_SECTION_NODE):
                if not inside:
                    found.append(node.nodeName)
            elif child.nodeType == child.ELEMENT_NODE:
                walk(child, inside or child.nodeName == "text")

    walk(xml.dom.minidom.parseString(text.encode("utf-8")), False)
    return found


stray = {}
for k, v in pictures.items():
    if re.search(r">[^<]+<", re.sub(r"<text\b[^>]*>[^<]*</text>", "<t/>", v)):
        got = stray_texts(v)
        if got:
            stray[k] = got
pin(f"- Text outside `<text>`: {sum(map(len, stray.values()))} text nodes, each in a `<title>` element, in "
    f"{len(stray)} renders, each of C-drawn.",
    all(set(v) == {"title"} for v in stray.values()) and {group(k.rsplit("@", 1)[0]) for k in stray} == {"drawn"})

pin("### Each candidate the specification names",
    all(x in spec for x in ("`data-*`, `class`, `id`", "comments and processing instructions",
                            "the content of `<defs>`", "the group structure and the order of elements")))
logic("| candidate | banner | unsupported | JSON, YAML | EBNF |")
jy = ("json", "yaml")


def not_carried(kind, mark_test, picture_test):
    return not any(r["kind"] == kind and mark_test(r["mark"]) for r in rows) and not has[kind](picture_test)


def everywhere(mark, wanted, witness):
    return all(verdict(k, mark, wanted, witness) for k in kinds)


def lacks_base(kind, mark):
    return verdict(kind, mark, "R1", f"base_{kind}")


root_names = ("xmlns", "version", "viewBox", "width", "height")
pin("| root `xmlns`, `version`, `viewBox`, `width`, `height` (present) | " + " | ".join(["R2 `chtdrawn_00`"] * 4) + " |",
    all(everywhere(f"root@{n}", "R2", "chtdrawn_00") for n in root_names if row("banner", f"root@{n}"))
    and all(row(k, f"root@{n}") for k in kinds for n in root_names if n != "xmlns")
    and all(n in a for a in roots.values() for n in root_names))
root_values = [r for r in rows if r["mark"].startswith("root@") and "=" in r["mark"]]
pin("| root attribute values (for example `height=165`) | R1 or R2 | R1 or R2 | R1 or R2 | R1 or R2 |",
    root_values and all(r["verdict"] in ("fails R1", "fails R2") for r in root_values)
    and any(r["mark"] == "root@height=165" for r in root_values))
root_style = r'^<svg\b[^>]*\sstyle="'
pin("| root `style` | R1: no failure of the kind carries it | R1: no failure of the kind carries it | R1: `base_json`, "
    "`base_yaml` lack it | R1: `base_ebnf` lacks it |",
    all(not_carried(k, lambda m: m == "root@style", root_style) for k in ("banner", "unsupported"))
    and all(lacks_base(k, "root@style") for k in ("json", "yaml", "ebnf")))
any_data = r'<[^?<>][^<>]*\sdata-[\w-]+="'
pin("| `data-*` | R1: no failure of the kind carries one | R1: no failure of the kind carries one | R1: no failure of "
    "either kind carries one | R1: `anyattr:data-source-line`, `base_ebnf` lacks it |",
    all(not_carried(k, lambda m: m.startswith("anyattr:data-"), any_data) for k in ("banner", "unsupported", *jy))
    and lacks_base("ebnf", "anyattr:data-source-line"))
any_class, any_id = r'<[^?<>][^<>]*\sclass="', r'<[^?<>][^<>]*\sid="'
pin("| `class` | R1: no failure of the kind carries it | R1: no failure of the kind carries it | R1: `anyattr:class`, "
    "`val:g@class=title`; `base_<kind>` lacks them | R1: `base_ebnf` lacks them |",
    all(not_carried(k, lambda m: m == "anyattr:class", any_class) for k in ("banner", "unsupported"))
    and all(lacks_base(k, m) for k in ("json", "yaml", "ebnf") for m in ("anyattr:class", "val:g@class=title")))
pin("| `id` | R1: no failure of the kind carries it (`chtdrawn_00` does) | R1: no failure of the kind carries it | R1: "
    "no failure of either kind carries it | R1: no failure of the kind carries it |",
    all(not_carried(k, lambda m: m == "anyattr:id", any_id) for k in kinds)
    and re.search(any_id, svg("chtdrawn_00")))
pin("| comments | " + " | ".join(["none in any picture"] * 4) + " |",
    not any("<!--" in v for v in pictures.values()))
pin("| PI `plantuml-src` (present) | " + " | ".join(["R2 `chtdrawn_00`"] * 4) + " |",
    everywhere("pi:plantuml-src", "R2", "chtdrawn_00"))
pin("| PI content | text taken from the source: R3, R6. It is empty on `s1_empty` and `chtfail_05` only, so emptiness "
    "fails R1 | R3, R6 | R3, R6 | R3, R6 |",
    pi_taken and empty_pi == ["chtfail_05", "s1_empty"] and set(empty_pi) < set(by_kind["banner"])
    and pi_data(svg("base_banner")))
pin("| `<defs>` present, empty (`el:defs`, `defs:empty`) | " + " | ".join(["R2 `chtdrawn_00`"] * 4) + " |",
    all(everywhere(m, "R2", "chtdrawn_00") for m in ("el:defs", "defs:empty")))
pin("| content of `<defs>` | " + " | ".join(["none in any picture"] * 4) + " |",
    all("<defs/>" in v for v in pictures.values()))
after_defs = "bigram:svg:defs,rect"
defs_rect = r"<defs/><rect\b"
pin("| what follows `<defs>` (`bigram:svg:defs,rect`) | not carried | not carried | R1: `base_<kind>` lacks it "
    "(`chtdrawn_17@dark` carries it) | R1: `base_ebnf` lacks it |",
    all(not_carried(k, lambda m: m == after_defs, defs_rect) for k in ("banner", "unsupported"))
    and all(lacks_base(k, after_defs) for k in ("json", "yaml", "ebnf"))
    and all(re.search(defs_rect, svg("chtdrawn_17", "dark")) for _ in "x"))
pin("| a group under the root (`el:g`, `tree:svg>g`) | " + " | ".join(["R2 `chtdrawn_00`"] * 4) + " |",
    all(everywhere(m, "R2", "chtdrawn_00") for m in ("el:g", "tree:svg>g")))
group_marks = ("count:g=1", "gdepth=0")
pin("| group count and depth (`count:g=1`, `gdepth=0`) | R2 `chtdrawn_04` | R2 `chtdrawn_04` | R1: JSON `chtfail_23`, "
    "YAML `chtfail_28` lack them | R1: `chtfail_11` lacks them |",
    all(verdict(k, m, "R2", "chtdrawn_04") for k in ("banner", "unsupported") for m in group_marks)
    and all(verdict(k, m, "R1", w) for k, w in (("json", "chtfail_23"), ("yaml", "chtfail_28"), ("ebnf", "chtfail_11"))
            for m in group_marks))
first = "first:g>text"
pin("| element order (`first:g>text`) | R2 `chtdrawn_01` | R2 `chtdrawn_01` | R1: `k148k_json`, `k148k_yaml` lack it | "
    "R1: `chtfail_21` lacks it |",
    all(verdict(k, first, "R2", "chtdrawn_01") for k in ("banner", "unsupported"))
    and all(verdict(k, first, "R1", w) for k, w in (("json", "k148k_json"), ("yaml", "k148k_yaml"),
                                                    ("ebnf", "chtfail_21"))))
pin("| element counts (`count:rect=1`) | R1: `chtfail_22` lacks it | not carried | R1: `base_<kind>` lacks it | R1: "
    "`base_ebnf` lacks it |",
    verdict("banner", "count:rect=1", "R1", "chtfail_22") and row("unsupported", "count:rect=1") is None
    and not [i for i in by_kind["unsupported"] for m in modes if len(re.findall(r"<rect\b", svg(i, m))) == 1]
    and all(lacks_base(k, "count:rect=1") for k in ("json", "yaml", "ebnf")))
pin("| attribute names on any element (`anyattr:fill`, `anyattr:style`) | " + " | ".join(["R2 `chtdrawn_00`"] * 4) + " |",
    all(everywhere(m, "R2", "chtdrawn_00") for m in ("anyattr:fill", "anyattr:style")))
pin("| text outside `<text>` | R1: no failure of the kind carries it | R1: no failure of the kind carries it | R1: no "
    "failure of either kind carries it | R1: no failure of the kind carries it |",
    not any(r["mark"].startswith("textin") for r in rows)
    and not any(k.rsplit("@", 1)[0] in fail_ids for k in stray))

total = collections.Counter((r["kind"], r["family"], r["verdict"]) for r in rows)
three = ("fails R1", "fails R2", "fails R3")
pin("Marks as \"fail R1 / pass R1, fail R2 / pass R1 and R2, fail R3\". None is left.", all_fail)
logic("| family | banner | unsupported | JSON | YAML | EBNF |")
families = (("root attributes", "root attributes"), ("data-*, class, id", "`data-*`, `class`, `id`"),
            ("other attributes and style", "other attributes and style"),
            ("comments and processing instructions", "comments and PIs"), ("defs", "`<defs>`"),
            ("group structure and element order", "group structure and element order"),
            ("text outside <text>", "text outside `<text>`"))
check({r["family"] for r in rows} <= {f for f, _ in families}, "a family the record does not list")
for family, label in families:
    pin(f"| {label} | " + " | ".join(" / ".join(str(total[k, family, v]) for v in three) for k in kinds) + " |", True)
pin("| **all** | " + " | ".join(" / ".join(str(sum(1 for r in rows if r["kind"] == k and r["verdict"] == v))
                                            for v in three) for k in kinds) + " |", True)
pin("No absence mark exists (one that no failure of a kind carries and that each drawing carries).",
    all(analysis[k]["absenceMarks"] == [] for k in kinds)
    and "!failureUnion.has(feature) && drawings.every(" in probe)

survivors = {k: sorted(r["mark"] for r in rows if r["kind"] == k and r["verdict"] == "fails R3") for k in kinds}
logic("| kind | marks | carried by |")
pin(f"| banner ({len(survivors['banner'])}) | `anyval:stroke=#33FF02`, `anyval:y=110`, `val:text@y=110`, "
    "`val:text@y=78` | `twin_banner` |",
    survivors["banner"] == sorted(["anyval:stroke=#33FF02", "anyval:y=110", "val:text@y=110", "val:text@y=78"]))
y_any, y_text = (86, 142, 156, 170, 184), (86, 114, 142, 156, 170, 184)
pin(f"| unsupported ({len(survivors['unsupported'])}) | `anyval:x=177.52`, `val:text@x=177.52`, `count:text=15`, "
    "`anyval:y=` 86, 142, 156, 170, 184, `val:text@y=` 86, 114, 142, 156, 170, 184 | `twin_unsupported` |",
    survivors["unsupported"] == sorted(["anyval:x=177.52", "val:text@x=177.52", "count:text=15"]
                                       + [f"anyval:y={n}" for n in y_any] + [f"val:text@y={n}" for n in y_text])
    and not any(survivors[k] for k in ("json", "yaml", "ebnf")))
pin("Each is a colour, a position or a count of texts.",
    all(re.match(r"anyval:stroke=#|(anyval:|val:text@)[xy]=|count:text=", m) for k in kinds for m in survivors[k]))
r3_rows = [r for r in rows if r["verdict"] == "fails R3"]
pin("The R3 column of `out/candidates.tsv` names the twin for each, except for the colour, where it names "
    "`r3_sprite_drawn`.",
    all(r["R3 carrying drawn source"] == ("r3_sprite_drawn@light" if "stroke=#" in r["mark"]
                                          else f"twin_{r['kind']}@light") for r in r3_rows))
shared = {k: ({c.split("@")[0] for c in analysis[k]["drawingsWithAllSharedMarks"]},
              {c.split("@")[0] for c in analysis[k]["imitationsWithAllSharedMarks"]}) for k in kinds}
pin("Taken as one set, the marks that all failures of a kind share: for banner and unsupported no drawing of C-drawn "
    "carries the whole set, and the twin does; for JSON, YAML and EBNF some drawings of C-drawn carry it (see the first "
    "table).",
    all(not shared[k][0] and f"twin_{k}" in shared[k][1] for k in ("banner", "unsupported"))
    and all(shared[k][0] and shared[k][0] <= set(drawn_ids) for k in ("json", "yaml", "ebnf")))

# ---- R3 -----------------------------------------------------------------------------------------

pin("The sources below are drawn (page state `rendered`).", all(state(i, "rendered") for i in r3_ids))
logic("The table says what they gave; it is not an exhaustive test of a route.")
logic("| route of the specification | cases | what the engine wrote |")


def both(i, test):
    return all(test(svg(i, m)) for m in modes)


def kept_in_text(i, *tokens):
    return both(i, lambda v: all(t not in outside_text(v) for t in tokens))


markup = ("r3_text_markup", "r3_text_markup_json")
pin("| text escaping into `<text>` | `r3_text_markup`, `r3_text_markup_json` (a comment, `<defs>` and a `data-` "
    "attribute written as text, in the first with a PI too) | the injected markup as text only |",
    "<?" in source("r3_text_markup")
    and all(all(x in source(i) for x in ("<!--", "<defs", "data-")) and kept_in_text(i, "cr525", "CR525")
        and both(i, lambda v: re.search("cr525", " ".join(re.findall(r">([^<]*)</text>", v)), re.I)) for i in markup))
pin("| links and tooltips | `r3_link_tooltip` | the injection as text, and no `<a>` |",
    kept_in_text("r3_link_tooltip", "cr525") and both("r3_link_tooltip", lambda v: not re.search(r"<a[\s>]", v))
    and both("r3_link_tooltip", lambda v: "cr525" in " ".join(re.findall(r">([^<]*)</text>", v))))


def links_ok(v):
    found = [attributes(t) for t in re.findall(r"<a\b[^<>]*>", v)]
    asked = re.findall(r"\[\[([^\]{ ]+)(?:\{([^}]*)\})?", source("r3_link_valid"))
    urls = {u for u, _ in asked}
    tips = {t for _, t in asked if t}
    return bool(found) and all(a["href"] == a["xlink:href"] and a["href"] in urls and a["title"] == a["xlink:title"]
                               for a in found) and tips <= {a["title"] for a in found}


pin("| links and tooltips | `r3_link_valid` | `<a>` elements whose `href` and `xlink:href` are the source's URLs, and "
    "whose `title` and `xlink:title` are its tooltips |", both("r3_link_valid", links_ok))


def title_group(v):
    return re.search(r'<g class="title"[^>]*>(.*?)</g>', v, re.S).group(1)


pin("| SVG sprite | `r3_sprite_svg` (a comment and a `data-` rectangle) | nothing of the sprite: the group of the title "
    "holds only the text \" t\" |",
    all(x in source("r3_sprite_svg") for x in ("sprite", "<!--", "<rect", "data-"))
    and both("r3_sprite_svg", lambda v: re.fullmatch(r"\s*<text\b[^>]*>(\xa0| |&#160;)?t</text>\s*", title_group(v))
             and "cr525" not in without_pi(v).lower()))
shape_names = ["path", "path", "circle", "path", "path", "path"]


def sprite_ok(v):
    inner = title_group(v)
    elements = re.findall(r"<(\w+)\b([^<>]*)>", inner)
    drawn_shapes = [(n, attributes(" " + a)) for n, a in elements[:-1]]
    allowed_names = {"d", "cx", "cy", "r", "fill", "stroke", "stroke-width"}
    colours = {"#33FF02", "#FF0000", "#0000FF"}
    used = {x for _, a in drawn_shapes for x in a.values() if x.startswith("#")}
    held = re.search(r"<svg\b.*?</svg>", source("r3_sprite_drawn")).group(0)
    # The circle (centre 30,70, radius 10) gives the scale and the offset.
    circle = next(a for n, a in drawn_shapes if n == "circle")
    scale = float(circle["r"]) / 10
    offset = float(circle["cx"]) - 30 * scale

    def near(got, sent):
        return abs(float(got) - (offset + int(sent) * scale)) < 0.1

    sent = [p for d in re.findall(r'<path\b[^<>]*\sd="([^"]*)"', held) for p in re.findall(r"[ML](\d+) (\d+)", d)]
    got = [p for n, a in drawn_shapes if n == "path" for p in re.findall(r"[ML](\d+\.?\d*),(\d+\.?\d*)", a["d"])]
    return ([n for n, _ in drawn_shapes] == shape_names and elements[-1][0] == "text"
            and re.findall(r"<(path|circle|ellipse)\b", held) == ["path", "path", "circle", "ellipse", "path", "path"]
            and re.search(r"<defs><path\b", held) and near(circle["cy"], 70) and len(sent) > 0
            and all(any(near(x, a) and near(y, b) for x, y in got) for a, b in sent)
            and colours <= used <= colours | {"#000000", "#FFFFFF"} and all(c in held for c in colours)
            and re.search(r">(\xa0| |&#160;)?t</text>\s*$", inner)
            and all(set(a) <= allowed_names for _, a in drawn_shapes)
            and "cr525" not in without_pi(v).lower())


pin("| SVG sprite | `r3_sprite_drawn` | the sprite is drawn: before the text \" t\", 6 elements, one for each shape the "
    "sprite holds, the one in its `<defs>` included (`path`, `path`, `circle`, `path` for the `ellipse`, `path`, "
    "`path`), at the source's coordinates moved and scaled, with its colours `#33FF02`, `#FF0000` and `#0000FF`, under "
    "the attributes `d`, `cx`, `cy`, `r`, `fill`, `stroke`, `stroke-width` only.", both("r3_sprite_drawn", sprite_ok))
sprite_source = source("r3_sprite_drawn")
pin("The sprite's comment, PI, title, description, style, script, image, link and its `data-`, `class` and `id` "
    "attributes are not in the SVG |",
    all(x in sprite_source for x in ("<!--", "<?", "<title", "<desc", "<style", "<script", "<image", "<a ", "data-",
                                     "class=", "id="))
    and both("r3_sprite_drawn", lambda v: "cr525" not in without_pi(v).lower() and not re.search(
        r"<!--|<(title|desc|style|script|image|a)[\s>/]", title_group(v)) and not re.search(
        r'\s(data-[\w-]+|class|id)="', title_group(v))))
pin("| `<img>` | `r3_img_data` | the text \"[img TBD42102]\", and no `<image>` element |",
    "<img" in source("r3_img_data") and both("r3_img_data", lambda v: "<image" not in v)
    and writes("r3_img_data", "[img TBD42102]"))
pin("| other creole tags | `r3_font_attribute` | `font-family=\"a' data-cr525='1\"`: the source chooses an attribute "
    "value, and does not break out of it |",
    both("r3_font_attribute", lambda v: any(attributes(t).get("font-family") == "a' data-cr525='1" for t in tags(v))
         and not any("data-cr525" in attributes(t) for t in tags(v))) and 'a" data-cr525="1' in source("r3_font_attribute"))
pin("| other creole tags | `r3_font_element` | `font-family=\"a'/\"`, the rest as text |",
    both("r3_font_element", lambda v: any(attributes(t).get("font-family") == "a'/" for t in tags(v))
         and "cr525" not in re.sub(r'font-family="a\'/"', "", outside_text(v)).lower()))
pin("| other creole tags | `r3_color_attribute`, `r3_back_attribute` | the tags as text |",
    all(kept_in_text(i, "cr525") and both(i, lambda v: "cr525" in " ".join(re.findall(r">([^<]*)</text>", v)))
        for i in ("r3_color_attribute", "r3_back_attribute")))
number = r'data-source-line="(\d+)"'
pragma_ok = [l for l in lines_of("r3_pragma_interactive") if l != "!pragma svginteractive true"] == lines_of(
    "r3_pragma_interactive_control") and "!pragma svginteractive true" in lines_of("r3_pragma_interactive")
for m in modes:
    a, b = (without_pi(svg(f"r3_pragma_interactive{s}", m)) for s in ("", "_control"))
    pairs = list(zip(re.findall(number, a), re.findall(number, b)))
    pragma_ok &= a != b and re.sub(number, "", a) == re.sub(number, "", b) and bool(pairs) and all(
        int(x) == int(y) + 1 for x, y in pairs)
pin("| SVG pragma | `r3_pragma_interactive` (`!pragma svginteractive true`), `r3_pragma_interactive_control` (the same "
    "diagram without that line) | in both modes the two SVGs differ only in the `plantuml-src` instruction and in the "
    "`data-source-line` numbers (one higher under the pragma line).", pragma_ok)
pragmas = {l.strip() for i in cases for l in lines_of(i) if l.strip().startswith("!pragma")}
pin("It is the one SVG pragma the corpus tries |", pragmas == {"!pragma layout smetana", "!pragma svginteractive true"})
targets = ("r3_link_target", "r3_link_target_inject")
pin("| skinparams that write attributes | `r3_link_target`, `r3_link_target_inject` (`svgLinkTarget`) | the link has "
    "`target=\"_top\"`; the value of the skinparam is not written |",
    all("svgLinkTarget" in source(i) and both(i, lambda v: re.findall(r'<a\b[^<>]*\starget="([^"]*)"', v) == ["_top"]
                                              and "cr525" not in without_pi(v).lower()) for i in targets))
plain_root = ["xmlns", "version", "viewBox", "width", "height"]
pin("| skinparams that write attributes | `r3_preserve_aspect_ratio`, `r3_dimension_style` | no attribute added to the "
    "root (`xmlns`, `version`, `viewBox`, `width`, `height`) |",
    all(both(i, lambda v: set(re.findall(r'\s([\w:-]+)="', root_of(v))) <= set(plain_root) | {"xmlns:xlink"}
             and "cr525" not in without_pi(v).lower()) for i in ("r3_preserve_aspect_ratio", "r3_dimension_style")))


def names_of(v, attribute="data-qualified-name"):
    return [attributes(t)[attribute] for t in tags(v) if attribute in attributes(t)]


pin("| names that become `data-` values | `r3_group_name` | `data-qualified-name=\"p. data-cr525..1\"`: the source "
    "chooses a `data-*` value |",
    both("r3_group_name", lambda v: "p. data-cr525..1" in names_of(v)) and "data-cr525" in source("r3_group_name"))
named = ("r3_group_name_comment", "r3_qualified_name", "r3_stereotype", "r3_stereotype_comment")


def plain_names(i):
    declared = set(re.findall(r"\bas (\w+)", source(i))) | set(re.findall(r"(?m)^class (\w+)", source(i)))

    def test(v):
        held = names_of(v)
        return "cr525" not in outside_text(v).lower() and bool(held) and all(
            part in declared for value in held for part in value.split("."))

    return both(i, test)


pin("| names, stereotypes | `r3_group_name_comment`, `r3_qualified_name`, `r3_stereotype`, `r3_stereotype_comment` | "
    "the injected names and stereotypes in `<text>` only; `data-qualified-name` holds the alias or the plain class name "
    "(`P`, `P.A`, `X`, `Y`, `A`) |",
    all(plain_names(i) for i in named)
    and all({n for i in named for n in names_of(svg(i, m))} == {"P", "P.A", "X", "Y", "A"} for m in modes))
pin("| colours | `r3_author_colors` | `fill` values the source chooses |",
    both("r3_author_colors", lambda v: {"#33FF02", "#FF0000"} <= {attributes(t).get("fill") for t in tags(v)})
    and all(c in source("r3_author_colors") for c in ("#33FF02", "#FF0000")))
route_table = record.split("## R3: what a source")[1].split("The wider route")[0]
check(sorted(t for l in route_table.split("\n") if l.startswith("|") for t in re.findall(r"`(r3_\w+)`", l.split("|")[2]))
      == sorted(r3_ids), "the R3 table names each R3 source once")
pin("The five twins (`probe/corpus.ts`, \"Twins\"; `out/twins.txt`) draw the elements and attributes of the five "
    "reference failures.", twins_match)
pin("`twin_banner` and `twin_unsupported` are mind maps with a `<style>` block (the second with a skinparam too); "
    "`twin_json`, `twin_yaml` and `twin_ebnf` are creole.",
    all(lines_of(f"twin_{k}")[0] == "@startmindmap" and "<style>" in lines_of(f"twin_{k}")
        for k in ("banner", "unsupported")) and "skinparam" in source("twin_unsupported")
    and "skinparam" not in source("twin_banner")
    and all(lines_of(f"twin_{k}")[0] == "@startcreole" for k in ("json", "yaml", "ebnf")))
pin("So for the attributes and the structure of those five pictures, \"no source text can produce it\" is false.",
    twins_match and twins_drawn)
pin("This is shown for those five; no twin was written to imitate another error picture.",
    twin_ids == sorted(f"twin_{k}" for k in kinds))
pin("No signal is claimed, so this record traces no mark through the bundle (R4).", all_fail)

# ---- R5 and R6 ----------------------------------------------------------------------------------

different = repeat["differentBetweenRuns"]
pin("- Between the two invocations of the probe that `run.sh` makes, the eleven result files are byte identical.",
    'cmp -s "out/cr525/results/$file" "out/cr525/results-b/$file"' in run_sh
    and all(f"both invocations: same {f}" in run_log for f in files))
pin(f"- Within one invocation the two corpus runs differ in {len(different)} of {len(renders)} renders:", True)
banners = [k for k in different if re.match(r"theme_.*_fail_banner@", k)]
banner_themes = sorted({k[6:].rsplit("_fail_banner@", 1)[0] for k in banners})
pin(f"- {len(banners)} `theme_<theme>_fail_banner` ({len(banner_themes)} themes, all but `_none_`, amiga and mono, in "
    "2 modes), where one text differs: \"(Assumed diagram type: class)\" in the first run, \"sequence\" in the second;",
    banner_themes == [t for t in themes if t not in ("_none_", "amiga", "mono")]
    and len(banners) == 2 * len(banner_themes)
    and list(repeat["differingTexts"].values()) == [len(banners)]
    and all(re.fullmatch(r'run1 ".*\(Assumed diagram type: class\)" / run2 ".*\(Assumed diagram type: sequence\)"', x)
            for x in repeat["differingTexts"]))
runs = [read(out / "svg" / f"r3_font_attribute.light.run{n}.svg") for n in (1, 2)]
changed = [(a, b) for a, b in zip(tags(runs[0]), tags(runs[1])) if a != b]
pin("- `r3_font_attribute` in 2 modes, which differs outside the text of `<text>`: in the light mode, the `x` of its "
    "title is 18.22 in the first run and 16.72 in the second (`out/svg/r3_font_attribute.light.run1.svg` and "
    "`.run2.svg`).",
    sorted(k for k in different if k not in banners) == ["r3_font_attribute@dark", "r3_font_attribute@light"]
    and runs[0] == svg("r3_font_attribute") and any(
        attributes(a).get("x") == "18.22" and attributes(b).get("x") == "16.72" for a, b in changed))
pin("No other render differs outside the text of `<text>`.",
    sorted(repeat["differentOutsideTextContent"]) == ["r3_font_attribute@dark", "r3_font_attribute@light"])
pin("In `out/candidates.tsv`, no mark whose verdict is \"fails R3\" names this case.",
    not any("r3_font_attribute" in r["R3 carrying drawn source"] for r in r3_rows))
pin(f"- HTML export: {repeat['exportBatches']} batches, {repeat['exportPictures']} pictures, none differs from the "
    "preview.", repeat["exportDifferentFromPreview"] == [])
pin(f"The {len(include_ids)} include cases are not part of the export comparison.",
    repeat["exportPictures"] == (len(cases) - len(include_ids)) * 4)
logic("## R6: from the SVG alone")
pin("The candidate marks are read from the SVG string alone.",
    "function readSvg(svg: string): Parsed" in probe and "parsed.set(svg, await page.evaluate(readSvg, svg))" in probe)
pin("Where it is not empty, the content of the `plantuml-src` instruction is text taken from the source: a test that "
    "reads it decides from the source again, which R3 and R6 exclude.", pi_taken)
pin("No candidate mark of `out/candidates.tsv` reads it.",
    not any(len(pi_data(v)) > 20 and pi_data(v)[:20] in r["mark"] for v in (svg("base_banner"), svg("twin_json"))
            for r in rows)
    and {r["mark"] for r in rows if "plantuml-src" in r["mark"]} == {"pi:plantuml-src", "pi-in:g>plantuml-src"})

# ---- Outside the SVG ----------------------------------------------------------------------------

probe_outside = load("outside.json")
kinds_outside = load("start-kinds-outside.json")
pin("Two stored reports hold what a draw showed outside the SVG, each source drawn by the engine alone in a fresh page, "
    "in the light mode:",
    "const page = await browser.newPage();" in probe.split("async function outside(")[1].split("// ---- Main")[0]
    and "(lines), false)" not in probe and ".__draw(lines, false)" in probe
    and "const page = await browser.newPage();" in explore and all(e["mode"] == "light" for e in kinds_outside))
expected_outside = sorted(ids("base_<kind>") + ids("k148c_empty_{variable,log}")
                          + ids("valid_{uml,json,yaml,ebnf,creole}") + ["twin_banner", "twin_ebnf"])
pin(f"- `out/outside.json` (the probe), {len(probe_outside)} sources: `base_<kind>`, `k148c_empty_{{variable,log}}`, "
    "`valid_{uml,json,yaml,ebnf,creole}`, `twin_banner`, `twin_ebnf`;",
    sorted(e["id"] for e in probe_outside) == expected_outside)
answers = dict(x.split("\t", 1) for x in read(out / "start-kinds.txt").splitlines()[1:])
pin("- `out/start-kinds-outside.json` (`analysis/explore.mjs`), the "
    f"{len(kinds_outside)} sources of the start kinds run.",
    sorted(e["id"] for e in kinds_outside) == sorted(f"k_{w}" for w in answers))
unsupported_words = sorted(w for w, a in answers.items() if a == "unsupported picture")
answered = {e["id"]: e for e in probe_outside + kinds_outside}
errored = ids("base_<kind>") + ids("k148c_empty_{variable,log}") + [f"k_{w}" for w in unsupported_words]
pin("- Each of these sources that was answered with an error picture was answered through `onSuccess`: the five "
    "reference failures, the two empty diagrams of `out/outside.json`, and the "
    f"{len(unsupported_words)} sources of the start kinds run answered with the unsupported picture.",
    all(answered[i]["callback"] == "onSuccess" for i in errored)
    and all(a in ("drawn", "unsupported picture") or a.startswith("onError") for a in answers.values())
    and sorted(e["id"] for e in probe_outside if group(e["id"]) == "fail") ==
    sorted(ids("base_<kind>") + ids("k148c_empty_{variable,log}")))
both_globals = ["_measureCanvas", "_measureCtx"]
pin("- The new window globals after a draw are `_measureCanvas` and `_measureCtx`, and no other.",
    all(set(e["newGlobals"]) <= set(both_globals) for e in probe_outside + kinds_outside))
pin(f"Each of the {len(probe_outside)} draws of `out/outside.json` added both.",
    all(e["newGlobals"] == both_globals for e in probe_outside))
succeeded = [e for e in kinds_outside if e["callback"] == "onSuccess"]
with_globals = [e for e in succeeded if e["newGlobals"] == both_globals]
without = [e["id"][2:] for e in succeeded if not e["newGlobals"]]
errors = [e for e in kinds_outside if e["callback"] == "onError"]
empty_words = {f"explain{w}" for w in "chart gantt nwdiag packetdiag project salt wbs".split()}
pin(f"In the start kinds run, {len(with_globals)} of the {len(succeeded)} draws answered through `onSuccess` added "
    f"both; the other {len(without)}, which gave an empty `explain` picture, and the {len(errors)} answered through "
    "`onError` added none.",
    len(with_globals) + len(without) == len(succeeded) and set(without) == empty_words
    and not any(e["newGlobals"] for e in errors)
    and all((e["callback"] == "onError") == answers[e["id"][2:]].startswith("onError") for e in kinds_outside))
logged_console = [(e["id"], c) for e in probe_outside + kinds_outside for c in e["console"]]
pin("- Console: one message in the two reports, from `k148c_empty_log`: `error: [Log] [From textarea (line 3) ]`, the "
    "text its `!log` line writes.",
    logged_console == [("k148c_empty_log", "error: [Log] [From textarea (line 3) ]")]
    and "!log [From textarea (line 3) ]" in lines_of("k148c_empty_log"))
pin("No other source of either report wrote to the console or raised a page error.",
    len(logged_console) == 1 and 'page.on("pageerror"' in explore and 'page.on("pageerror"' in probe)
plain_words = sorted(w for w in answers if not w.startswith("explain"))
explain_words = sorted(w for w in answers if w.startswith("explain"))
unsupported_type = [w for w in plain_words if "Unsupported diagram type" in answers[w]]
wip = [w for w in explain_words if answers[w].startswith("onError")]
pin(f"- `onError` answers \"Unsupported diagram type\" for {len(unsupported_type)} of the {len(plain_words)} start words "
    "tried in the plain form, and \"wip\" for `explaincreole`, `explainjson` and `explainyaml`.",
    wip == ["explaincreole", "explainjson", "explainyaml"] and all("wip" in answers[w] for w in wip)
    and sorted(unsupported_type) == sorted(w for w in plain_words if answers[w].startswith("onError")))

# ---- Start kinds --------------------------------------------------------------------------------

loader = importlib.util.spec_from_file_location("bundle_reader", here / "bundle.py")
reader = importlib.util.module_from_spec(loader)
loader.loader.exec_module(reader)
pool = reader.pool()
foz = reader.body(126481)
used = sorted({int(x) for x in re.findall(r"(?<![\w$.])E\((\d+)\)", foz)})
known_words = [pool[i] for i in range(231, 260)]
pin(f"The engine's start word detection (`Foz`, byte offset 126481) knows {len(known_words)} words, pool strings 231 to "
    "259 (`\"start\",\"bpm\",...` at byte offset 3012264).",
    foz.startswith("Foz=(b,c)=>") and used == list(range(231, 260))
    and bundle[3012264:3012264 + 13] == b'"start","bpm"' and pool[230] == "start")
extra_words = [w for w in plain_words if w not in known_words]
pin(f"The {len(known_words)} words were tried as `@start<word>` and as `@startexplain<word>`, and {len(extra_words)} "
    f"other words as `@start<word>`: {len(answers)} sources, {len(plain_words)} plain and {len(explain_words)} "
    "`explain` (`out/start-kinds.txt`).",
    set(known_words) <= set(plain_words) and explain_words == sorted(f"explain{w}" for w in known_words))
plain_drawn = [w for w in plain_words if answers[w] == "drawn"]
pin(f"- **Drawn ({len(plain_drawn)}):** {', '.join(plain_drawn)}.",
    plain_drawn == [i[len("valid_"):] for i in valid])
known_unsupported = [w for w in plain_words if answers[w] == "unsupported picture" and w in known_words]
other_unsupported = [w for w in plain_words if answers[w] == "unsupported picture" and w not in known_words]
pin(f"- Unsupported picture, plain form: {len(known_unsupported)} of the {len(known_words)} words "
    f"({', '.join(known_unsupported)}), and `gitgraph`.", other_unsupported == ["gitgraph"])
pin(f"- `onError`, plain form: {len(unsupported_type)} of the other words ({', '.join(unsupported_type)}).",
    set(unsupported_type) <= set(extra_words))
explain_drawn = [w for w in explain_words if answers[w] == "drawn"]
kinds_script = read(here / "start-kinds.py")
namespace = {}
exec(kinds_script[kinds_script.index("BODIES = {"):kinds_script.index('if sys.argv[1] == "sources":')], namespace)
check(all(f"@start{w}\n{namespace['BODIES'][w]}\n@end{w}" == source(f"valid_explain_{w[7:]}") for w in explain_drawn),
      "explain sources differ from the corpus cases")


def narrates(w):
    i = f"valid_explain_{w}"
    body = [l for l in lines_of(i)[1:-1]]
    for m in modes:
        got = [t.replace("\xa0", " ") for t in texts(f"{i}@{m}")]
        triples = [got[n:n + 3] for n in range(0, len(got), 3)]
        if not triples or not all(len(t) == 3 and t[0].isdigit() and any(t[1].strip() == b.strip() for b in body)
                                  and " " in t[2] for t in triples):
            print("  explain texts", w, got[:6])
            return False
    return True


def empty_picture(w):
    pattern = r'<svg\b[^>]*\sviewBox="0 0 0 0"[^>]*><defs/><g><\?plantuml-src [^?]*\?></g></svg>'
    return all(re.fullmatch(pattern, svg(f"valid_explain_{w}", m)) for m in modes)


full = ["ebnf", "mindmap", "regex", "uml"]
blank = ["chart", "gantt", "nwdiag", "packetdiag", "project", "salt", "wbs"]
pin(f"- **`explain` forms drawn ({len(explain_drawn)}):** for ebnf, mindmap, regex and uml, a picture of a line number, "
    "the source line and a sentence; for chart, gantt, nwdiag, packetdiag, project, salt and wbs, an empty picture "
    "(`viewBox=\"0 0 0 0\"`, `<defs/>` and one group that holds only the instruction).",
    sorted(explain_drawn) == sorted(f"explain{w}" for w in full + blank) and all(narrates(w) for w in full)
    and all(empty_picture(w) for w in blank))
pin("The page shows the eleven as rendered.", len(explained) == 11 and all(state(i, "rendered") for i in explained))
explain_unsupported = [w for w in explain_words if answers[w] == "unsupported picture"]
pin("- `explain` forms answered otherwise: `onError` for creole, json, yaml; the unsupported picture for the other "
    f"{len(explain_unsupported)}.", len(explain_drawn) + len(wip) + len(explain_unsupported) == len(explain_words))
pin("The failing `@startexplainregex` source `s1_explain_regex` answers the banner picture.",
    lines_of("s1_explain_regex")[0] == "@startexplainregex" and truth("s1_explain_regex", "error picture banner"))

# ---- The delivery CR ----------------------------------------------------------------------------

plain_spec = squeeze(spec)
pin("## What the delivery CR must build (verdict \"none\")", all_fail)
logic("As the specification states it:")
pin("- The recognition is frozen as it is. One comment sentence above `ENGINE_MESSAGES` in "
    "`src/page/modules/plantumlDiagram.ts` points to DIAG-032.",
    "The recognition is frozen as it is. One comment sentence above `ENGINE_MESSAGES` points to DIAG-032." in plain_spec
    and "ENGINE_MESSAGES" in diagram)
logic("DIAG-032 gains a Known issue, here in the specification's words with this record in short between the brackets:")
blockquote = squeeze(" ".join(x.strip()[2:] for x in record.split("\n") if x.strip().startswith("> ")))
spec_known = ("The engine writes no mark in its SVG that tells an error picture from a drawing (the record, in short). "
              "The failure cases recognised are exactly those S8 lists. Any other failing picture counts as drawn.")
check(spec_known in plain_spec, "the specification's Known issue words")
before, after_words = spec_known.split("the record, in short")
check(blockquote.startswith(before) and blockquote.endswith(after_words), "the Known issue keeps the specification's words")
pin(blockquote,
    twins_match and twins_drawn and bases_fail and bases_pi
    and all(without_pi(svg(f"twin_{k}", m)) == without_pi(svg(f"base_{k}", m)) for k in ("json", "yaml", "ebnf")
            for m in modes)
    and all(source(f"twin_{k}") != source(f"base_{k}") for k in kinds)
    and "for banner and unsupported, in the text of `<text>`" in blockquote)
pin("- No test changes.", "- No test changes." in spec)
logic("One tension the delivery CR meets when it writes that Known issue.")
pin("At this commit the page recognises (state `error`, both modes) seven failing cases of forms that the Known issue "
    "of line 148 says count as drawn: `k148d_banner`, `k148e_ebnf_{terminal,title,comment}`, "
    "`k148f_{banner,unsupported}` and `k148k_banner` (see \"Listed cases the engine does not answer as DIAG-032 "
    "says\").", seven == expected_seven and all(state(i, "error") for i in seven))
logic("A frozen recognition keeps recognising them.")
pin("They are failures of the kinds of rows 123, 124 and 126, and each picture writes its message more often than the "
    "source, which row 130 reads as failed.",
    {cases[i]["kind"] for i in seven} == {"banner", "unsupported", "ebnf"}
    and "a figure failed when the texts of its picture, joined, write one of these messages more often than its source"
    in line(130))
pin("Row 131 (the source also writes its message in a title the error picture draws, or in a comment) can be read to "
    "cover `k148e_ebnf_title`, `k148e_ebnf_comment` and `k148k_banner`; no S8 row names the forms of the four others in "
    "so many words.",
    "also writes its message in a title the error picture draws, or in a comment" in line(131)
    and not any(p in line(n) for n in range(123, 136)
                for p in ("data or rule that fails", "after the line where", "on the @start line")))
logic("So the new Known issue and line 148 do not both hold unchanged: for a case that \"those S8 lists\" includes, "
      "line 148 gives the opposite outcome; for a case it leaves out, \"Any other failing picture counts as drawn\" is "
      "false. This record adds nothing to the specification's list and does not decide the wording.")

# ---- Coverage: no such word or number outside a pinned text --------------------------------------

masked = re.sub(r"`[^`]*`", lambda m: "`" + "_" * (len(m.group(0)) - 2) + "`", flat)
masked = re.sub(r"\bR[1-6]\b|\bS8\b|\bDIAG-032\b|\bCR-52\d\b|U\+[0-9A-F]{4}|\bsha256\b|SHA-256",
                lambda m: "_" * len(m.group(0)), masked)
trigger = (r"(?i)\b(every|all|none|only|no|same|each|nothing|never|any|both|exactly|always|alone|one|two|three|four|"
           r"five|six|seven|eight|nine|ten|eleven|twelve|once|twice)\b|\d+")
last = -100
count = 0
for found in re.finditer(trigger, masked):
    count += 1
    if not covered[found.start()] and found.start() - last > 80:
        last = found.start()
        check(False, f"not pinned: ...{flat[max(0, found.start() - 70):found.start() + 70]}...")
print(f"words and numbers of the list: {count}; pinned texts: {pins['checked']} checked, "
      f"{pins['wording only']} wording only")
print("failed checks", len(failures))
sys.exit(1 if failures else 0)
