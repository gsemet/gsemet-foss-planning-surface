"""Description pass: the posted body says that when no described machine has a free slot, no `take`
is due. Checked with and without an entry marked `main: yes`. Output: `desc-nomain.log`."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import flow  # noqa: E402
from flow import HERE, Case, check  # noqa: E402

tree = Path(sys.argv[1])
NO_MAIN = "environments:\n  - name: Mac\n    slots: 0\n"
WITH_MAIN = "environments:\n  - name: PC\n    main: yes\n    slots: 0\n  - name: Mac\n    slots: 0\n"
try:
    flow.setup(tree)
    shutil.copytree(flow.T, flow.P)
    for name, yaml in (("nomain", NO_MAIN), ("withmain", WITH_MAIN)):
        case = Case(name, tree, yaml)
        cid = case.open("a")[0]
        out = case.due()
        _, envs_out, _ = case.cli("environments")
        due = any(x.startswith("due: a free slot") for x in out)
        code, took, err = case.take(cid)
        print(name, "| environments:", envs_out, "| next:", [x[:110] for x in out],
              "| take exit", code, (err or took[:1]))
        if name == "nomain":
            check("no main marked, every described machine at 0 free: a take is still due", due, str(out))
            check("no main marked: the take on the main machine passes", code == 0, err)
        else:
            check("main marked, every described machine at 0 free: no take due", not due, str(out))
            check("main marked: the take is refused", code == 2, f"{code} {err}")
finally:
    (HERE / "desc-nomain.log").write_text("\n".join(flow.LOG) + "\n", encoding="utf-8")
    print(f"{sum(ok for _, ok, _ in flow.RESULTS)}/{len(flow.RESULTS)} passed")
