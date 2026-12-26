"""C1: print the rights of each job of release.yml. C5: write the two step scripts to files."""

import sys
from pathlib import Path

import yaml

release = Path(sys.argv[1])
out = Path(sys.argv[2])
data = yaml.safe_load(release.read_text(encoding="utf-8"))
print("top-level permissions:", data["permissions"])
for name, job in data["jobs"].items():
    print(
        f"job {name}: permissions={job.get('permissions')} environment={job.get('environment')!r} "
        f"needs={job.get('needs')!r} if={job.get('if')!r} timeout={job.get('timeout-minutes')}"
    )
for job, step_name, target in (
    ("package", "Gather the release files", "gather.sh"),
    ("publish", "Check the files", "check.sh"),
):
    [step] = [s for s in data["jobs"][job]["steps"] if s.get("name") == step_name]
    (out / target).write_bytes(step["run"].encode("utf-8"))
    print(f"extracted {job} / {step_name} -> {target} env={step.get('env')}")
