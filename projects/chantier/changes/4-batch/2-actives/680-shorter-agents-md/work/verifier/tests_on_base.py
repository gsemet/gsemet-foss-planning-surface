"""CR-680 description pass: the CR's new and changed tests, run on the base's files.

usage: python tests_on_base.py <base tar> <empty folder> <worktree> <head sha>
The folder gets the base's files, then the head's four test files; only the folder is written.
"""

from __future__ import annotations

import subprocess
import sys
import tarfile
from pathlib import Path

tar, folder, worktree, head = sys.argv[1], Path(sys.argv[2]), sys.argv[3], sys.argv[4]
with tarfile.open(tar) as archive:
    archive.extractall(folder, filter="data")

tests = "skills/chantier/scripts/cli/tests/"
for name in ("test_card_homes.py", "test_help_topics.py", "test_launch_modes.py", "test_rules_pointers.py"):
    out = subprocess.run(["git", "-C", worktree, "show", f"{head}:{tests}{name}"], capture_output=True, check=True)
    (folder / tests / name).write_bytes(out.stdout)

wanted = (
    "test_card_homes.py::test_the_rules_name_the_configure_session_and_no_page_says_four_skills",
    "test_card_homes.py::test_an_eval_launch_is_a_sync_moment_and_its_build_check_the_one_uvx_exception",
    "test_launch_modes.py::test_the_shipped_docs_state_the_dev_mode_rule_and_the_checkout_build",
    "test_help_topics.py::test_agents_md_stays_short",
    "test_rules_pointers.py",
)
run = subprocess.run(
    ["uv", "run", "--no-sync", "--project", worktree, "python", "-B", "-m", "pytest", "-p", "no:cacheprovider",
     "-q", "--tb=no", "-rfE", "--rootdir", str(folder), *[str(folder / (tests + w)) for w in wanted]],
    capture_output=True, text=True, encoding="utf-8", cwd=folder,
)  # fmt: skip
print(f"pytest exit {run.returncode}")
for line in run.stdout.splitlines():
    if line.startswith(("FAILED", "ERROR")) or " passed" in line or " failed" in line:
        print(line.replace(str(folder), "<scratch>").replace(folder.as_posix(), "<scratch>")[:170])
