"""Rewrite verify.md for the delta pass bac9373 -> f062ed3, keeping each earlier proof."""

import re
from pathlib import Path

path = Path(__file__).resolve().parent.parent / "verify.md"
old = path.read_text(encoding="utf-8")
claims = old.split("## Claims\n", 1)[1].split("## Extra checks asked in the prompt\n", 1)[0]
extra = old.split("## Extra checks asked in the prompt\n", 1)[1].split("## Observation", 1)[0]

HEAD = "f062ed398dce8412637c97465fc09799093bf5e9"
EARLIER = "bac9373253cdf734b307130ab0e9c21c6834cfd9"
CARRY = "carried from bac9373: the interdiff rewords one docs paragraph and one log.md decision, "
REASONS = {
    "C1": "no code, test or config moved",
    "C2": "no code, test or config moved",
    "C3": "no code, test or config moved",
    "C4": "no code, test or config moved",
    "C5": "no code, test or config moved",
    "C6": "no code, test or config moved",
    "C7": "no code, test or config moved",
    "C8": "no code, test or config moved",
    "C9": "no code moved",
    "C10": "not requirements/config.yml, a requirement or a marker",
    "C11": "no file under skills/ moved",
    "C12": "no file under skills/ moved",
    "C13": "no file under examples/ and no code moved",
}

kept = []
for block in re.split(r"(?m)^(?=C\d+ PASS\.)", claims.strip()):
    if not block.strip():
        continue
    ident = block.split(" ", 1)[0]
    if ident in REASONS:
        lead = f"{ident} PASS, {CARRY}{REASONS[ident]}. Judged at bac9373."
        kept.append(block.replace(f"{ident} PASS.", lead, 1).rstrip())

C14 = (
    "C14 PASS. Judged at f062ed3. The interdiff touches "
    "docs/source/reference/okfreq-configuration.md:103-104 only among the documents this claim "
    "reads; grep of W006|missing_markers there still gives lines 89, 184, 187, 190, 193, "
    "195-197, none inside the hunk. gates/20261226-230723.log:4119-4125: "
    "tests/test_public_specs.py rec-invalid-missing-markers, -error and -unknown PASSED. The other "
    "documents and specification pages: carried from bac9373, unchanged."
)
C15 = (
    "C15 PASS. Judged at f062ed3 (requirements/tiers/log.md moved). gates/20261226-230723.log, "
    "`just preflight`: line 12 `okfreq lint requirements --check --check-links --project-root .` "
    "-> `0 indexes would change`, `0 requirement OKF projections would change`; line 15 "
    "`okfreq update-coverage requirements --check` -> `0 files would change`; line 5449 "
    "`result: pass at f062ed398dce8412637c97465fc09799093bf5e9`. `git status --porcelain` after "
    "-> empty, so no generated diff is left. Scenario links: carried from bac9373, no test moved."
)

head_block = f"""# CR-127 verification: VERIFIED

Head: {HEAD}
open: none (C1 to C13 carried from bac9373, C14 and C15 judged again; base fde135f; PR 107 open at this head)
Note, not a claim: the reworded sentence does not cover an absent outside folder (see "Observation").
"""

common = f"""## Common facts

- Delta pass: `git log {EARLIER[:7]}..HEAD` -> one commit, f062ed3; `git diff {EARLIER} {HEAD}` -> two hunks, docs/source/reference/okfreq-configuration.md and requirements/tiers/log.md.
- `git rev-parse HEAD` -> {HEAD}; `git status --porcelain` -> empty; `sha256sum uv.lock` -> 41f8e8697169dcb40f09b10a8bcdf1b39256c483763757f14869bcda164cbf1b, unchanged.
- Long gate, cited and not rerun: `gates/20261226-230723.log`, first line `gate CR-127 branch chantier/batch-03/cr-127-okfreq-warn-on-missing-markers-and-a-dee head {HEAD}`, `2527 passed, 16 skipped`, last line `result: pass at {HEAD}`. `handoff CR-127` -> `[x] long gate passed`.
- CI: `gh pr view 107 --json state,headRefOid,statusCheckRollup` -> OPEN, f062ed3..., `[]`. No check is listed at this head.
- No image was captured.
"""

interdiff = """## The reworded sentence (f062ed3)

verifier/p6.py, real `okfreq` at f062ed3, disposable project with one StRS and one SwRS, both scope lists set to an absolute folder outside the project:

- existing folder holding the markers: `trace --json` -> `scope default: a folder of source_dirs outside the project is not scanned` and the same for test_dirs, no path; `update-coverage` -> 2 files updated, no document under tiers/ holds the folder. The new wording holds. PASS.
- absent folder: `update-coverage` -> 0 files updated, no document holds it (holds); `trace --json` -> `scope default: missing directory <scratch>/p6-absent`, the full path (core.py:2287). See "Observation".
"""

observation = """## Observation (outside the claims, no verdict effect)

- "The scan warning, in the `warnings` of `okfreq trace --json`, names no path" (okfreq-configuration.md:103-104, log.md:19) is true of the not-scanned warning; an absolute outside folder that does not exist gives the `missing directory` warning with its full path (p6.py above). It is listed under Known gaps in work/pr-body.md.
- The earlier remark on the JSON report is answered in the docs: they no longer say that no report receives such a path. The JSON report still copies the configured scopes (seen at bac9373, carried: no code moved).
"""

text = "\n".join(
    [
        head_block,
        common,
        "## Claims\n",
        "\n\n".join([*kept, C14, C15]) + "\n",
        interdiff,
        "## Extra checks asked in the earlier prompt (carried from bac9373: no code moved)\n",
        extra.strip() + "\n",
        observation,
    ]
)
path.write_text(text, encoding="utf-8", newline="\n")
print(len(kept), "carried claims")
