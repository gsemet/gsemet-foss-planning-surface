"""Checks what evidence/signal-investigation.md states against the probe's results and the engine.

Usage, from the worktree root:  python -I -B <this file>
It prints one line per check that fails, then the figures the record quotes, then the number of
failures (exit status 1 if any).
"""
import collections
import csv
import gzip
import hashlib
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
    check(set(re.findall(r"<\?([\w-]+)", svg)) <= {"plantuml-src"}, f"{key}: another processing instruction")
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
print("quotes checked", quotes, "; failed checks", len(failures))
sys.exit(1 if failures else 0)
