"""Which scenario units start the surface server, read from scenario/run_scenario.py.

Usage: python 02-scenario-units.py <checkout> <log folder>

A case "starts the server" when its function, or a function it calls in that file, builds a
`BoardProc` (a `chantier serve` process) or runs the CLI's `webui`. A watcher can start a server
too; cases that run `watch` without either are listed apart. Reads the source only. The unit
seconds are the medians of the kept local long gate logs, from gates-figures.md.
"""

import ast
import re
import sys
from pathlib import Path

checkout, data = Path(sys.argv[1]), Path(sys.argv[2])
tree = ast.parse((checkout / "scenario" / "run_scenario.py").read_text(encoding="utf-8"))
# top-level functions only: a class (the test world) names the server for every case that uses it
functions = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
units = cases = None
for node in tree.body:
    if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
        if node.targets[0].id == "UNITS":
            units = ast.literal_eval(node.value)
        if node.targets[0].id == "CASES":
            cases = {ast.literal_eval(k): v.id for k, v in zip(node.value.keys, node.value.values)
                     if isinstance(v, ast.Name)}


def reach(name: str, seen: set[str]) -> set[str]:
    if name in seen or name not in functions:
        return seen
    seen.add(name)
    for node in ast.walk(functions[name]):
        if isinstance(node, ast.Name) and node.id in functions:
            reach(node.id, seen)
    return seen


def marks(name: str) -> set[str]:
    found = set()
    for part in reach((cases or {}).get(name, name), set()):
        for node in ast.walk(functions[part]):
            if isinstance(node, ast.Name) and node.id == "BoardProc":
                found.add("server")
            if isinstance(node, ast.Constant) and node.value in ("webui", "watch"):
                found.add("server" if node.value == "webui" else "watch")
    return found


seconds = {}
for line in (data / "gates-figures.md").read_text(encoding="utf-8").split("\n"):
    got = re.match(r"\| ([a-z-]+) \| \d+ \| (\d+) \|", line)
    if got:
        seconds[got.group(1)] = int(got.group(2))

out = ["| unit | median s | cases | cases that start the server | cases that only run `watch` |",
       "| --- | ---: | ---: | --- | --- |"]
with_server = 0
for unit, (_, _, names) in units.items():
    server = [n for n in names if "server" in marks(n)]
    watch = [n for n in names if marks(n) == {"watch"}]
    if server:
        with_server += seconds[unit]
    out.append(f"| {unit} | {seconds[unit]} | {len(names)} | {', '.join(server) or '-'} | "
               f"{', '.join(watch) or '-'} |")
total = sum(seconds[u] for u in units)
count = sum(1 for _, (_, _, names) in units.items() if any("server" in marks(n) for n in names))
out += ["", f"{count} of {len(units)} units start the server: {with_server} s of {total} s of unit "
        f"time ({100 * with_server / total:.0f} %)."]
(data / "scenario-units.md").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
print("\n".join(out))
