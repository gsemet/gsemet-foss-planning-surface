"""Compare .github/workflows/ci.yml at HEAD with the CR's base; run in the worktree."""

import subprocess

import yaml

BASE = "chantier/batch-34/cr-587-leave-the-eval-dry-run-to-the-driver-s-p"


def load(ref):
    out = subprocess.run(
        ["git", "show", f"{ref}:.github/workflows/ci.yml"],
        capture_output=True,
        check=True,
        encoding="utf-8",
    ).stdout
    return yaml.safe_load(out)


head, base = load("HEAD"), load(BASE)
print("jobs base:", list(base["jobs"]))
print("jobs head:", list(head["jobs"]))
# YAML 1.1 reads the key `on` as True.
print("events:", head.get(True), "| same as base:", head.get(True) == base.get(True))
print("top-level keys other than jobs same:", {k: v for k, v in head.items() if k != "jobs"} == {k: v for k, v in base.items() if k != "jobs"})
print("every base job unchanged:", all(head["jobs"][k] == v for k, v in base["jobs"].items()))
dry = [j for j in head["jobs"].values() if str(j.get("name", "")).startswith("just eval-dry-run")]
for job in dry:
    print(job["name"], "| runs-on", job["runs-on"], "| keys", sorted(job), "| continue-on-error anywhere:",
          "continue-on-error" in job or any("continue-on-error" in s for s in job["steps"]))
print("both dry-run jobs have identical steps:", len(dry) == 2 and dry[0]["steps"] == dry[1]["steps"])
for step in dry[-1]["steps"]:
    print("  ", step)
