"""How often each local gate is recorded, and how often red (CR-580, 02-gates.md (c)). Read-only.

    python 02-gate-records.py --changes <project's changes folder> --data <log folder>

Reads the batch records and the merged CRs' STATUS.json (their `steps`) of batches 24 to 33, and
the kept gate logs as `measure.json` (01-measure.py) lists them. Writes `gate-records.md` (the
counts) and `gate-records.tsv` (one row per record) in the log folder. It writes batch, CR, gate,
time, head and result only: no text of a note.

What a record is:
- `just check`, `just eval-dry-run`, `just mod`: a note that starts `before ...:` or `after ...:`
  and states `just <gate>` followed by `pass`, `FAIL`, or a count of tests passed or failed. A
  note that states two gates gives two records. The same result of one gate at one head, noted
  twice, is one record.
- long gate: a `Long gate` step the CLI wrote with `pass` or `fail` (waived, exempt and stopped
  ones are no run).
A run that a note tells in other words (for example after a rebase) is no record: the CRs whose
other notes say a gate was red are listed apart.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

GATES = ("just check", "just eval-dry-run", "just mod", "long gate")
GROUPS = (("32 and 33", (32, 33)), ("24 to 31", tuple(range(24, 32))))
RECORD_NOTE = re.compile(r"(before|after)[^:]*:", re.I)
RESULT = re.compile(r"just (check|eval-dry-run|mod):? +(pass|fail|\d+ passed|\d+ failed)", re.I)
HEAD = re.compile(r"\b([0-9a-f]{7,40})\b")
OTHER_RED = re.compile(r"just (check|eval-dry-run)\b[^.;]{0,20}?\b(fails?|failed|red)\b", re.I)


def records_of(batch: int, cr: str, steps: list[dict]) -> tuple[list[dict], list[dict]]:
    """(gate records, red runs told in other words) of one CR."""
    steps = sorted((s for s in steps if s.get("at")), key=lambda s: s["at"])
    shipped = next((s["at"] for s in steps if s.get("name") == "Shipped"), None)
    found, other, seen = [], [], set()

    def add(gate: str, at: str, head: str, ok: bool) -> None:
        key = (gate, head, ok)
        if head and key in seen:
            return
        seen.add(key)
        found.append({"batch": batch, "cr": cr, "gate": gate, "at": at, "head": head, "ok": ok,
                      "before_ship": shipped is None or at <= shipped})

    for s in steps:
        name, note = s.get("name", ""), (s.get("note") or "").strip()
        head = (HEAD.search(note) or [None, ""])[1][:7]
        if name.startswith("Long gate"):
            if s.get("verdict") in ("pass", "fail"):
                found.append({"batch": batch, "cr": cr, "gate": "long gate", "at": s["at"],
                              "head": head, "ok": s["verdict"] == "pass",
                              "before_ship": shipped is None or s["at"] <= shipped})
            continue
        stated = RESULT.findall(note) if RECORD_NOTE.match(note) else []
        for gate, result in stated:
            add(f"just {gate.lower()}", s["at"], head, "pass" in result.lower())
        if not stated and not note.startswith("CI") and (m := OTHER_RED.search(note)):
            who = (re.match(r"r\d+ (coder|inspector|verifier)", note, re.I) or [None, ""])[1]
            other.append({"batch": batch, "cr": cr, "gate": f"just {m[1].lower()}",
                          "at": s["at"], "who": who.lower() or "not a worker's round note"})
    return found, other


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--changes", type=Path, required=True)
    p.add_argument("--data", type=Path, required=True)
    a = p.parse_args()
    records: list[dict] = []
    other: list[dict] = []
    for _, batches in GROUPS:
        for n in batches:
            record = json.loads(
                (a.changes / f"5-archives/batches/batch-{n}.json").read_text(encoding="utf-8"))
            for e in record["crs"]:
                status = a.changes / (e.get("archive") or "-") / "STATUS.json"
                if e["result"] != "merged" or not status.exists():
                    continue
                steps = json.loads(status.read_text(encoding="utf-8")).get("steps", [])
                got, said = records_of(n, e["cr"], steps)
                records += got
                other += said
    out = ["# Local gate records in the CR STATUS steps (02-gate-records.py)", "",
           "| gate | batches | records | red | before the CR's first ship | red of them |"
           " CRs with a red record |", "| --- | --- | ---: | ---: | ---: | ---: | --- |"]
    for gate in GATES:
        for label, batches in GROUPS:
            mine = [r for r in records if r["gate"] == gate and r["batch"] in batches]
            first = [r for r in mine if r["before_ship"]]
            red: dict[str, int] = {}
            for r in mine:
                if not r["ok"]:
                    red[r["cr"]] = red.get(r["cr"], 0) + 1
            names = ", ".join(f"{k} ({v})" for k, v in sorted(red.items())) or "-"
            out.append(f"| {gate} | {label} | {len(mine)} | {sum(red.values())} | {len(first)} |"
                       f" {sum(not r['ok'] for r in first)} | {names} |")
    out += ["", "Red runs told in other words by a note (not counted above):", "",
            "| batch | CR | gate | noted at | note of |", "| ---: | --- | --- | --- | --- |"]
    out += [f"| {r['batch']} | {r['cr']} | {r['gate']} | {r['at']} | {r['who']} |"
            for r in sorted(other, key=lambda r: (r["batch"], r["cr"], r["at"]))]
    measure = json.loads((a.data / "measure.json").read_text(encoding="utf-8"))
    out += ["", "Kept logs of a red `just check` or dry run (any role's run):", "",
            "| batch | CR | gate | log started (file time, approximate) | red test files |",
            "| ---: | --- | --- | --- | --- |"]
    for c in measure["crs"]:
        for g in c.get("gates", []):
            if g["kind"] != "long gate" and g["ok"] is False:
                out.append(f"| {c['batch']} | {c['cr']} | {g['kind']} | {g['start']} |"
                           f" {', '.join(g['failed']) or '-'} |")
    (a.data / "gate-records.md").write_text("\n".join(out) + "\n", encoding="utf-8",
                                            newline="\n")
    rows = ["batch\tcr\tgate\tat\thead\tresult\tbefore_first_ship"]
    rows += [f"{r['batch']}\t{r['cr']}\t{r['gate']}\t{r['at']}\t{r['head']}\t"
             f"{'pass' if r['ok'] else 'fail'}\t{'yes' if r['before_ship'] else 'no'}"
             for r in sorted(records, key=lambda r: (r["batch"], r["cr"], r["at"]))]
    (a.data / "gate-records.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8",
                                             newline="\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
