# Does the base (pre-split-into-three) selection accept the reports of a three-part run?
import json, subprocess, sys, importlib.util
spec = importlib.util.spec_from_file_location("old", sys.argv[1]); old = importlib.util.module_from_spec(spec); sys.modules["old"] = old; spec.loader.exec_module(old)
def api(p): return json.loads(subprocess.check_output(["gh", "api", p], text=True))
base = "repos/gsemet/markdown-okf-schema-studio/actions/runs/47692771922"
run = api(base); jobs = api(base + "/jobs?per_page=100")["jobs"]; arts = api(base + "/artifacts?per_page=100")["artifacts"]
print("run", run["head_sha"][:7], run["event"], run["conclusion"])
print("integration jobs", sorted(j["name"] for j in jobs if j["name"].startswith("integration")))
print("integration artifacts", sorted(a["name"] for a in arts if "integration" in a["name"]))
print("old jobs_problem:", old.jobs_problem(jobs))
print("old run_reports:", old.run_reports(jobs, arts))
print("old validate_run:", old.validate_run(run, run["head_sha"], lambda _: jobs, lambda _: arts))
