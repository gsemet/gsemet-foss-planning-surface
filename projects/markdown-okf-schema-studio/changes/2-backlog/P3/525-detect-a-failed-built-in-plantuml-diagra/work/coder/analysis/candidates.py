"""One line per candidate mark and kind, from the probe's analysis.json.

Usage: python -I -B candidates.py <results folder> <out tsv>

Columns: kind, candidate family, mark, verdict, R1 (a failed picture that lacks the mark), R2 (a
C-drawn picture that carries it), R3 (a drawn twin or R3 case that carries it). "pass" in a column
means no such case in the corpus. The verdict names the first criterion a case refutes.
"""
import json
import pathlib
import sys

results = pathlib.Path(sys.argv[1])
analysis = json.loads((results / "analysis.json").read_text(encoding="utf-8"))
rows = ["kind\tfamily\tmark\tverdict\tR1 lacking failure\tR2 carrying drawing\tR3 carrying drawn source"]
totals = {}
for kind in ("banner", "unsupported", "json", "yaml", "ebnf"):
    for candidate in analysis[kind]["candidates"]:
        lacking, drawing, written = candidate["failsR1"], candidate["failsR2"], candidate["writtenByImitation"]
        verdict = "fails R1" if lacking else "fails R2" if drawing else "fails R3" if written else "NOT REFUTED"
        mark = candidate["mark"].replace("\\", "\\\\").replace("\t", "\\t").replace("\r", "\\r").replace("\n", "\\n")
        rows.append("\t".join([kind, candidate["group"], mark, verdict, lacking or "pass", drawing or "pass", written or "pass"]))
        totals[(kind, verdict)] = totals.get((kind, verdict), 0) + 1
pathlib.Path(sys.argv[2]).write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
for key, count in sorted(totals.items()):
    print(*key, count, sep="\t")
