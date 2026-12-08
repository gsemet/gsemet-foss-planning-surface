"""CI job timings, red CI jobs with the tests they name, and the files each PR changed. Read-only.

    python 02-forge-ci.py --code <code checkout> --data <log folder> --batches 24-33 [--files-only]

Needs `01-measure.py` run first (it caches the PR and run lists in the log folder). GET calls to
the forge through `gh` only. Writes `forge-jobs.json`, `forge-red.json` and `forge-files.json` in
the log folder: job names, times, results, test file names and repository paths, nothing else.
`gh pr list` gives 100 files of a PR at most and leaves out a closed one, so a CR's PR with 100
files or no list is read again, page by page. `--files-only` does the file lists alone.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def gh(code: Path, *args: str) -> str:
    return subprocess.run(["gh", *args], cwd=code, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", check=True).stdout


def jobs(code: Path, run: int, attempt: int | None) -> list[dict]:
    extra = ["--attempt", str(attempt)] if attempt else []
    got = json.loads(gh(code, "run", "view", str(run), *extra, "--json", "jobs"))
    return [{k: j.get(k) for k in ("name", "startedAt", "completedAt", "conclusion", "databaseId")}
            for j in got["jobs"]]


def failures(code: Path, run: int, attempt: int | None) -> dict:
    """What a red attempt's log names: failed test files, failed scenario units and checks."""
    extra = ["--attempt", str(attempt)] if attempt else []
    try:
        log = gh(code, "run", "view", str(run), *extra, "--log-failed")
    except subprocess.CalledProcessError:
        return {"read": False}
    log = re.sub(r"\x1b\[[0-9;]*m", "", log)
    by_job: dict[str, dict] = {}
    for line in log.splitlines():
        job, _, rest = line.partition("\t")
        found = by_job.setdefault(job, {"tests": set(), "units": set(), "other": set()})
        if m := re.search(r"\bFAILED [\w./-]*?(tests/[\w/]+\.py)::(\w+)", rest):
            found["tests"].add(f"{m[1]}::{m[2]}")
        elif m := re.search(r"\bFAIL(?:ED)?\s+([\w-]+) \((?:github|gitlab)\)", rest):
            found["units"].add(m[1])
        elif m := re.search(r"(ruff|mypy|biome|release-notes).{0,20}(error|fail)", rest, re.I):
            found["other"].add(m[1].lower())
        elif re.search(r"The operation was canceled|lost communication|timed out", rest):
            found["other"].add("cancelled or timed out")
    return {"read": True, "jobs": {j: {k: sorted(v) for k, v in f.items()}
                                   for j, f in by_job.items()}}


def complete_files(code: Path, data: Path) -> None:
    """The cached lists, made whole for every CR PR of measure.json."""
    path = data / "forge-files.json"
    if not path.exists():
        listed = json.loads(gh(code, "pr", "list", "--state", "merged", "--limit", "340",
                               "--json", "number,files"))
        have = {str(x["number"]): [f["path"] for f in x["files"]] for x in listed}
    else:
        have = json.loads(path.read_text(encoding="utf-8"))
    crs = json.loads((data / "measure.json").read_text(encoding="utf-8"))["crs"]
    again = sorted({str(c["pr"]) for c in crs if c.get("pr")
                    and len(have.get(str(c["pr"]), [])) in (0, 100)})
    for n in again:
        got = gh(code, "api", f"repos/{{owner}}/{{repo}}/pulls/{n}/files", "--paginate",
                 "--jq", ".[].filename")
        have[n] = got.splitlines()
    path.write_text(json.dumps(have), encoding="utf-8", newline="\n")
    print(f"PRs with files: {len(have)}; read page by page: "
          + (", ".join(f"{n} ({len(have[n])})" for n in again) or "none"))


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--code", type=Path, required=True)
    p.add_argument("--data", type=Path, required=True)
    p.add_argument("--batches", default="24-33")
    p.add_argument("--files-only", action="store_true")
    a = p.parse_args()
    if a.files_only:
        complete_files(a.code, a.data)
        return
    first, _, last = a.batches.partition("-")
    prefixes = tuple(f"chantier/batch-{n:02d}/" for n in range(int(first), int(last or first) + 1))
    runs = json.loads((a.data / "forge-runs.json").read_text(encoding="utf-8"))
    mine = [r for r in runs if r["headBranch"].startswith(prefixes) or r["headBranch"] == "main"]
    recent = ("chantier/batch-32/", "chantier/batch-33/")
    wanted: list[tuple[int, int | None]] = [
        (r["databaseId"], None) for r in mine
        if r["headBranch"].startswith(recent) or r["conclusion"] == "failure"]
    red: list[tuple[dict, int | None]] = []
    for r in mine:
        if r["conclusion"] == "failure":
            red.append((r, None))
        for attempt in range(1, r["attempt"]):  # the attempts a re-run replaced
            red.append((r, attempt))
            wanted.append((r["databaseId"], attempt))
    cache = a.data / "forge-jobs.json"
    have = json.loads(cache.read_text(encoding="utf-8")) if cache.exists() else {}
    todo = [(i, n) for i, n in wanted if f"{i}/{n or 'last'}" not in have]
    with ThreadPoolExecutor(6) as pool:
        for (i, n), got in zip(todo, pool.map(lambda w: jobs(a.code, *w), todo), strict=True):
            have[f"{i}/{n or 'last'}"] = got
    cache.write_text(json.dumps(have), encoding="utf-8", newline="\n")
    with ThreadPoolExecutor(4) as pool:
        said = list(pool.map(lambda w: failures(a.code, w[0]["databaseId"], w[1]), red))
    rows = [{"run": r["databaseId"], "attempt": n or r["attempt"], "branch": r["headBranch"],
             "head": r["headSha"][:7], "event": r["event"], "at": r["createdAt"],
             "jobs": [j["name"] for j in have[f"{r['databaseId']}/{n or 'last'}"]
                      if j["conclusion"] in ("failure", "cancelled", "timed_out")],
             "said": said_} for (r, n), said_ in zip(red, said, strict=True)]
    (a.data / "forge-red.json").write_text(json.dumps(rows, indent=1), encoding="utf-8",
                                           newline="\n")
    print(f"runs with jobs: {len(have)}; red attempts read: {len(rows)}")
    complete_files(a.code, a.data)


if __name__ == "__main__":
    main()
