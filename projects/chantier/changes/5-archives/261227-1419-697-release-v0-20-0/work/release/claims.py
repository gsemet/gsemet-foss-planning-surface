import subprocess
from pathlib import Path


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, encoding="utf-8").stdout


RAILS = {"917a91ce": "C6", "76cc32c4": "J14", "72474399": "J1", "6911c7a0": "J1"}
rows, counts = [], {"scenario only": 0, "not exercised": 0}
for line in git("log", "--no-merges", "--format=%h %s", "v0.19.0..HEAD").splitlines():
    sha, subject = line.split(" ", 1)
    if not subject.startswith(("feat", "fix")):
        continue
    files = git("show", "--name-only", "--format=", sha).split()
    tests = [
        Path(f).name
        for f in files
        if (Path(f).name.startswith("test_") or f.startswith("scenario/")) and f.endswith(".py") and Path(f).exists()
    ]
    result = "scenario only" if tests else "not exercised"
    counts[result] += 1
    evidence = ", ".join(tests[:5]) + (f" and {len(tests) - 5} more" if len(tests) > 5 else "")
    board = any("/clients/web/" in f for f in files)
    if sha in RAILS:
        rail, campaign = RAILS[sha], "real-foreman"
    else:
        rail = "none: no row for the board, its hub, the pane or the live view" if board else "none: no row for this change"
        campaign = "no campaign"
    claim = subject.split(": ", 1)[1].replace("|", "\\|")
    rows.append(f"| {claim} | {sha} | {rail} | {campaign} | {result} | {evidence} |")

main = git("rev-parse", "--short=7", "origin/main").strip()
head = f"""# Claims of v0.20.0

Since v0.19.0, at {main} (origin/main). Runs: real-foreman-2026-12-27-run14.md.

One eval run: real-foreman, run 14, 2026-12-27, T3 Code, in stack mode, at commit 2bcd9780. It **does not count toward a release**: its audit exited 1 (494 of 495 checks; its report reads the failed check, J14, as an audit error), while its judge passed all 6 heads. No claim is therefore marked `exercised`. The table was written after the run, from the `feat:` and `fix:` commits since v0.19.0, the commits of the release's stack above origin/main included. A claim that a changed check of `just test` or `just scenario` proves is `scenario only`; its evidence names the test or scenario files the commit changed that are still in the tree (not each case). Every other claim is `not exercised`.

0 claims `exercised`, {counts["scenario only"]} `scenario only`, {counts["not exercised"]} `not exercised`.

| Claim | Commit | Rail | Can come up in | Result | Evidence |
| --- | --- | --- | --- | --- | --- |
"""
Path("evals/results/claims-v0.20.0.md").write_text(head + "\n".join(rows) + "\n", encoding="utf-8", newline="\n")
print(counts)
for r in rows:
    if "not exercised" in r:
        print(r[:200])
