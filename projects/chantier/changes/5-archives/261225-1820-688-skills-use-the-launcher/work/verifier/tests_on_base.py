"""The head's changed test files run over the base's code, in a scratch copy under work/scratch."""

import os
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

WT, BASE, HEAD = sys.argv[1], sys.argv[2], sys.argv[3]
SCRATCH = Path(__file__).resolve().parent.parent / "scratch"
TREE = SCRATCH / "tests-on-base"
TESTS = "skills/chantier/scripts/cli/tests"
FILES = [
    "test_allow_rules.py",
    "test_cli_stop.py",
    "test_command_names.py",
    "test_help_topics.py",
    "test_launch_modes.py",
    "test_launcher.py",
    "test_plugin_files.py",
]


def unpack(rev: str, *paths: str) -> None:
    tar = SCRATCH / "tests-on-base.tar"
    subprocess.run(["git", "-C", WT, "archive", f"--output={tar}", rev, *paths], check=True)
    with tarfile.open(tar) as t:
        t.extractall(TREE, filter="tar")
    tar.unlink()


shutil.rmtree(TREE, ignore_errors=True)
TREE.mkdir(parents=True)
unpack(BASE)
unpack(HEAD, TESTS)
src = str(TREE / "skills/chantier/scripts/cli/src")
sys.path.insert(0, src)
os.environ["PYTHONPATH"] = src
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
sys.dont_write_bytecode = True
os.chdir(TREE)

import chantier  # noqa: E402
import pytest  # noqa: E402

print("chantier imported from the base copy:", Path(chantier.__file__).is_relative_to(TREE))
code = pytest.main(
    [f"{TESTS}/{f}" for f in FILES]
    + ["-q", "--continue-on-collection-errors", "-p", "no:cacheprovider", "--tb=line", "-rf", "--rootdir", str(TREE)]
)
print("pytest exit", int(code))
