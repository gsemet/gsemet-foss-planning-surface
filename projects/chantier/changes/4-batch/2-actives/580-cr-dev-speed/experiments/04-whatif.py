"""What the median go-to-ready would have been in batch-33 with each lever. An estimate.

Usage: python 04-whatif.py <log folder>

Reads, in the log folder: measure.json (01-measure.py), partition.json (03-agents.py),
forge-jobs.json and forge-runs.json (01-measure.py, 02-forge-ci.py) and dry-run-cases-*.tsv
(02-time-dry-run.py). Writes whatif.md there.

The method: partition.json cuts each CR's go-to-ready time into minutes by who was working and
what ran. A lever takes some of those minutes away, CR by CR; the median is taken again. It
supposes that a minute removed from the path is a minute off the CR (the steps of a CR follow
one another), which holds less where something else ran at the same time. Read each figure as an
upper bound of that lever's gain.
"""

import json
import statistics
import sys
from datetime import datetime
from pathlib import Path

data = Path(sys.argv[1])
CHECK, NAMED, DRY, LONG = "just check or tests", "named tests", "eval-dry-run", "local long gate"
WORKERS = ("worker: coder", "worker: inspector", "worker: verifier", "worker: conflict resolver",
           "worker: debugger", "worker: investigator", "worker: description pass")
DRIVER = "Driver: "
# the mean share of the test time that the `imports` selection rule still runs (02-gates.md)
SELECTED = 0.35
SHARDS, SETUP_MIN = 2, 1.5  # assumed for the CI lever: two shards, 1.5 min of setup in each
JOBS = 4  # dry-run cases at once
# the cases that use a staged world another case builds (`run.clean()`, `run.t3()` in dry_run.py)
SHARED = ("clean", "stray-merge", "force-tag-push", "plain-merge", "audit-cos-prompt",
          "audit-qa-prompt", "audit-claim-call", "foreman-route-push", "audit-heredoc",
          "audit-stack-merge", "audit-cleanup", "t3code-clean", "t3code-host-mismatch",
          "t3code-force-push", "t3code-store-unreadable", "audit-cost-no-uv", "cost-scorecard")

partition = json.loads((data / "partition.json").read_text(encoding="utf-8"))
measure = json.loads((data / "measure.json").read_text(encoding="utf-8"))
totals = {c["cr"]: c["total"] for c in measure["crs"] if c["batch"] == 33 and c["cr"] in partition}


def when(text: str) -> datetime:
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def dry_run_cut() -> tuple[float, str]:
    """The share of the dry run's time saved by running its cases four at a time."""
    path = sorted(data.glob("dry-run-cases-*.tsv"))[-1]
    cases = [(n, float(s)) for n, s in
             (line.split("\t") for line in path.read_text(encoding="utf-8").split("\n") if line)]
    # the first case builds the base the others copy: kept alone, ahead of the rest
    first, rest = cases[0][1], sorted((s for _, s in cases[1:]), reverse=True)
    lanes = [0.0] * JOBS
    for s in rest:
        lanes[lanes.index(min(lanes))] += s
    total, parallel = first + sum(rest), first + max(lanes)
    together = sum(s for n, s in cases if n in SHARED)
    careful = [together] + [0.0] * (JOBS - 1)
    for s in sorted((s for n, s in cases if n not in SHARED), reverse=True):
        careful[careful.index(min(careful))] += s
    top = sorted(cases, key=lambda c: -c[1])[:5]
    said = (f"{len(cases)} cases, {total:.0f} s one after another, {parallel:.0f} s with the first"
            f" alone then {JOBS} at a time; slowest: "
            + ", ".join(f"{n} {s:.0f} s" for n, s in top) + f" ({path.name})")
    said += (f"; {max(careful):.0f} s when the {len(SHARED)} cases sharing a staged world stay in"
             f" one process. Saved share: {100 * (1 - max(careful) / total):.0f} %"
             f" in that careful case (used below), {100 * (1 - parallel / total):.0f} % if the base"
             " is staged once and shared")
    return 1 - max(careful) / total, said


def ci_cut() -> tuple[float, str]:
    """The share of a CI run's job time saved by cutting the Windows and macOS checks in two."""
    jobs = json.loads((data / "forge-jobs.json").read_text(encoding="utf-8"))
    runs = json.loads((data / "forge-runs.json").read_text(encoding="utf-8"))
    now, then = [], []
    for r in runs:
        got = jobs.get(f"{r['databaseId']}/last")
        if r.get("event") != "pull_request" or not got or "batch-33/" not in r["headBranch"]:
            continue
        if len(got) < 5 or any(j["conclusion"] != "success" for j in got):
            continue
        took = {j["name"]: (when(j["completedAt"]) - when(j["startedAt"])).total_seconds() / 60
                for j in got}
        cut = {n: SETUP_MIN + max(0.0, d - SETUP_MIN) / SHARDS
               if n.startswith("just check") and "ubuntu" not in n else d
               for n, d in took.items()}
        now.append(max(took.values()))
        then.append(max(cut.values()))
    a, b = statistics.median(now), statistics.median(then)
    return 1 - b / a, (f"{len(now)} green batch-33 PR runs: longest job {a:.1f} min today,"
                       f" {b:.1f} min with two shards")


def of(part: dict[str, float], who: tuple[str, ...] | str, what: str) -> float:
    names = who if isinstance(who, tuple) else (who,)
    return sum(v for k, v in part.items()
               if k.split("|")[1] == what and (k.split("|")[0] in names
                                               or (DRIVER in names and k.startswith(DRIVER))))


dry_share, dry_said = dry_run_cut()
ci_share, ci_said = ci_cut()
# (key, name, minutes of one CR it removes, given what the levers before it already removed)
LEVERS = [
    ("A1", "Workers run no eval-dry-run: the Driver's run and CI hold it",
     lambda p, done: of(p, WORKERS, DRY)),
    ("A2", "Workers test what they changed, not the whole suite",
     lambda p, done: of(p, WORKERS, CHECK) * (1 - SELECTED)),
    ("A3", "The local long gate runs once per CR, at the pushed head",
     lambda p, done: of(p, WORKERS, LONG)),
    ("A4", "The dry run runs its cases four at a time",
     lambda p, done: dry_share * (of(p, DRIVER, DRY)
                                  + (0 if "A1" in done else of(p, WORKERS, DRY)))
     if "A5" not in done else 0.0),
    ("A5", "No pre-push check or dry run by the Driver: CI is the gate",
     lambda p, done: of(p, DRIVER, CHECK) + of(p, DRIVER, DRY) * (1 - dry_share if "A4" in done
                                                                 else 1)),
    ("A6", "The Windows and macOS CI checks run in two shards",
     lambda p, done: ci_share * of(p, DRIVER, "CI wait")),
    ("A7", "The Windows long gate runs in CI, not on the machine",
     lambda p, done: of(p, DRIVER, LONG)),
]


def median(removed: dict[str, float]) -> float:
    return statistics.median(totals[cr] - removed[cr] for cr in totals)


base = statistics.median(totals.values())
out = [f"# What-if on batch-33: {len(totals)} CRs, median go-to-ready {base:.0f} min", "",
       f"Dry run: {dry_said}. ", "",
       f"CI: {ci_said} (assumed: {SHARDS} shards, {SETUP_MIN} min of setup in each). Saved share of"
       f" the CI wait: {100 * ci_share:.0f} %.", "",
       "## Each lever alone", "",
       "| lever | what | mean min off per CR | median min off per CR | median go-to-ready | off the"
       " median |", "| --- | --- | ---: | ---: | ---: | ---: |"]


def row(key: str, name: str, each: dict[str, float], removed: dict[str, float]) -> str:
    m = median(removed)
    return (f"| {key} | {name} | {statistics.mean(each.values()):.1f} |"
            f" {statistics.median(each.values()):.1f} | {m:.0f} | {base - m:.0f} min"
            f" ({100 * (base - m) / base:.0f} %) |")


for key, name, cut in LEVERS:
    each = {cr: cut(partition[cr], set()) for cr in totals}
    out.append(row(key, name, each, each))


def stacked(title: str, keys: tuple[str, ...]) -> None:
    out.extend(["", f"## {title}", "",
                "| lever | what | mean min off per CR | median min off per CR | median go-to-ready"
                " | off the median |", "| --- | --- | ---: | ---: | ---: | ---: |"])
    removed = {cr: 0.0 for cr in totals}
    done: set[str] = set()
    for key in keys:
        name, cut = next((n, c) for k, n, c in LEVERS if k == key)
        each = {cr: cut(partition[cr], done) for cr in totals}
        removed = {cr: removed[cr] + each[cr] for cr in totals}
        done.add(key)
        out.append(row(f"+ {key}", name, each, removed))


stacked("The ranked program of 04-program.md, in its order",
        ("A1", "A6", "A2", "A5", "A3", "A4", "A7"))
stacked("Added one after another: the program that keeps every gate before the PR",
        ("A1", "A2", "A4", "A6", "A3"))
stacked("The same, with the two levers that move a gate off the machine",
        ("A1", "A2", "A4", "A6", "A3", "A5", "A7"))
(data / "whatif.md").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
print("\n".join(out))
