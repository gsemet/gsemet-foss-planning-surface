"""Verifier: the CR's new tests run against the sources of 43f2217 (they must fail there)."""

from __future__ import annotations

import subprocess
import sys

from probe_okfkb import CR, HEAD, SCRATCH, env

args = [
    str(HEAD / ".venv/Scripts/python.exe"),
    "-m",
    "pytest",
    "-p",
    "no:cacheprovider",
    "--no-cov",
    "-q",
    "-rfE",
    "--tb=no",
    f"--basetemp={SCRATCH / 't'}",
    "tests/test_kb_update_dry_run.py",
    "tests/test_unreadable_files.py::test_okfreq_unreadable_base_schema_is_refused_in_one_line",
    "tests/test_unreadable_files.py::test_okfreq_absent_base_schema_keeps_its_line",
]
which = subprocess.run(
    [args[0], "-c", "import okf_schema; print(okf_schema.__file__)"],
    env=env("base"),
    capture_output=True,
    text=True,
    cwd=str(HEAD),
).stdout.strip()
p = subprocess.run(args, env=env("base"), capture_output=True, cwd=str(HEAD))
text = "imported: " + which + "\n" + p.stdout.decode("utf-8", "replace") + p.stderr.decode("utf-8", "replace")
for form in (str(SCRATCH), SCRATCH.as_posix()):
    text = text.replace(form, "<scratch>")
text = text.replace("\r\n", "\n") + f"exit {p.returncode}\n"
(CR / "work/verifier/evidence/new-tests-on-base.txt").write_text(text, encoding="utf-8")
sys.stdout.reconfigure(encoding="utf-8")
print(text[-6000:])
