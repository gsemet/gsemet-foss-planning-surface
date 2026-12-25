"""The restacked base restarts a lost Driver by `take`: with environments described, a CR already
working on a machine of one slot is taken there again (its own slot does not refuse it), and a take
elsewhere without `--why` still gives the form. Output: `r4-restart.log`."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import flow  # noqa: E402
from flow import HERE, Case, check, envs  # noqa: E402

tree = Path(sys.argv[1])
try:
    case = Case("lost", tree, envs(mac=1))
    a, b = case.open("ab")
    code, _, err = case.away(a, "Mac")
    check("restart: a CR runs on the Mac, its one slot", code == 0, err)
    code, _, err = case.take(a, "--environment", "Mac", "--note", "resume: lost")
    check("restart: the same take there without --why is a usage error that gives the form",
          code == 1 and '--why "<reason>"' in err, f"{code} {err}")
    code, out, err = case.away(a, "Mac", "--note", "resume: lost", "--reclaim")
    check("restart: with --why it is taken there again, its own slot not counted against it",
          code == 0 and case.cr(a)["environment"] == "Mac", f"{code} {err} {out[:3]}")
    flow.refused(case, case.away(b, "Mac"), f"no slot on Mac for {b}: 1 of 1",
                 "restart: the Mac still takes no second CR")
finally:
    (HERE / "r4-restart.log").write_text("\n".join(flow.LOG) + "\n", encoding="utf-8")
    print(f"{sum(ok for _, ok, _ in flow.RESULTS)}/{len(flow.RESULTS)} passed")
