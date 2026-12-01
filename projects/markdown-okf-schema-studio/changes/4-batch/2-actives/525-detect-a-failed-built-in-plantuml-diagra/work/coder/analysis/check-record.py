"""Checks what evidence/signal-investigation.md states against the probe's results and the engine.

Usage, from the worktree root:  python -I -B <this file>
It prints one line per check that fails, then the figures the record quotes, then the number of
failures (exit status 1 if any).
"""
import collections
import csv
import gzip
import hashlib
import html
import json
import pathlib
import re
import sys

here = pathlib.Path(__file__).resolve().parent
folder = here.parent.parent.parent
record = (folder / "evidence" / "signal-investigation.md").read_text(encoding="utf-8")
out = folder / "work" / "coder" / "out"
bundle = pathlib.Path("node_modules/@plantuml/core/plantuml.js").read_bytes()
results = json.loads((out / "results.json").read_text(encoding="utf-8"))
cases = {c["id"]: c for c in results["cases"]}
renders = results["renders"]
pictures = {}
with gzip.open(out / "pictures.jsonl.gz", "rt", encoding="utf-8") as packed:
    for line in packed:
        row = json.loads(line)
        pictures[row["key"]] = row["svg"]
rows = list(csv.DictReader((out / "candidates.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t",
                           quoting=csv.QUOTE_NONE))
failures = []


def check(ok, what):
    if not ok:
        failures.append(what)
        print("FAIL", what)


# Engine facts.
check(len(bundle) == 3359666 and "3 359\n666" not in record, "bundle size")
check(hashlib.sha256(bundle).hexdigest() in record, "bundle sha256")
check(json.loads(pathlib.Path("node_modules/@plantuml/core/package.json").read_text(encoding="utf-8"))["version"]
      == "1.2026.9", "engine version")

# Every quote of an R4 table starts at its offset.
quotes = 0
for line in record.splitlines():
    match = re.match(r"\| (\d+) \| `(.*?)`", line)
    if not match:
        continue
    offset, quote = int(match.group(1)), match.group(2).encode("utf-8")
    quotes += 1
    found = bundle[offset:offset + len(quote)]
    # A pool string is quoted as text; its offset is that of its opening quote mark.
    check(found == quote, f"quote at {offset}: bundle has {found[:60]!r}")
for token, count in ((b"createElementNS", 20), (b"createProcessingInstruction", 1), (b"createComment", 0)):
    print("bundle count", token.decode(), bundle.count(token))
    check(bundle.count(token) == count, f"count of {token.decode()}")

# Every case id the record names exists (patterns with braces and <kind> expanded).
kinds = ["banner", "unsupported", "json", "yaml", "ebnf"]


def expand(pattern):
    brace = re.search(r"\{([^{}]*)\}", pattern)
    if brace:
        out_ = []
        for part in brace.group(1).replace(" ", "").replace("\n", "").split(","):
            out_ += expand(pattern[:brace.start()] + part + pattern[brace.end():])
        return out_
    return [pattern]


named = set()
prefixes = ("base_", "s1_", "s2_", "s3_", "s4_", "s5_", "s6_", "s7_", "s8_", "s9_", "r_", "r3_", "k14", "k15",
            "inc_", "valid_", "twin_", "chtfail_", "chtdrawn_", "fix_", "theme_")
body = record.split("## Candidates examined")[0]
for text in re.findall(r"`([^`]+)`", re.sub(r"(?ms)^```.*?^```$", "", record)):
    text = text.replace("\n", "")
    if not text.startswith(prefixes) or "*" in text:
        continue
    text = re.sub(r"@(light|dark)$", "", text)
    if "<theme>" in text or "<place>" in text:
        continue
    for variant in expand(text):
        if "<name>" in variant:
            continue
        for name in ([variant.replace("<kind>", k) for k in kinds] if "<kind>" in variant else [variant]):
            named.add(name)
for name in sorted(named):
    check(name in cases, f"case id named in the record: {name}")
print("case ids named and checked:", len(named))

# Corpus counts.
per = collections.Counter()
for case in cases.values():
    per[case["group"], case.get("kind") if case["group"] == "fail" else None] += 1
print("cases", len(cases), "renders", len(renders), dict(sorted((f"{g} {k}", n) for (g, k), n in per.items())))
words = collections.Counter()
for case in cases.values():
    if case["group"] == "drawn":
        start = next((re.search(r"@start([A-Za-z0-9]*)", l) for l in case["lines"] if "@start" in l), None)
        words[start.group(1) if start else "?"] += 1
print("drawn by start word", sum(words.values()), dict(words.most_common()))

# Each case of C-fail answered with its error picture, each of C-drawn with a drawing.
for key, render in renders.items():
    case = cases[key.rsplit("@", 1)[0]]
    if case["group"] == "fail":
        wanted = f"error picture {case.get('kind') or ''}".rstrip()
        check(render["truth"].startswith(wanted), f"{key}: engine drew {render['truth']}")
    elif case["group"] == "drawn":
        check(render["truth"] == "drawing", f"{key}: engine drew {render['truth']}")
    elif case["group"] in ("twin", "r3"):
        check(render["state"] == "rendered", f"{key}: page state {render['state']}")

# Facts over all pictures.
facts = collections.Counter()
attributes = collections.defaultdict(set)
for key, svg in pictures.items():
    group = cases[key.rsplit("@", 1)[0]]["group"]
    facts[group, "renders"] += 1
    bare = re.sub(r"<!\[CDATA\[|<!--|<script\b|<style\b", "\x00", svg)
    check("\x00" not in bare, f"{key}: comment, CDATA, script or style")
    check(re.findall(r"<\?([\w-]+)", svg) == ["plantuml-src"], f"{key}: not one plantuml-src instruction alone")
    check(svg.count("<defs") == 1 and "<defs/>" in svg, f"{key}: defs not single and empty")
    root = re.match(r"<svg\b[^>]*>", svg).group(0)
    names = re.findall(r'([\w:-]+)="', root)
    check(set(names) <= {"xmlns", "version", "viewBox", "width", "height", "style"}, f"{key}: root has {names}")
    if "style" in names:
        facts[group, "root style"] += 1
    for tag in re.findall(r"<[A-Za-z][^<>]*>", re.sub(r"<\?[^>]*\?>", "", svg)):
        for name in re.findall(r'\s(class|id|data-[\w-]+)="', tag):
            attributes[group].add(name)
for key in sorted(facts):
    print("fact", key, facts[key])
for group in sorted(attributes):
    print("data-*, class, id in", group, sorted(attributes[group]))

# Candidate table.
total = collections.Counter((r["kind"], r["family"], r["verdict"]) for r in rows)
print("kind and mark pairs", len(rows))
for kind in kinds:
    verdicts = collections.Counter(r["verdict"] for r in rows if r["kind"] == kind)
    print(" ", kind, dict(sorted(verdicts.items())))
    for family in dict.fromkeys(r["family"] for r in rows):
        print("   ", family, " / ".join(str(total[kind, family, v]) for v in ("fails R1", "fails R2", "fails R3")))
    print("    R3 survivors:", [r["mark"] for r in rows if r["kind"] == kind and r["verdict"] == "fails R3"])
check(all(r["verdict"].startswith("fails") for r in rows), "a candidate is not refuted")


def row(kind, mark):
    return next((r for r in rows if r["kind"] == kind and r["mark"] == mark), None)


def show(mark):
    for kind in kinds:
        r = row(kind, mark)
        print(f"  {mark} | {kind} | " + ("not carried" if r is None else
              f"{r['verdict']} | R1 {r['R1 lacking failure']} | R2 {r['R2 carrying drawing']}"))


for mark in sys.argv[1:]:
    show(mark)

repeat = json.loads((out / "repeat-and-export.json").read_text(encoding="utf-8"))
different = repeat["differentBetweenRuns"]
print("differ between runs", len(different), "theme banner",
      sum(1 for k in different if re.match(r"theme_.*_fail_banner@", k)),
      "other", [k for k in different if not re.match(r"theme_.*_fail_banner@", k)])
print({k: (v if not isinstance(v, (list, dict)) else str(v)[:300]) for k, v in repeat.items()
       if k != "differentBetweenRuns"})
# The record's figures against the computed ones.
flat = re.sub(r"\s+", " ", record)
shown = collections.Counter()
for key, render in renders.items():
    if key.endswith("@light"):
        case = cases[key.rsplit("@", 1)[0]]
        shown[case["group"], render["truth"].replace("error picture ", "")] += 1
failed = ", ".join(f"{name} {shown['fail', kind]}" for name, kind in
                   zip(("banner", "unsupported", "JSON", "YAML", "EBNF"), kinds))
total_fail = sum(n for (group, _), n in shown.items() if group == "fail")
drawn_count = shown["drawn", "drawing"]
check(f"| C-fail | **{total_fail}**: {failed} |" in flat, f"C-fail row: {total_fail} {failed}")
check(f"| C-drawn | **{drawn_count}**," in flat, f"C-drawn row: {drawn_count}")
check(f"{len(cases)} cases, {len(renders)} renders per run" in flat, "case and render counts")
check(f"cases {len(cases)}; renders per run {len(renders)}" in flat, "expected run line")
check(f"of {len(rows)} kind and mark pairs" in flat, "pair count")
totals_row = "| **all** | " + " | ".join(
    " / ".join(str(sum(1 for r in rows if r["kind"] == k and r["verdict"] == v))
               for v in ("fails R1", "fails R2", "fails R3")) for k in kinds) + " |"
check(totals_row in record, f"totals row: {totals_row}")
for family, label in (("root attributes", "root attributes"), ("data-*, class, id", "`data-*`, `class`, `id`"),
                      ("other attributes and style", "other attributes and style"),
                      ("comments and processing instructions", "comments and PIs"), ("defs", "`<defs>`"),
                      ("group structure and element order", "group structure and element order")):
    family_row = f"| {label} | " + " | ".join(
        " / ".join(str(total[k, family, v]) for v in ("fails R1", "fails R2", "fails R3")) for k in kinds) + " |"
    check(family_row in record, f"family row: {family_row}")
survivors = {k: sum(1 for r in rows if r["kind"] == k and r["verdict"] == "fails R3") for k in kinds}
check(f"| banner ({survivors['banner']}) |" in record and f"| unsupported ({survivors['unsupported']}) |" in record,
      f"survivors {survivors}")
check(f"{repeat['exportPictures']} pictures" in flat, "export picture count")
check(f"differ in {len(different)} of {len(renders)} renders" in flat, "differences between runs")
check(f"on {facts['fail', 'root style']} failed and {facts['drawn', 'root style']} drawn renders" in flat,
      "root style counts")
empty = sorted(i for i in cases if i.startswith("valid_explain_") and not re.search(
    r"<(text|rect|path|line|ellipse|polygon|image)\b", pictures[f"{i}@light"]))
check(empty == [f"valid_explain_{w}" for w in "chart gantt nwdiag packetdiag project salt wbs".split()],
      f"empty explain pictures: {empty}")
check(all(renders[f"{i}@{m}"]["state"] == "rendered" for i in cases if i.startswith("valid_explain_")
          for m in ("light", "dark")), "explain forms shown as rendered")
mismatched = {k for k, r in renders.items()
              if cases[k.rsplit("@", 1)[0]].get("expect") not in (None, "any", r["state"])}
listed = {line.split(" ", 1)[0] for line in (out / "mismatches.txt").read_text(encoding="utf-8").splitlines() if line}
check(mismatched == listed, f"mismatches.txt differs: {sorted(mismatched ^ listed)}")
named_in_table = set()
for line in record.split("## Listed cases the engine does not answer")[1].split("## ")[0].splitlines():
    for text in re.findall(r"`(k148[^`]+)`", line.split("|")[1] if line.startswith("|") else ""):
        named_in_table.update(expand(text))
check(named_in_table == {k.rsplit("@", 1)[0] for k in mismatched}, f"mismatch table names {sorted(named_in_table)}")
print("state other than expected:", len(mismatched), "renders of", len(named_in_table), "cases")


# What the record says beyond its figures.
def source(identifier):
    return "\n".join(cases[identifier]["lines"])


def without_pi(svg):
    return re.sub(r"<\?plantuml-src [^?]*\?>", "", svg)


def without_text(svg):
    return re.sub(r"(<text\b[^>]*>)[^<]*(</text>)", r"\1\2", svg)


def squash(value):
    return re.sub(r"\s+", "", value)


def written(key):
    return squash("".join(html.unescape(t) for t in re.findall(r"<text\b[^>]*>([^<]*)</text>", pictures[key])))


modes = ("light", "dark")
# The twins against the reference failures, and how they are written.
for kind in kinds:
    for mode in modes:
        twin, base = pictures[f"twin_{kind}@{mode}"], pictures[f"base_{kind}@{mode}"]
        check(without_text(without_pi(twin)) == without_text(without_pi(base)), f"twin_{kind}@{mode}: marks differ")
        check((without_pi(twin) == without_pi(base)) == (kind in ("json", "yaml", "ebnf")),
              f"twin_{kind}@{mode}: whole string but the PI")
    start = "@startmindmap" if kind in ("banner", "unsupported") else "@startcreole"
    check(cases[f"twin_{kind}"]["lines"][0] == start, f"twin_{kind}: start line")
    check(("<style>" in source(f"twin_{kind}")) == (kind in ("banner", "unsupported")), f"twin_{kind}: style block")
    check(("color:transparent" in source(f"twin_{kind}")) == (kind != "ebnf"), f"twin_{kind}: transparent text")
check("skinparam" in source("twin_unsupported"), "twin_unsupported: skinparam")
check([c for c in sorted(cases) if cases[c]["group"] == "twin"] == sorted(f"twin_{k}" for k in kinds), "twin cases")
for r in rows:
    if r["verdict"] == "fails R3":
        check(r["R3 carrying drawn source"].startswith(f"twin_{r['kind']}@"), f"survivor not carried by its twin: {r}")
# The pragma and its control.
with_pragma = cases["r3_pragma_interactive"]["lines"]
check([l for l in with_pragma if not l.startswith("!pragma svginteractive")] ==
      cases["r3_pragma_interactive_control"]["lines"], "pragma control source")
for mode in modes:
    a, b = (without_pi(pictures[f"r3_pragma_interactive{s}@{mode}"]) for s in ("", "_control"))
    number = r'data-source-line="(\d+)"'
    check(a != b and re.sub(number, "", a) == re.sub(number, "", b), f"pragma {mode}: more than the line numbers differ")
    pairs = list(zip(re.findall(number, a), re.findall(number, b)))
    check(bool(pairs) and all(int(x) == int(y) + 1 for x, y in pairs), f"pragma {mode}: numbers {pairs}")
    check(renders[f"r3_pragma_interactive_control@{mode}"]["state"] == "rendered", "control state")
# The S8 row on drawings that write a message.
messages = {"banner": "[From textarea (line 3) ]",
            "unsupported": "Diagram not supported by this release of PlantUML Sorry, but the following directive",
            "json": "Your data does not sound like JSON data", "yaml": "Your data does not sound like YAML data",
            "ebnf": "Syntax error!"}
places = ("json_value yaml_value title json_title note message salt creole mindmap_root wbs_root mainframe header "
          "footer legend caption comment terminal special ebnf_comment").split()
for kind in kinds:
    for place in places:
        check(not re.search(r"<style>|!theme|skinparam|!option", source(f"r_{place}_{kind}")),
              f"r_{place}_{kind} sets a style or theme")
themes = results["themes"]
check(len(themes) == 44, "theme count")
styled = [(f"r_style_{k}", k) for k in kinds] + [(f"r_style_ebnf_{k}", k) for k in kinds]
themed = [(f"theme_{t}_writes_{k}", k) for t in themes for k in kinds]
for identifier, kind in styled:
    lines = cases[identifier]["lines"]
    wanted = f"(* {messages[kind]} *)" if "_ebnf_" in identifier else f"title {messages[kind]}"
    check("<style>" in lines and wanted in lines, f"{identifier}: source")
for identifier, kind in themed:
    check(messages[kind] in source(identifier), f"{identifier}: source writes the message")
for identifier, kind in styled + themed:
    for mode in modes:
        key = f"{identifier}@{mode}"
        check(renders[key]["state"] == "rendered" and renders[key]["truth"] == "drawing", f"{key}: not a rendered drawing")
        check(written(key).count(squash(messages[kind])) == 1, f"{key}: message not written once")
print("styled renders", len(styled) * 2, "themed renders that write a message", len(themed) * 2)
for identifier, line in (("fix_15", "(* Syntax error! *)"), ("fix_16", "title Syntax error!")):
    check("<style>" in source(identifier) and line in source(identifier), f"{identifier}: style and message")
counted = json.loads((out / "counts.json").read_text(encoding="utf-8"))
for theme in themes:
    wanted = 9 if theme == "_none_" else 10
    check(counted[f"THEME-{theme} drawn"] == {"light": wanted, "dark": wanted}, f"drawn under {theme}")
# The C-drawn and R3 rows, the include cases.
by_word = (f"uml {words['uml'] + words['uml5']} (3 of them `uml5`), ebnf {words['ebnf'] + words['ebnf2']} (3 `ebnf2`), "
           f"json {words['json'] + words['json5']} (3 `json5`), yaml {words['yaml']}, "
           f"salt {words['salt'] + words['salt5']} (3 `salt5`), creole {words['creole']}, mindmap {words['mindmap']}, "
           f"wbs {words['wbs']}, yamlx {words['yamlx']};")
check(by_word in flat, f"C-drawn by word: {by_word}")
check(f"| R3 sources | {shown['r3', 'r3']}," in flat, f"R3 sources row: {shown['r3', 'r3']}")
check(f"JSON/YAML: {shown['fail', 'json'] + shown['fail', 'yaml']} failed cases per mode" in flat, "JSON/YAML count")
check(f"{repeat['exportBatches']} batches" in flat, "export batches")
check(sum(1 for i in cases if i.startswith("inc_")) == 18, "include cases")
# The seven listed cases the page recognises.
seven = sorted({k.rsplit("@", 1)[0] for k in mismatched})
check(seven == sorted(["k148d_banner", "k148f_banner", "k148f_unsupported", "k148k_banner"] +
                      [f"k148e_ebnf_{p}" for p in ("terminal", "title", "comment")]), f"the seven cases: {seven}")
signs = {"banner": r"\[From[^\[\]]*\(line\d+\)\]", "unsupported": "DiagramnotsupportedbythisreleaseofPlantUML",
         "ebnf": "Syntaxerror!"}
for identifier in seven:
    kind = cases[identifier]["kind"]
    for mode in modes:
        key = f"{identifier}@{mode}"
        check(renders[key]["state"] == "error", f"{key}: state")
        in_source = squash("\n".join(l for l in cases[identifier]["lines"] if not l.lstrip().startswith("'")))
        check(len(re.findall(signs[kind], written(key))) > len(re.findall(signs[kind], in_source)),
              f"{key}: message not written more often than the source")
# Outside the SVG.
both = ["_measureCanvas", "_measureCtx"]
probe_outside = json.loads((out / "outside.json").read_text(encoding="utf-8"))
check(sorted(e["id"] for e in probe_outside) == sorted(
    [f"base_{k}" for k in kinds] + ["k148c_empty_variable", "k148c_empty_log", "twin_banner", "twin_ebnf"] +
    [f"valid_{w}" for w in ("uml", "json", "yaml", "ebnf", "creole")]), "outside.json sources")
for e in probe_outside:
    check(e["callback"] == "onSuccess" and e["newGlobals"] == both, f"outside {e['id']}: {e}")
    wanted = ["error: [Log] [From textarea (line 3) ]"] if e["id"] == "k148c_empty_log" else []
    check(e["console"] == wanted, f"outside {e['id']} console: {e['console']}")
check(any(l.startswith("!log") for l in cases["k148c_empty_log"]["lines"]), "!log line")
kinds_outside = json.loads((out / "start-kinds-outside.json").read_text(encoding="utf-8"))
answers = dict(l.split("\t", 1) for l in (out / "start-kinds.txt").read_text(encoding="utf-8").splitlines()[1:])
check(sorted(e["id"] for e in kinds_outside) == sorted(f"k_{w}" for w in answers), "start kinds sources")
check(len(answers) == 78 and sum(1 for w in answers if w.startswith("explain")) == 29, "78 sources, 29 explain")
empty_explain = {f"explain{w}" for w in "chart gantt nwdiag packetdiag project salt wbs".split()}
tally = collections.Counter()
for e in kinds_outside:
    word = e["id"][2:]
    answer = answers[word]
    failed_call = answer.startswith("onError")
    check(e["mode"] == "light" and e["console"] == [], f"{e['id']}: mode or console")
    check(e["callback"] == ("onError" if failed_call else "onSuccess"), f"{e['id']}: callback")
    check(e["newGlobals"] == ([] if failed_call or word in empty_explain else both), f"{e['id']}: globals")
    tally[e["callback"], bool(e["newGlobals"])] += 1
    tally["unsupported picture"] += answer == "unsupported picture"
    if failed_call:
        explain = word.startswith("explain")
        check(("wip" if explain else "Unsupported diagram type") in answer, f"{e['id']}: {answer}")
        tally["onError explain" if explain else "onError plain"] += 1
check(tally == collections.Counter({("onSuccess", True): 49, ("onSuccess", False): 7, ("onError", False): 22,
                                    "unsupported picture": 31, "onError plain": 19, "onError explain": 3}),
      f"start kinds tally {tally}")
check(sorted(w for w in answers if answers[w].startswith("onError") and w.startswith("explain")) ==
      ["explaincreole", "explainjson", "explainyaml"], "explain onError words")
# The empty explain pictures of the start kinds run have the sources of the corpus cases checked above.
kinds_script = (here / "start-kinds.py").read_text(encoding="utf-8")
namespace = {}
exec(kinds_script[kinds_script.index("BODIES = {"):kinds_script.index('if sys.argv[1] == "sources":')], namespace)
for word in sorted(empty_explain):
    made = f"@start{word}\n{namespace['BODIES'][word]}\n@end{word}"
    check(made == source(f"valid_explain_{word[7:]}"), f"{word}: source differs from the corpus case")
print("quotes checked", quotes, "; failed checks", len(failures))
sys.exit(1 if failures else 0)
