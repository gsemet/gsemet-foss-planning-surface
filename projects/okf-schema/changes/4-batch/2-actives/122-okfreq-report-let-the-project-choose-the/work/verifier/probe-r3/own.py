"""This project's own use cases, named in report_example, through the installed okfreq."""

import io
import re
import shutil
import subprocess
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parents[2] / "scratch" / "v3"
EXE = str(HERE / "v" / "Scripts" / "okfreq.exe")
TREE = "C:/Users/gaeta/Projets/okf-schema.worktrees/batch-03-CR-122"
OWN = HERE / "own"
shutil.rmtree(OWN, ignore_errors=True)
OWN.mkdir()
data = subprocess.run(["git", "-C", TREE, "archive", "0b9e655", "requirements", "src", "tests"],
                      capture_output=True, check=True).stdout
with tarfile.open(fileobj=io.BytesIO(data)) as tar:
    tar.extractall(OWN, filter="data")
subprocess.run(["git", "init", "-q", str(OWN)], check=True)
config = OWN / "requirements" / "config.yml"
base = "".join(line for line in config.read_text(encoding="utf-8").splitlines(keepends=True)
               if not line.startswith("report_example:"))
for number, ident in enumerate(["StRS-OKFSCHEMA-OKFREQ-001", "StRS-OKFSCHEMA-CORE-001"]):
    document = next((OWN / "requirements").rglob(ident + ".md")).read_text(encoding="utf-8")
    print(f"report_example: {ident} (front matter scenarios: {'scenarios:' in document}; "
          f"'#### Path' headings: {len(re.findall(r'^#### Path', document, re.M))}; "
          f"'### Scenario' headings: {len(re.findall(r'^### Scenario', document, re.M))})")
    config.write_text(f"{base}report_example: {ident}\n", encoding="utf-8", newline="\n")
    r = subprocess.run([EXE, "generate-report", str(OWN / "requirements"), "--html-site",
                        str(HERE / f"own-{number}")], capture_output=True, text=True,
                       encoding="utf-8")
    print(f"exit {r.returncode}; stderr: {r.stderr.strip()}")
