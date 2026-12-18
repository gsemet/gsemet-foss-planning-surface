"""Build the disposable bundle for the CR-120 verification: argv[1] is an empty folder."""
import sys
from pathlib import Path

from tests.scope_support import scoped_bundle
from tests.test_okfreq_acceptance_paths import STRS_1, STRS_2, SWRS_1, SWRS_2, _set_body, _set_fields, _scenarios
from tests.test_okfreq_html_report import STRS_BODY, _make, _marker_files, _retire

SWRS_3 = "SwRS-default-003"
dest = Path(sys.argv[1])
dest.mkdir(parents=True, exist_ok=True)
root = scoped_bundle(dest)
_marker_files(dest)
strs_1 = next(root.rglob(f"{STRS_1}.md"))
swrs_1 = next(root.rglob(f"{SWRS_1}.md"))
_set_fields(strs_1, scenarios=_scenarios("S1", "S2", "S3", "S4"))
_set_body(strs_1, STRS_BODY)
swrs_1.write_text(swrs_1.read_text(encoding="utf-8") + "\n- Known issue: Large files are slow.\n- Known issue: Tabs are not kept.\n", encoding="utf-8")
_set_fields(next(root.rglob(f"{SWRS_2}.md")), annotation_exemption=True, exemption_reason="declarative")
_retire(_make(root, "SwRS", "Old one", [STRS_2], scope="beta"), "superseded", superseded_by=SWRS_3)
_retire(_make(root, "StRS", "Old need", scope="gamma"), "deprecated")
(dest / "tests" / "test_extra.py").write_text("# @tests_req SwRS-default-001#S2\ndef test_two():\n    pass\n", encoding="utf-8")
_make(root, "SwRS", "Extra", [STRS_1], scope="alpha")
_make(root, "SwRS", "Another", [STRS_1], scope="alpha")
print(root)
