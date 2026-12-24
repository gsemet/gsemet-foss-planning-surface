base = "skills/chantier/scripts/cli/tests/"

def edit(name, pairs):
    p = base + name
    s = open(p, "rb").read().decode("utf-8")
    crlf = "\r\n" in s
    s = s.replace("\r\n", "\n")
    for old, new in pairs:
        assert s.count(old) == 1, (name, old)
        s = s.replace(old, new)
    if crlf:
        s = s.replace("\n", "\r\n")
    open(p, "wb").write(s.encode("utf-8"))

edit("test_study_stack.py", [
('''"""A study's place in a stack and a series: none, with or without a PR; what a CR after it waits
for, its base, and the release that waits for its merge."""''',
'''"""A study's place in a stack and a series: none until the stack driver places its PR; what a CR
after it waits for, its base, the release that waits for its merge, and what `stack` says of a CR
that takes no place."""'''),
('''import pytest
from test_no_pr_readers import FOUND, batch, entry
from test_place_base import REPO
''', '''import pytest
from batch_helpers import open_batch, record, write_record
from conftest import Chantier, sh
from test_gate_carry import git_at
from test_no_pr_readers import FOUND, batch, entry
from test_place_base import REPO
from test_stack_hold import PR
'''),
])

s = open(base + "test_study_stack.py", "rb").read().decode("utf-8")
nl = "\r\n" if "\r\n" in s else "\n"
s += '''

@pytest.mark.parametrize("kind", ["study", "pruning"])
def test_a_study_or_pruning_cr_the_stack_driver_placed_stands_in_the_chain(kind: str) -> None:
    c = entry("CR-1", "ready", kind=kind, order=1, stacked=True, **SHIPPED)
    fields: dict[str, Any] = {"order": 2, "stacked": True, "after": ["CR-1"], "branch": "b2"}
    above = entry("CR-2", "ready", pr="https://example.com/pr/2", **fields)
    d = batch("stack", c, above)
    assert [x.id for x in chain(d)] == ["CR-1", "CR-2"]
    assert stack_base(d, c, REPO) == "main" and stack_base(d, above, REPO) == "b1"
    assert base_of(d, above, REPO)["on"] == "CR-1"


def test_a_release_starts_over_a_placed_study_only_when_its_branch_holds_it(repo: Path) -> None:
    sh("git", "checkout", "-q", "-b", "b1", cwd=repo)
    git_at(repo, "commit", "-q", "--allow-empty", "-m", "study")
    held = sh("git", "rev-parse", "HEAD", cwd=repo)
    sh("git", "branch", "b2", cwd=repo)
    git_at(repo, "commit", "-q", "--allow-empty", "-m", "later")
    lost = sh("git", "rev-parse", "HEAD", cwd=repo)
    under = entry("CR-2", "ready", order=2, stacked=True, branch="b2")
    release = entry("CR-3", "queued", kind="release", order=3, after=["CR-1", "CR-2"])
    found = Repo.find()
    fields: dict[str, Any] = {"kind": "study", "order": 1, "stacked": True, **SHIPPED}
    c = entry("CR-1", "ready", head=held, **fields)
    check_release_branch(found, batch("stack", c, under, release), release)
    c = entry("CR-1", "ready", head=lost, **fields)
    with pytest.raises(ChantierError, match=r"b2 does not hold CR-1's head"):
        check_release_branch(found, batch("stack", c, under, release), release)


def test_stack_prints_the_chains_order_and_names_the_crs_that_take_no_place(
    repo: Path, chantier: Chantier, monkeypatch: pytest.MonkeyPatch
) -> None:
    a, b, c = open_batch(repo, chantier, monkeypatch, "A", "B", "C", args=("--mode", "stack"))
    data = record(repo)
    for i, x in enumerate(data["crs"], 1):
        x.update(status="ready", order=i, branch=f"b/{i}", pr=f"{PR}{i}", pr_base="main")
    data["crs"][1].update(kind="study", pr=None)
    write_record(repo, data)
    code, out, err = chantier("stack", a, b, c)
    assert code == 0, err
    assert out[:2] == [f"stack order: {a} → {c}", f"not in the chain: {b} (study with no PR)"]
    assert not record(repo)["crs"][1].get("stacked")
    data = record(repo)
    data["crs"][1].update(pr=f"{PR}2", study_pr=True)
    write_record(repo, data)
    want = f'not in the chain: {b} (study, PR {PR}2 on main): name it in "stack <cr>…" to place it'
    assert want in chantier("stack")[1]
    code, out, err = chantier("stack", a, b, c)
    assert code == 0, err
    assert out[0] == f"stack order: {a} → {b} → {c}" and want not in chantier("stack")[1]
'''.replace("\n", nl)
open(base + "test_study_stack.py", "wb").write(s.encode("utf-8"))

edit("test_stack_due.py", [
('''def test_status_prints_the_overdue_line_after_the_step_in_local_time() -> None:''',
'''T3 = "2026-12-01T10:30:00Z"
LEFT = [back(1, T0), back(2, T1), TAKE, CLEARED]  # the stack driver left the two unplaced


@pytest.mark.parametrize(
    ("more", "ids", "since"),
    [
        ([], [1, 2], None),
        ([ev("ship", "CR-1", T3)], [1, 2], T3),
        ([back(2, T3)], [1, 2], T3),
        ([back(3, T3), ev("ship", "CR-3", at(T3, 9))], [1, 2, 3], T3),
    ],
    ids=["nothing new", "a new ship", "a new ready hand-back", "a CR newly ready"],
)
def test_a_stack_a_stack_driver_left_unplaced_is_overdue_only_after_something_new(
    more: list[EventRecord], ids: list[int], since: str | None
) -> None:
    d = batch([cr(n) for n in ids])
    events = [*LEFT, *more]
    crs = [f"CR-{n}" for n in ids]
    early = overdue(d, events, at(since or T3, 29))
    got = overdue(d, events, at(since or T3, 30))
    assert early is None
    assert (None if got is None else ([c.id for c in got[0]], got[1])) == (
        (crs, since) if since else None
    )
    said = [x for x in status_lines(REPO, d, events, at(T3, 30)) if x.startswith("stack not")]
    line = (
        f"stack not formed: {named(crs)} left unplaced by the stack driver taken at "
        f"{clock.local_hhmm(T1)}; read its hand-back"
    )
    assert said == ([] if since else [line])


def test_a_take_before_the_stack_fell_due_leaves_the_overdue_rule_as_it_was() -> None:
    events = [back(1, T0), TAKE, back(2, T1), CLEARED]
    got = overdue(batch([cr(1), cr(2)]), events, at(T2, 30))
    assert got is not None and got[1] == T2


def test_status_prints_the_overdue_line_after_the_step_in_local_time() -> None:'''),
])

s = open(base + "test_watch_stack.py", "rb").read().decode("utf-8")
nl = "\r\n" if "\r\n" in s else "\n"
s = s.replace("\r\n", "\n")
old = '''def test_the_cards_and_the_help_say_the_stack_overdue_line() -> None:'''
new = '''def test_no_watcher_tells_a_stack_a_stack_driver_left_unplaced(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(autostart, "session_key", lambda: COS)
    monkeypatch.setattr(clock, "_fixed", [])
    clock.fix(clock.after(60 * 60, T2))
    write(repo, 2)
    events = repo / ".agents" / "changes" / "4-batch" / "events.jsonl"
    took = [
        EventRecord(t=T2, actor="foreman", kind="take", lease=1),
        EventRecord(t=T2, actor="foreman", kind="agent", cr="stack", agent=None),
    ]
    with events.open("a", encoding="utf-8") as f:
        f.write("".join(e.model_dump_json() + "\\n" for e in took))
    found = Repo.find()
    for _ in range(2):  # a restarted watcher reads the rule from the events too
        w = Watch(found, 0, __version__, Rules(wake_every=0.0, stream=True), served(found))
        for t in range(RUN_S // 4):
            if w.poll(float(t)) == EVENTS:
                assert not [x for x in w.tell(float(t)) if "stack overdue" in x]
        w.close()


'''
assert s.count(old) == 1
s = s.replace(old, new + old).replace("\n", nl)
open(base + "test_watch_stack.py", "wb").write(s.encode("utf-8"))
