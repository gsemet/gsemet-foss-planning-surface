"""Before and after: the same prepared project, at the base and at the head."""

import os
import subprocess

from probe_common import (
    PYTHON,
    SCRATCH,
    TREE,
    check,
    copy,
    new_project,
    ok,
    run,
    save,
    say,
    snapshot,
)

BASE = "c8af6817f063ce8edfec02a8144e4f08b8137434"
BEFORE_SRC = SCRATCH / "before" / "src"
RUN = [str(PYTHON), "-c", "from okf_schema.okfreq.cli import okfreq; okfreq(prog_name='okfreq')"]
ENV = {"PYTHONPATH": str(BEFORE_SRC)}

where = subprocess.run(
    [str(PYTHON), "-c", "import okf_schema, sys; print(okf_schema.__file__)"],
    env={**os.environ, **ENV, "PYTHONDONTWRITEBYTECODE": "1"},
    capture_output=True,
    text=True,
    check=True,
).stdout.strip()
check("the before run imports the base sources", where.startswith(str(BEFORE_SRC)), where)

project = new_project("before/project")
ok(project, "new", "strs", "Users export data", "--scope", "core", "--project", "DEMO",
   "--description", "When asked, the tool SHALL export.", "--user-need", "Users need it.")
ok(project, "new", "swrs", "The export writes CSV", "--scope", "core", "--project", "DEMO",
   "--description", "When asked, the tool SHALL write CSV.", "--derives-from", "StRS-DEMO-CORE-001")
ok(project, "archive", "SwRS-DEMO-CORE-001", "--yes")
after = copy(project, "before/project-after")

say(f"--- before: base {BASE}")
start = snapshot(project)
usage = run(project, "--help", env=ENV, cmd=RUN)
check("base: purge is not in the command list", " purge " not in usage.stdout)
result = run(project, "purge", env=ENV, cmd=RUN)
check("base: okfreq purge is an unknown command", result.returncode == 2 and "No such command 'purge'" in result.stderr)
result = run(project, "retire", "SwRS-DEMO-CORE-001", "--yes", env=ENV, cmd=RUN)
check("base: retire refuses the deprecated requirement", result.returncode != 0)
check("base: the project is unchanged", snapshot(project) == start)

say(f"--- after: head (worktree {TREE.name})")
usage = run(after, "--help")
check("head: purge is in the command list", any(line.strip().startswith("purge") for line in usage.stdout.splitlines()))
result = run(after, "purge")
check("head: the preview names the deprecated requirement", result.returncode == 0 and "SwRS-DEMO-CORE-001 (deprecated, no replacement)" in result.stdout)
result = run(after, "purge", "--yes")
check("head: --yes deletes it", result.returncode == 0 and not list(after.rglob("SwRS-DEMO-CORE-001.md")))
save("before-after-transcript.log")
