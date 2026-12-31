# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""scripts/web_narrow_audit.py, unchanged, with its throwaway folder named under the scratch folder.
argv: <checkout under audit> <name of the throwaway folder> <report>"""
import os
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, os.environ["CHECKOUT"] + "/scripts")  # the checkout whose tool is run
import web_narrow_audit as audit  # noqa: E402

checkout, name, report = sys.argv[1:]


def mkdtemp(prefix=None, **kw):
    (HERE / name).mkdir()
    return str(HERE / name)


tempfile.mkdtemp = mkdtemp
sys.argv = ["web_narrow_audit.py", "--widths", "375,600,760,900,1100", "--lang", "en", "--checkout", checkout, "--report", str(HERE / report)]
raise SystemExit(audit.main())
