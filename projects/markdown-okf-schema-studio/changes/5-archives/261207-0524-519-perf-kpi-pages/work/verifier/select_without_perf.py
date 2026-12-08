"""The shipped selection (head and base) on the real jobs and artifacts of one run, whole and without perf.

python -I select_without_perf.py <head select_e2e_run.py> <base select_e2e_run.py> <run id>
"""
import importlib.util
import json
import subprocess
import sys

sys.dont_write_bytecode = True
head_path, base_path, run_id = sys.argv[1:4]
api = f"repos/gsemet/markdown-okf-schema-studio/actions/runs/{run_id}"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def listed(path, key):
    return json.loads(subprocess.check_output(["gh", "api", f"{api}/{path}?per_page=100"], text=True))[key]


artifacts, jobs = listed("artifacts", "artifacts"), listed("jobs", "jobs")
without_artifact = [a for a in artifacts if not a["name"].startswith("e2e-perf-")]
without_job = [j for j in jobs if j["name"] != "perf"]
red_job = [dict(j, conclusion="failure") if j["name"] == "perf" else j for j in jobs]
for label, module in (("head", load("head_select", head_path)), ("base", load("base_select", base_path))):
    print(f"{label}: real artifacts -> {module.reports_artifact(artifacts)}")
    print(f"{label}: without e2e-perf -> {module.reports_artifact(without_artifact)}")
    for what, listing in (("real jobs", jobs), ("no perf job", without_job), ("red perf job", red_job)):
        print(f"{label}: {what} -> {module.jobs_problem(listing)}")
