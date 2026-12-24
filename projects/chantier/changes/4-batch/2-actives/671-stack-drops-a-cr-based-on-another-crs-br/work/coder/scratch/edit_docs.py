import sys
from pathlib import Path

root = Path(sys.argv[1])


def sub(rel, old, new):
    p = root / rel
    raw = p.read_bytes().decode("utf-8")
    crlf = "\r\n" in raw
    text = raw.replace("\r\n", "\n")
    assert text.count(old) == 1, (rel, old, text.count(old))
    text = text.replace(old, new)
    if crlf:
        text = text.replace("\n", "\r\n")
    p.write_bytes(text.encode("utf-8"))


sub(
    "skills/chantier/references/topics/study-pr.md",
    "rebase on the default branch (resolve a conflict yourself), the checks",
    "rebase on the default branch (resolve a conflict yourself; your PR stays on it unless a stack driver places the study: then `note rebase: stacked on <cr below>` applies, as `help retake-stack` says), the checks",
)
sub(
    "skills/chantier/references/pruning-driver.md",
    "## Delivery\n\n",
    "## Delivery\n\n- Your PR sits on the default branch unless a stack driver places your CR: then `note rebase: stacked on <cr below>` applies, as `help retake-stack` says.\n",
)
sub(
    "skills/chantier/references/topics/stack-restack.md",
    "Not named: CRs to come, rows printed `not on its place`.",
    "A study or pruning CR with a PR is named only when another CR's PR is based on its branch or its own PR is on another CR's branch (`not in the chain:` lines name them). Not named: CRs to come, rows printed `not on its place`.",
)
sub(
    "skills/chantier/references/topics/watcher-events.md",
    "Once per CR and run: the line names every overdue CR when a new one joins;",
    "Once per CR and run: the line names every overdue CR when a new one joins; not told again after a stack driver ended without placing those CRs, until something new (a ready hand-back, a `ship`, a CR newly due);",
)
sub(
    "CONSTITUTION.md",
    "minutes with no stack driver recorded, told once per CR and run with its next block like a line of\nthe events it gathered",
    "minutes with no stack driver recorded (not told again after a stack driver ended without placing\nthose CRs, until something new), told once per CR and run with its next block like a line of\nthe events it gathered",
)
sub(
    "scenario/README.md",
    "  and no PR above waits for it to leave draft; `take stack` lists the chain without it\n  (unit: stack);\n",
    "  and no PR above waits for it to leave draft; `take stack` lists the chain without it\n  (unit: stack);\n"
    "- a study in a stack (CR-671): a study a stack driver placed stays in the chain (`stack`, `push --unit\n"
    "  stack`, `forge-stack create` of every PR, its readiness), a `ship` of a CR below it says the way\n"
    "  out, `stack` names the study it cannot place, and a stack left unplaced is not told overdue again\n"
    "  (unit: stack) (test: test_study_stack.py::test_a_study_or_pruning_cr_the_stack_driver_placed_stands_in_the_chain)\n"
    "  (test: test_stack_due.py::test_a_stack_a_stack_driver_left_unplaced_is_overdue_only_after_something_new)\n",
)
