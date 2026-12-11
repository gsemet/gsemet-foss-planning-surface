# Repository path: scripts/perf-complex-aggregate.py
# Pools the samples of several launches: python -I scripts/perf-complex-aggregate.py
# (reads out/reports/perf-complex/*.json; median and nearest-rank p95 of the pooled samples).
import json, math, pathlib, statistics, sys

folder = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "out/reports/perf-complex")
GROUPS = {
    "500k": ["500k-mix-1", "500k-mix-2", "500k-mix-3"],
    "2m open/scroll/select/comment": ["2m-mix-1", "2m-mix-2", "2m-mix-3"],
    "2m type/live": ["2m-mix-edit-4", "2m-mix-edit-5", "2m-mix-edit-6"],
    "2m diagrams": ["2m-diagrams-1", "2m-diagrams-2", "2m-diagrams-3"],
    "2m nesting": ["2m-nesting-1", "2m-nesting-2", "2m-nesting-3"],
    "2m comments": ["2m-comments-1", "2m-comments-2", "2m-comments-3"],
}
KEYS = [("open", "firstContent"), ("open", "complete"), ("scroll", "wheelToFrame"), ("select", "releaseToButton"),
        ("comment", "buttonToBox"), ("comment", "saveToHighlight"), ("type", "editModeToggle"), ("type", "blockOpen"),
        ("type", "keyToCharacter"), ("type", "commitToRender"), ("live", "keyToPreview")]

for group, names in GROUPS.items():
    reports = [json.loads(path.read_text(encoding="utf-8-sig")) for name in names
               if (path := folder / f"{name}.json").exists()]
    print(f"== {group} ({len(reports)} launches)")
    for journey, key in KEYS:
        samples = []
        for report in reports:
            value = report.get(journey, {}).get(key)
            if isinstance(value, dict):
                samples += value["samples"]
            elif value:
                samples += [item for item in value if item > 0]
        if samples:
            ordered = sorted(samples)
            p95 = ordered[math.ceil(0.95 * len(ordered)) - 1]
            print(f"  {journey}.{key}: median {statistics.median(ordered):.0f} p95 {p95:.0f} "
                  f"min {ordered[0]:.0f} max {ordered[-1]:.0f} n={len(ordered)}")
    failed = [(report["run"].get("output"), journey) for report in reports for journey, value in report.items()
              if isinstance(value, dict) and "failed" in value]
    if failed:
        print("  failed:", failed)
