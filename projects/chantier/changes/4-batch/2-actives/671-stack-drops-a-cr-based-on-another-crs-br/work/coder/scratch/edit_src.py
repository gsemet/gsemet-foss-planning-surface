base = "skills/chantier/scripts/cli/src/chantier/"

def edit(name, pairs):
    p = base + name
    s = open(p, "rb").read().decode("utf-8")
    crlf = "\r\n" in s
    s = s.replace("\r\n", "\n")
    for old, new in pairs:
        assert s.count(old) == 1, (name, old, s.count(old))
        s = s.replace(old, new)
    if crlf:
        s = s.replace("\n", "\r\n")
    open(p, "wb").write(s.encode("utf-8"))

edit("core/no_pr.py", [
('''    """A study or a pruning CR: it stands in no stack's or series' chain, its base is the default
    branch and no CR stands on it."""
    return is_study(c) or is_pruning(c)
''', '''    """A study or a pruning CR that the stack driver has not placed (`stacked`, with a PR): it
    stands in no stack's or series' chain, its base is the default branch and no CR stands on it."""
    return (is_study(c) or is_pruning(c)) and not (c.stacked and c.pr)
'''),
])

edit("stacks.py", [
('''    merged), a CR held, parked or depending on one, a study (in any state: it stands in none), and
''', '''    merged), a CR held, parked or depending on one, a study or pruning CR not placed, and
'''),
('''    release's changes. None for a study: it starts on the default branch."""''',
 '''    release's changes. None for a CR `in_no_chain`: it starts on the default branch."""'''),
('''    """The base of a CR out of order, before the series and stack rules: an apart CR and a study
    (it starts there) are on the default branch, a dependent on its base owner's branch; None for
    any other CR."""''', '''    """The base of a CR out of order, before the series and stack rules: an apart CR and one
    `in_no_chain` are on the default branch, a dependent on its base owner's branch; None for
    any other CR."""'''),
('''    default branch; a study's is the default branch, and no CR's is a study's. `landed`: the CRs
''', '''    default branch. One `in_no_chain` has the default branch, and no CR has its. `landed`: CRs
'''),
])

edit("rails.py", [
('''    no study (it stands in no chain)."""''', '''    none `in_no_chain` (a study or pruning CR not placed)."""'''),
])

edit("board/crs.py", [
('''    default branch for a study, and no study's branch for any other."""''',
 '''    default branch for a CR `in_no_chain` (a study or pruning CR not placed), and no such CR's
    branch for any other."""'''),
])

edit("commands/driver_checks.py", [
('''    other open CR it waits for. A study with a PR it waits for stands in no chain, so it must be
    merged first.''', '''    other open CR it waits for. A study with a PR it waits for that the stack driver has not
    placed stands in no chain, so it must be merged first.'''),
('''        if holds_no_place(x) or is_study(x):  # no PR to stack: nothing to ship, no head''',
 '''        if holds_no_place(x) or (is_study(x) and in_no_chain(x)):  # nothing to ship, no head'''),
('''    """A study with a PR the release waits for, neither ended nor handed back with none: only
    its merge puts its work under the release."""''', '''    """A study with a PR the release waits for, not placed, neither ended nor handed back with
    none: only its merge puts its work under the release."""'''),
('''        if x.study_pr and x.id in c.after and x.status not in ENDED and not holds_no_place(x):
''', '''        waited = x.id in c.after and x.status not in ENDED and not holds_no_place(x)
        if x.study_pr and waited and in_no_chain(x):
'''),
('''from chantier.core.no_pr import STUDY_REPORT, holds_no_place, is_study
''', '''from chantier.core.no_pr import STUDY_REPORT, holds_no_place, in_no_chain, is_study
'''),
])

edit("commands/delivery.py", [
('''def _refuse_foreign(
    foreign: list[CrEntry], c: CrEntry, pr: str, base: str | None, head: str
) -> None:
    """Refuse a PR on the default branch, out of draft, whose head carries other CRs' commits."""
    if foreign:
        raise ChantierError(
            f"{c.id}: {pr} is on {base} and out of draft, but its head {short_head(head)} "
            "carries "
            + ", ".join(f"{o.id} ({o.pr})" for o in foreign)
            + ": merging it would merge them too. First put the PR back to draft and ship "
            "again (it then reads PR in draft); then, if it is to stay on "
            f"{base}, rebase it onto {base} without their commits, push, and ship again. "
            "If " + ", ".join(o.id for o in foreign) + " is already merged on the forge, "
            "ship again once `status` shows it merged",
            EXIT_PRECONDITION,
        )
''', '''def _refuse_foreign(
    d: BatchRecord,
    foreign: list[CrEntry],
    c: CrEntry,
    pr: str,
    base: str | None,
    head: str,
) -> None:
    """Refuse a PR on the default branch, out of draft, whose head carries other CRs' commits.
    When the stack driver placed the CR and all of them sit below it in the stack, the message
    gives the stack's way out."""
    if not foreign:
        return
    order = chain(d)
    ids = [x.id for x in order]
    under = order[: ids.index(c.id)] if c.stacked and c.id in ids else []
    if all(o.id in [x.id for x in under] for o in foreign):
        way = (
            f"They are below {c.id} in the stack: first put the PR back to draft on the forge, "
            f"`stack --draft {c.id}`, and ship again; then `forge-stack rebuild` (`create` when "
            f"no stack stands) puts it on {under[-1].id}'s branch ({under[-1].branch})"
        )
    else:
        way = (
            "First put the PR back to draft and ship again (it then reads PR in draft); then, "
            f"if it is to stay on {base}, rebase it onto {base} without their commits, push, "
            "and ship again"
        )
    raise ChantierError(
        f"{c.id}: {pr} is on {base} and out of draft, but its head {short_head(head)} carries "
        + ", ".join(f"{o.id} ({o.pr})" for o in foreign)
        + f": merging it would merge them too. {way}. If "
        + ", ".join(o.id for o in foreign)
        + " is already merged on the forge, ship again once `status` shows it merged",
        EXIT_PRECONDITION,
    )
'''),
('''        _refuse_foreign(_foreign_crs(repo, d, c, wt, head), c, args.pr, base, head)
''', '''        _refuse_foreign(d, _foreign_crs(repo, d, c, wt, head), c, args.pr, base, head)
'''),
('''        place = {cr: i for i, cr in enumerate(args.crs, 1)}
        rest = [x.id for x in chain(b.record) if x.id not in place]
        for cr in args.crs:
            _check_place(place, rest, b.cr(cr))
        refuse_wrong_side(b.record, args.crs, rest)
        for i, cr in enumerate(args.crs, 1):
            b.touch(b.cr(cr), order=i, stacked=True)
        for i, cr in enumerate(rest, len(args.crs) + 1):  # not placed: above, in their order
            b.touch(b.cr(cr), order=i)
        b.log("stack-order", None, crs=args.crs)
    return [f"stack order: {' → '.join(args.crs)}", *rebase_messages(repo, b.record, args.crs)]
''', '''        crs = [b.cr(x) for x in args.crs]
        out = [(x.id, why) for x in crs if (why := _no_place_why(b.record, x))]
        named = [x.id for x in crs if x.id not in dict(out)]
        place = {cr: i for i, cr in enumerate(named, 1)}
        rest = [x.id for x in chain(b.record) if x.id not in place]
        for cr in named:
            _check_place(place, rest, b.cr(cr))
        refuse_wrong_side(b.record, named, rest)
        for i, cr in enumerate(named, 1):
            b.touch(b.cr(cr), order=i, stacked=True)
        for i, cr in enumerate(rest, len(named) + 1):  # not placed: above, in their order
            b.touch(b.cr(cr), order=i)
        b.log("stack-order", None, crs=named)
    order = [x.id for x in chain(b.record) if x.id in place]  # the chain's own, as recorded
    return [
        f"stack order: {' → '.join(order)}",
        *(f"not in the chain: {cr} ({why})" for cr, why in out),
        *rebase_messages(repo, b.record, named),
    ]


def _no_place_why(d: BatchRecord, c: CrEntry) -> str | None:
    """Why a CR `stack` names takes no place in the chain, else None."""
    if c.status in ENDED:
        return f"ended: {c.status}"
    if fix_apart(d.crs, c):
        return "a release's fix"
    if merged_release(c):
        return "its release PR is merged"
    if (no_pr.is_study(c) or no_pr.is_pruning(c)) and not c.pr:
        return f"{c.kind} with no PR"
    return None
'''),
('''from chantier.core.releases import merged_release
''', '''from chantier.core.releases import fix_apart, merged_release
'''),
('''from chantier.rails import is_held
''', '''from chantier.rails import ENDED, is_held
'''),
])

edit("commands/stack_rows.py", [
('''    """The chain line, then one line per CR."""''',
 '''    """The chain line, then one line per CR, then the CRs held, parked or left out unplaced."""'''),
('''        + parked_lines(d)
    )
''', '''        + parked_lines(d)
        + _unplaced_lines(d)
    )


def _unplaced_lines(d: BatchRecord) -> list[str]:
    """One line per open study or pruning CR with a PR that the stack driver has not placed."""
    return [
        f"not in the chain: {x.id} ({x.kind}, PR {x.pr}"
        + (f" on {x.pr_base}" if x.pr_base else "")
        + '): name it in "stack <cr>…" to place it'
        for x in d.crs
        if x.pr and in_no_chain(x) and x.status not in ENDED
        and not (is_held(x) or holds_no_place(x))
    ]
'''),
('''from chantier.core.records import BatchRecord, CrEntry
''', '''from chantier.core.no_pr import holds_no_place, in_no_chain
from chantier.core.records import BatchRecord, CrEntry
'''),
('''from chantier.core.repo import Repo
from chantier.stack_apart import parked_lines
''', '''from chantier.core.repo import Repo
from chantier.rails import ENDED, is_held
from chantier.stack_apart import parked_lines
'''),
])

edit("stack_upkeep.py", [
('''def unnoted(d: BatchRecord''', '''def _not_formed(
    d: BatchRecord, events: list[EventRecord], due: Sequence[CrEntry]
) -> tuple[str, str | None] | None:
    """The stack did not form: the latest `take stack` came at or after the stack fell due, its
    driver has since been cleared and CRs are still due. That take's time, then the time of the
    first thing new since (a ready hand-back or a `ship` of a CR it left, or a CR newly ready),
    None while there is none. None when this is not the case."""
    takes = [i for i, e in enumerate(events) if e.kind == "take" and e.cr is None]
    if not takes:
        return None
    took = takes[-1]
    since = events[took + 1 :]
    ids = {x.id for x in due}
    left = {x for x in ids if ready_at(events[:took], x)}
    if len(left) < needed(d) or _cleared_at(since) is None:
        return None
    new = [
        e.t
        for e in since
        if (e.kind == "handback" and e.result == "ready" and e.cr in ids)
        or (e.kind == "ship" and e.cr in left)
    ]
    return events[took].t, new[0] if new else None


def not_formed_words(crs: Sequence[CrEntry], took: str) -> str:
    """`stack not formed: …`, `status`'s line in place of the overdue one (local time)."""
    return (
        f"stack not formed: {_named(crs)} left unplaced by the stack driver taken at "
        f"{clock.local_hhmm(took)}; read its hand-back"
    )


def unnoted(d: BatchRecord'''),
('''    else None. It fell due at the later of the ready hand-back of the CR that completed `needed`
    (the due CRs taken in the order they were handed back) and the last stack driver's clearing.
    A driver recorded is never overdue (`stack_due` is empty)."""''', '''    else None. It fell due at the later of the ready hand-back of the CR that completed `needed`
    (the due CRs taken in the order they were handed back) and the last stack driver's clearing.
    A driver recorded is never overdue (`stack_due` is empty), and a stack that driver did not
    form (`_not_formed`) counts again only from the first thing new since its take."""'''),
('''    if not since:
        return None
    late = clock.parse(now)''', '''    if left := _not_formed(d, events, due):
        if left[1] is None:
            return None
        since = max(since, left[1])
    if not since:
        return None
    late = clock.parse(now)'''),
('''    """`status`'s stack lines: the step (`stack: …`), the stack overdue, then the state."""
    out = [f"stack: {x}" for x in step_lines(d, events)]
    if late := overdue(d, events, now):
        out.append(overdue_words(*late))
''', '''    """`status`'s stack lines: the step (`stack: …`), the stack overdue or not formed, then the
    state."""
    out = [f"stack: {x}" for x in step_lines(d, events)]
    if late := overdue(d, events, now):
        out.append(overdue_words(*late))
    due = stack_due(d)
    if due and (left := _not_formed(d, events, due)) and left[1] is None:
        out.append(not_formed_words(due, left[0]))
'''),
])
