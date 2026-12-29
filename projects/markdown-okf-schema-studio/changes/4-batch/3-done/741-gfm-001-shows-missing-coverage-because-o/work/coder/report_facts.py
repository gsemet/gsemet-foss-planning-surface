"""Facts of a requirements report (CR-741, evidence C1 and C2).

Usage: report_facts.py facts <report.json> <facts.json>
       report_facts.py compare <before-facts.json> <after-facts.json> <comparison.json>
"""

import json
import sys

PREFIX = "StRS-MDOKFSTUDIO-"
SIX = [PREFIX + n for n in ("GFM-001", "PREVIEW-001", "DELIV-002", "TRUST-005", "TRUST-006", "WORK-001")]
REPLACED = ("SwRS-MDOKFSTUDIO-GFM-004", "SwRS-MDOKFSTUDIO-GFM-012")


def read(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def write(path, data):
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        json.dump(data, handle, indent=2)
        handle.write("\n")
    print(json.dumps(data if "use_case_status" not in data else {k: v for k, v in data.items() if k != "use_case_status"}, indent=1))


def facts(report_path, out_path):
    report = read(report_path)
    use_cases = {r["id"]: r["stakeholder_test_coverage"] for r in report["requirements"] if r["tier"] == "StRS"}
    write(out_path, {
        "generated_at": report["generated_at"],
        "generated_by": report["generated_by"],
        "totals": report["totals"],
        "stakeholder_test_coverage": report["stakeholder_test_coverage"],
        "lifecycle": report["legacy"]["lifecycle"],
        "six_use_cases": {
            i: {
                "status": use_cases[i]["status"],
                "linked_swrs_not_covered": [s for s in use_cases[i]["linked_swrs"] if s["status"] != "covered"],
                "validation_tests": use_cases[i]["validation_tests"],
            }
            for i in SIX
        },
        "use_cases_linking_replaced_swrs": {
            i: [s["id"] for s in c["linked_swrs"] if s["id"] in REPLACED]
            for i, c in use_cases.items()
            if any(s["id"] in REPLACED for s in c["linked_swrs"])
        },
        "use_case_status": {i: c["status"] for i, c in sorted(use_cases.items())},
    })


def compare(before_path, after_path, out_path):
    before, after = read(before_path), read(after_path)
    old, new = before["use_case_status"], after["use_case_status"]
    changed = {
        i: [old.get(i), new.get(i)]
        for i in sorted(set(old) | set(new))
        if old.get(i) != new.get(i)
    }
    write(out_path, {
        "okfreq": [before["generated_by"]["version"], after["generated_by"]["version"]],
        "use_cases_covered": [
            "{covered}/{requirements}".format(**f["stakeholder_test_coverage"]) for f in (before, after)
        ],
        "requirements_total": [f["totals"]["requirements"] for f in (before, after)],
        "swrs_fully_traceable": [
            "{fully_traceable}/{coverage_target_requirements}".format(**f["totals"]) for f in (before, after)
        ],
        "status_changes": changed,
        "changed_are_exactly_the_six": sorted(changed) == sorted(SIX)
        and all(v == ["missing", "covered"] for v in changed.values()),
        "after_use_cases_linking_replaced_swrs": after["use_cases_linking_replaced_swrs"],
    })


if __name__ == "__main__":
    {"facts": facts, "compare": compare}[sys.argv[1]](*sys.argv[2:])
