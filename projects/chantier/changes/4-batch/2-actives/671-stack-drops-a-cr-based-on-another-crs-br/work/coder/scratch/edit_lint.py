import sys
from pathlib import Path

base_dir = Path(sys.argv[1]) / "skills/chantier/scripts/cli/src/chantier/commands"


def sub(name, pairs):
    p = base_dir / name
    raw = p.read_bytes().decode("utf-8")
    crlf = "\r\n" in raw
    text = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert text.count(old) == 1, (name, old, text.count(old))
        text = text.replace(old, new)
    if crlf:
        text = text.replace("\n", "\r\n")
    p.write_bytes(text.encode("utf-8"))


sub(
    "delivery.py",
    [
        (
            """def _refuse_foreign(
    d: BatchRecord,
    foreign: list[CrEntry],
    c: CrEntry,
    pr: str,
    base: str | None,
    head: str,
) -> None:
""",
            """def _refuse_foreign(
    d: BatchRecord, foreign: list[CrEntry], c: CrEntry, on: tuple[str, str], head: str
) -> None:
""",
        ),
        (
            """    if not foreign:
        return
    order = chain(d)
""",
            """    if not foreign:
        return
    pr, base = on  # the PR shipped and its base on the forge
    order = chain(d)
""",
        ),
        (
            "        _refuse_foreign(d, _foreign_crs(repo, d, c, wt, head), c, args.pr, base, head)\n",
            "        _refuse_foreign(d, _foreign_crs(repo, d, c, wt, head), c, (args.pr, base), head)\n",
        ),
    ],
)
sub(
    "driver_checks.py",
    [
        (
            """    other open CR it waits for. A study with a PR it waits for that the stack driver has not
    placed stands in no chain, so it must be merged first. A release whose PR is merged stands on the default branch. Read only
    (`git merge-base --is-ancestor`); the CLI changes nothing.\"\"\"
""",
            """    other open CR it waits for. A study with a PR it waits for that the stack driver has not
    placed stands in no chain, so it must be merged first. A release whose PR is merged stands on
    the default branch. Read only (`git merge-base --is-ancestor`); the CLI changes nothing.\"\"\"
""",
        ),
    ],
)
sub(
    "stack_rows.py",
    [
        (
            "        if x.pr and in_no_chain(x) and x.status not in ENDED\n",
            "        if x.pr\n        and in_no_chain(x)\n        and x.status not in ENDED\n",
        ),
    ],
)
