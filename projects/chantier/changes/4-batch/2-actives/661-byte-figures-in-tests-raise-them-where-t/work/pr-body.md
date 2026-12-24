## Summary

A change that grows a role card, a brief or a help topic ran a fast local gate that selected none of the tests holding the byte figures, so the failure showed only in CI and cost an extra round. The fast gate now selects those tests, and their failures name the figure to set.

## Deliverables

- `just check-changed` and `just test-changed` select `test_brief_bytes.py` and `test_help_topics.py` when a changed path is under `skills/chantier/references/`, is `skills/chantier/roles.yaml`, or is one of the modules that write a brief's text.
- Each byte-figure failure names the constant, its file, the measured size, the present figure and the figure to set (the measure rounded up to the next 100 bytes).
- No figure changes, and nothing under `skills/chantier/references/` changes.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour. It touches the test selection script and test files only.

Grade: 1

## Autonomous decisions

- The figures keep no headroom and stay a size guard; the failure tells the author what to set.
- The rounding to the next 100 bytes is kept, as both test files already state it.
- `AGENTS.md` is not added to the selection list, although `test_help_topics.py` also checks its size.

## Known gaps

- An edit of `AGENTS.md` alone still does not select `test_help_topics.py`.
- Two parallel changes that raise the same figure from the same base may need a second raise after a rebase.

<details>
<summary>Details</summary>

## Changes

- `scripts/changed_tests.py`: one constant lists the paths that select the two byte tests, in addition to the import-based rules.
- `test_brief_bytes.py` and `test_help_topics.py`: new failure messages.
- `test_changed_tests.py`: cases for each kind of path, a deleted card, and a check that every entry of the list matches an existing file.

## Impacts

A contributor who edits a card, a topic or a brief module runs two more test files in the fast gate, and sees the figure to set if one is passed.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `19ec4d0`: None: the PR's CI is the pre-push gate
- [x] Evidence: carried from `4430b71`: clean rebase onto main
- [x] Review: approved, carried from `4430b71`: clean rebase onto main
- [x] Verified, carried from `4430b71`: clean rebase onto main
- [x] CI green at `19ec4d0` (the two macOS jobs still pending)

</details>

## Internal references

- CR-661, batch-37.

## After the stack restack

Head `8f9e47c`: the stack was rebased on CR-673 (#720) without conflicts, so the review and Verifier verdicts carry to this head. The SHAs above are older ones.
