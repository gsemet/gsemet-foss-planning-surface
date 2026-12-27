"""Replay the steps of the red CI test with the CLI, at the head and at the base.

The test is tests/test_acceptance_okfreq.py
test_validate_and_report_expose_gaps_and_drift_before_delivery (skipped on Windows).
"""

from lib import *
import lib

lib.EVIDENCE = lib.HERE / "evidence" / "f43781d"
BASE = ["uvx", "--python", "3.12", "--from", str(SCRATCH / "b5"), "okfreq"]

for label, exe in (("base dbe32e4", BASE), ("head f43781d", None)):
    say(f"## {label}")
    proj = new_project("acc-" + label.split()[0])
    run(proj, "init", ".", exe=exe, show=False)
    set_config(proj, "strs_test_coverage_mode: linked-swrs\n",
               "strs_test_coverage_mode: linked-swrs-and-acceptance-paths\n")

    def new(tier, title, *extra):
        description = (f"When the {title} runs, the tool SHALL succeed." if tier == "swrs"
                       else f"The tool SHALL provide {title}.")
        run(proj, "new", tier, title, "--description", description, "--project", "demo",
            *extra, "--path", ".", exe=exe, show=False)

    new("strs", "readable reports", "--user-need", "Review.")
    new("strs", "importable data", "--user-need", "Import.")
    new("swrs", "export rows", "--derives-from", "StRS-default-001")
    new("swrs", "import rows", "--derives-from", "StRS-default-002")
    (proj / "src").mkdir()
    (proj / "tests").mkdir()
    (proj / "src" / "export.py").write_text(
        "# @implements_req SwRS-default-001\ndef export_rows() -> int:\n    return 1\n"
        "\n\n# @implements_req SwRS-default-099\ndef ghost() -> None: ...\n", encoding="utf-8")
    (proj / "tests" / "test_export.py").write_text(
        "# @tests_req SwRS-default-001#S1\ndef test_a(): ...\n\n\n"
        "# @tests_req SwRS-default-001#S2\ndef test_b(): ...\n\n\n"
        "# @accepts_req StRS-default-001#S1\ndef test_c(): ...\n", encoding="utf-8")
    run(proj, "update-coverage", ".", exe=exe, show=False)
    code, out = run(proj, "validate", ".", exe=exe, show=False)
    say(*[line[:200] for line in out.splitlines()
          if re.match(r"W0\d\d|\d+ requirements|Error", line)])
    say(f"[validate exit {code}]")
save("CI-replay")
