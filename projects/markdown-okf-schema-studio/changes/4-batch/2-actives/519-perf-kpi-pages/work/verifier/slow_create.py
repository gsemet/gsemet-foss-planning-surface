"""Triple the commentCreate samples of copied launch files: python -I slow_create.py <perf folder copy>.

The shipped campaign then scores them against the shipped maximum, so kpi.json holds one KPI over it."""
import json
import os
import sys

runs = os.path.join(sys.argv[1], "runs")
for launch in (1, 2, 3):
    path = os.path.join(runs, f"run-{launch}.json")
    with open(path, encoding="utf-8") as reader:
        data = json.load(reader)
    series = data["interactions"]["commentCreate"]
    series["samples"] = [sample * 3 for sample in series["samples"]]
    with open(path, "w", encoding="utf-8") as writer:
        json.dump(data, writer)
    print(f"run-{launch}.json: {len(series['samples'])} commentCreate samples tripled")
