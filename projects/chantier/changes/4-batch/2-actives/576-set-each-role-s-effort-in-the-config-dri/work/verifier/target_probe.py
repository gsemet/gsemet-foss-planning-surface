"""Verifier: `target_probe.py <worktree> <results json>...`: judge the worker-effort target on real results."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]) / "evals" / "kit"))
import cost_scorecard as cs

targets = {t["id"]: t for t in json.loads(cs.TARGETS.read_text(encoding="utf-8"))["targets"]}
for name in sys.argv[2:]:
    results = json.loads(Path(name).read_text(encoding="utf-8"))
    for key in ("driver-effort", "worker-effort"):
        print(Path(name).name, results["host"], key, *cs.judge_target(targets[key], results, []))
for host, effort in (("claude", "medium"), ("claude", "high"), ("t3code", "high"), ("t3code", "medium"), ("copilot", "medium")):
    planted = {"host": host, "figures": {"roles": {"coder": {"effort": {effort: 2}}, "cr-driver": {"effort": {"low": 1}}}}}
    print("planted", host, effort, *cs.judge_target(targets["worker-effort"], planted, []))
