"""Run C2 and the before cases again, over a base export that holds the agent files."""
import sys
from pathlib import Path

import flow

head, base = Path(sys.argv[1]), Path(sys.argv[2])
try:
    for fn in (flow.c2, flow.before_new):
        fn(head, base)
finally:
    (flow.HERE / "flow-cases-c2.log").write_text("\n".join(flow.LOG) + "\n", encoding="utf-8")
    print(f"{sum(ok for _, ok, _ in flow.RESULTS)}/{len(flow.RESULTS)} passed")
