"""Use cases covered as the site home counts them: okfreq's own rule, retired behaviours left out.

Usage: covered.py <requirements-report.json of a CI run>...
"""

import json
import sys

from okf_schema.okfreq.html_model import use_case_tested

for source in sys.argv[1:]:
    report = json.load(open(source, encoding="utf-8"))
    records = report["requirements"]
    records = list(records.values()) if isinstance(records, dict) else records

    def lifecycle(record):
        return (record.get("frontmatter") or {}).get("req_lifecycle")

    def coverage(record):
        return record.get("stakeholder_test_coverage") or record.get("coverage", {}).get("stakeholder_test_coverage")

    retired = {r["id"] for r in records if lifecycle(r) in ("deprecated", "superseded")}
    use_cases = [r for r in records if r["id"].startswith("StRS") and r["id"] not in retired]
    missing = [r["id"] for r in use_cases if not use_case_tested(coverage(r), retired)]
    held = {r["id"]: coverage(r) for r in use_cases}
    exempt = {i: [c["id"] for c in held[i]["linked_swrs"] if c["status"] == "exempt" or c["id"] not in retired and c["status"] != "covered"] for i in missing}
    print(source.split("scratch/verifier/")[-1])
    print(f"  retired requirements: {len(retired)}; mode: {held[use_cases[0]['id']]['mode']}")
    print(f"  use cases covered: {len(use_cases) - len(missing)}/{len(use_cases)}; not covered, with the behaviours that are not 'covered': {exempt}")
