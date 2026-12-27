"""Throwaway: list which shipped bundles get a new code under the prototype.

Usage: python run_bundles.py <bundle> [<bundle> ...]
"""

import sys
from pathlib import Path

import proto_w25_w28 as proto

from okf_schema import validator as v

proto.pytest_configure(None)

for arg in sys.argv[1:]:
    root = Path(arg)
    try:
        report = v.validate_bundle(root)
    except Exception as exc:  # noqa: BLE001 - a listing tool
        print(f"{arg}: {type(exc).__name__}: {exc}"[:200])
        continue
    found = [f for f in report.warnings if f.code in proto.NEW]
    print(f"{arg}: {len(found)}")
    for f in found[:8]:
        print(f"    {f.code} {f.message}".replace(str(root.resolve()), "."))
