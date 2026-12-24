"""Parse both workflow files at HEAD and compare the macOS shards with origin/main's ci.yml."""

import subprocess
import sys

import yaml

REPO = sys.argv[1]


def load(ref, path):
    text = subprocess.run(
        ["git", "-C", REPO, "show", f"{ref}:{path}"],
        check=True, capture_output=True, encoding="utf-8",
    ).stdout
    return yaml.safe_load(text)


def runs(job, entry):
    """The steps one matrix entry runs, with `if` and `matrix.*` evaluated."""
    shard = entry.get("shard")
    rules = {None: True, "${{ !matrix.shard }}": not shard,
             "matrix.shard == 1": shard == 1, "matrix.shard": bool(shard)}
    out = []
    for step in job["steps"]:
        if not rules[step.get("if")]:
            continue
        step = {k: v for k, v in step.items() if k != "if"}
        if "run" in step:
            step["run"] = step["run"].replace("${{ matrix.shard }}", str(shard))
        out.append(step)
    return out


old = load("origin/main", ".github/workflows/ci.yml")
new = load("HEAD", ".github/workflows/ci.yml")
mac = load("HEAD", ".github/workflows/macos.yml")
print("parsed: ci.yml, macos.yml (HEAD), ci.yml (origin/main)")

entries = lambda wf: {e["label"]: e for e in wf["jobs"]["check"]["strategy"]["matrix"]["include"]}
old_e, new_e, mac_e = entries(old), entries(new), entries(mac)
print("old ci entries:", list(old_e))
print("new ci entries:", list(new_e))
print("macos entries: ", list(mac_e))
for label, entry in mac_e.items():
    before, after = runs(old["jobs"]["check"], old_e[label]), runs(mac["jobs"]["check"], entry)
    print(f"{label}: entry same={entry == old_e[label]} steps same={before == after} "
          f"({len(before)} before, {len(after)} after)")
    for step in after:
        print("    ", step.get("uses") or step["run"].strip().replace("\n", " ; "))
print("moved + kept == old:", {**new_e, **mac_e} == old_e)

strip = lambda job: {k: v for k, v in job.items() if k not in ("continue-on-error", "strategy")}
print("macos check job = old check job (all keys but strategy, continue-on-error):",
      strip(mac["jobs"]["check"]) == strip(old["jobs"]["check"]))
print("new ci check job = old (same keys):", strip(new["jobs"]["check"]) == strip(old["jobs"]["check"]))
print("continue-on-error old/new/macos:",
      *(wf["jobs"]["check"].get("continue-on-error") for wf in (old, new, mac)))
print("fail-fast old/new/macos:",
      *(wf["jobs"]["check"]["strategy"]["fail-fast"] for wf in (old, new, mac)))
others = [j for j in old["jobs"] if j != "check"]
print("other ci jobs unchanged:", {j: new["jobs"][j] == old["jobs"][j] for j in others},
      "job ids same:", list(old["jobs"]) == list(new["jobs"]))
# YAML 1.1 reads the `on` key as True.
print("macos name/triggers/jobs:", mac["name"], mac[True], list(mac["jobs"]))
print("ci triggers old/new:", old[True], new[True])
top = lambda wf: {k: v for k, v in wf.items() if k not in ("jobs", "name", True)}
print("top-level other keys old/new/macos:", top(old), top(new), top(mac))
