"""What the median go-to-ready would have been in batch-33 with each lever. An estimate.

Usage: python 04-whatif.py <log folder>

Reads, in the log folder: measure.json (01-measure.py), partition.json (03-agents.py),
forge-jobs.json, forge-runs.json and forge-files.json (01-measure.py, 02-forge-ci.py) and
dry-run-cases-*.tsv (02-time-dry-run.py). Writes whatif.md there.

The method: partition.json cuts each CR's go-to-ready time into minutes by who was working and
what ran. A lever takes some of those minutes away, CR by CR; the median is taken again. It
supposes that a minute removed from the path is a minute off the CR (the steps of a CR follow
one another), which holds less where something else ran at the same time. Read each figure as an
estimate that leans high, not as a proven bound.

It also gives how far the first set holds when its gains fall short, and what the split of the web
UI and the board would take off the same CRs (02-gates.md).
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
SELECTED = 0.36
SHARDS, SETUP_MIN = 2, 1.5  # assumed for the CI lever: two shards, 1.5 min of setup in each
JOBS = 4  # dry-run cases at once
# the split (02-gates.md): the folders that would leave, and the share of the test time that could
# leave with them, by two rules (mostly of those areas; of nothing else)
SRC = "skills/chantier/scripts/cli/src/chantier/"
AREAS = tuple(SRC + a for a in ("clients/web/", "clients/tui/", "board/", "hub/", "writer/"))
MOVABLE = (0.265, 0.11)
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


def first_set() -> None:
    """The first set with all its gains, with 90 % of them, and without the untried parallel run."""
    def removed_by(keys: tuple[str, ...]) -> dict[str, float]:
        removed = {cr: 0.0 for cr in totals}
        done: set[str] = set()
        for key in keys:
            cut = next(c for k, _, c in LEVERS if k == key)
            removed = {cr: removed[cr] + cut(partition[cr], done) for cr in totals}
            done.add(key)
        return removed

    full = removed_by(("A1", "A2", "A4", "A6", "A3"))
    cases = (("every gain as computed", full),
             ("each CR gains 90 % of it", {cr: 0.9 * v for cr, v in full.items()}),
             ("without A4, the parallel dry run", removed_by(("A1", "A2", "A6", "A3"))))
    out.extend(["", "## How far the first set holds", "",
                f"Batch-33's median is {base:.2f} min; 30 % off it is {0.7 * base:.1f} min.", "",
                "| case | median go-to-ready | off the median |", "| --- | ---: | ---: |"])
    for name, removed in cases:
        m = median(removed)
        out.append(f"| {name} | {m:.1f} | {100 * (base - m) / base:.1f} % |")


def split() -> None:
    """What the split would take off batch-33's CRs, by what each CR's merged diff touched."""
    files = json.loads((data / "forge-files.json").read_text(encoding="utf-8"))
    prs = {c["cr"]: str(c["pr"]) for c in measure["crs"] if c["batch"] == 33 and c["cr"] in totals}
    def of_diff(paths: list[str]) -> str:
        src = [x for x in paths if x.startswith(SRC)]
        if not any(x.startswith(AREAS) for x in paths):
            return "touches none"
        if src and all(x.startswith(AREAS) for x in src):
            return "source changes in them only"
        return "both"

    kind = {cr: of_diff(files[prs[cr]]) for cr in totals}
    # the same CRs as "what the merged diffs touched" (02-analyse.py): batches 24 to 33
    wider = [of_diff(files[str(c["pr"])]) for c in measure["crs"]
             if c.get("pr") and str(c["pr"]) in files and c.get("kind") != "release"]
    jobs = json.loads((data / "forge-jobs.json").read_text(encoding="utf-8"))
    runs = json.loads((data / "forge-runs.json").read_text(encoding="utf-8"))
    green = []
    for r in runs:
        got = jobs.get(f"{r['databaseId']}/last")
        if r.get("event") != "pull_request" or not got or "batch-33/" not in r["headBranch"]:
            continue
        if len(got) >= 5 and all(j["conclusion"] == "success" for j in got):
            green.append({j["name"]: (when(j["completedAt"]) - when(j["startedAt"])).total_seconds()
                          / 60 for j in got})
    now = statistics.median(max(r.values()) for r in green)

    def ci_saved(keep: float, others: bool) -> float:
        """The share of the longest CI job saved when the check jobs run `keep` of their tests."""
        longest = []
        for r in green:
            left = [SETUP_MIN + max(0.0, d - SETUP_MIN) * keep if n.startswith("just check") else d
                    for n, d in r.items() if others or n.startswith("just check")]
            longest.append(max(left))
        return 1 - statistics.median(longest) / now

    def suite(p: dict[str, float]) -> float:
        return of(p, (*WORKERS, DRIVER), CHECK)

    def cut(cr: str, moved: float, wide: bool) -> float:
        p = partition[cr]
        if kind[cr] == "both":
            return 0.0
        only = kind[cr] != "touches none"
        keep = moved if only else 1 - moved
        gain = suite(p) * (1 - keep) + of(p, DRIVER, "CI wait") * ci_saved(keep, not only)
        if only and wide:
            gain += of(p, (*WORKERS, DRIVER), DRY) + of(p, (*WORKERS, DRIVER), LONG)
        return gain

    kinds = ("touches none", "source changes in them only", "both")
    out.extend(["", "## The split of the web UI and the board, on the same CRs", "",
                "CRs of batch-33 by what their merged diff touched: "
                + ", ".join(f"{k}: {sum(v == k for v in kind.values())}" for k in kinds) + ".",
                f"Mean minutes of whole test runs per CR: {statistics.mean(suite(partition[cr]) for cr in totals):.1f};"
                f" of CI wait: {statistics.mean(of(partition[cr], DRIVER, 'CI wait') for cr in totals):.1f}.",
                "A CR that touches none stops running the moved tests; a CR with source changes in"
                " those areas only runs the moved tests alone, in the new project; a CR that touches"
                " both gains nothing. The CI check jobs shrink the same way (same setup time as"
                " above), and for an 'only' CR the other jobs of this repository are supposed gone.",
                "",
                "| share of test time that moves | what is counted | mean min off per CR | median min"
                " off per CR | median go-to-ready | off the median |",
                "| ---: | --- | ---: | ---: | ---: | ---: |"])
    cases = [(s, wide) for s in MOVABLE for wide in (False, True)]
    for moved, wide in cases:
        each = {cr: cut(cr, moved, wide) for cr in totals}
        what = "tests and CI wait" + (
            ", and no dry run or long gate for an 'only' CR" if wide else "")
        m = median(each)
        out.append(f"| {100 * moved:.1f} % | {what} | {statistics.mean(each.values()):.1f} |"
                   f" {statistics.median(each.values()):.1f} | {m:.0f} | {base - m:.0f} min"
                   f" ({100 * (base - m) / base:.0f} %) |")
    # D4's measure: the part of a CR's gate and CI minutes that is those areas', whatever the CR
    # touches; then what the split takes off, against the same minutes
    def waited(p: dict[str, float]) -> float:
        """A CR's gate and CI minutes: every local gate run by anyone, and the Driver's CI wait."""
        return (sum(of(p, (*WORKERS, DRIVER), w) for w in (CHECK, NAMED, DRY, LONG))
                + of(p, DRIVER, "CI wait"))

    gate_ci = statistics.mean(waited(partition[cr]) for cr in totals)
    out.extend(["", f"A CR's gate and CI time: {gate_ci:.1f} min on average (every local gate run on"
                " its path, and the Driver's CI wait). Of it, what belongs to those areas (their"
                " part of the whole test runs and of the CI wait; their part of the dry run and of"
                " the long gate is not measured), and what the split takes off:", "",
                "| share of test time that moves | those areas' part: min | share of gate and CI time"
                " | taken off by the split: min | share of gate and CI time |",
                "| ---: | ---: | ---: | ---: | ---: |"])
    for moved in MOVABLE:
        part = statistics.mean(
            suite(partition[cr]) * moved
            + of(partition[cr], DRIVER, "CI wait") * ci_saved(1 - moved, True) for cr in totals)
        low, high = (statistics.mean(cut(cr, moved, wide) for cr in totals)
                     for wide in (False, True))
        out.append(f"| {100 * moved:.1f} % | {part:.1f} | {100 * part / gate_ci:.0f} % |"
                   f" {low:.1f} to {high:.1f} | {100 * low / gate_ci:.0f} to"
                   f" {100 * high / gate_ci:.0f} % |")
    targeted = next(c for k, _, c in LEVERS if k == "A2")
    by_kind = {k: statistics.mean(cut(cr, MOVABLE[0], True) for cr in totals if kind[cr] == k)
               for k in kinds}
    out.extend(["", f"By kind of CR, mean minutes off per CR, at {100 * MOVABLE[0]:.1f} % moved"
                " (all that is counted above), against the targeted run (A2):", "",
                "| kind of CR | CRs | the split | the targeted run |", "| --- | ---: | ---: | ---: |"])
    for k in kinds:
        mine = [cr for cr in totals if kind[cr] == k]
        out.append(f"| {k} | {len(mine)} |"
                   f" {statistics.mean(cut(cr, MOVABLE[0], True) for cr in mine):.1f} |"
                   f" {statistics.mean(targeted(partition[cr], set()) for cr in mine):.1f} |")
    mix = {k: wider.count(k) / len(wider) for k in kinds}
    targeted_mix = sum(
        mix[k] * statistics.mean(targeted(partition[cr], set()) for cr in totals if kind[cr] == k)
        for k in kinds)
    out.extend(["", f"Batch-33 had fewer CRs touching those areas than batches 24 to 33 together"
                f" ({len(wider)} CRs: " + ", ".join(f"{k}: {100 * mix[k]:.0f} %" for k in kinds)
                + "). With that mix and the means above, the split takes"
                f" {sum(mix[k] * by_kind[k] for k in kinds):.1f} min off a CR on average, and the"
                f" targeted run, weighted the same way, {targeted_mix:.1f} min; the mean of"
                f" an 'only' CR rests on {sum(v == kinds[1] for v in kind.values())} CRs."])
    out.extend(["", "The split's figures are not added to the program's: both cut the same test"
                " runs and CI minutes, so their sum would count minutes twice."])


stacked("The ranked program of 04-program.md, in its order",
        ("A1", "A6", "A2", "A5", "A3", "A4", "A7"))
stacked("Added one after another: the program that keeps every gate before the PR",
        ("A1", "A2", "A4", "A6", "A3"))
stacked("The same, with the two levers that move a gate off the machine",
        ("A1", "A2", "A4", "A6", "A3", "A5", "A7"))
first_set()
split()
(data / "whatif.md").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
print("\n".join(out))
