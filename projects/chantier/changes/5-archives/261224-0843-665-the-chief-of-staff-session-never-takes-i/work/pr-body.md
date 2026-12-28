## Summary

A Chief of Staff or Foreman session more than once kept a wrong or generic title: the naming rule sat in a topic that the Chief of Staff's start card only listed among rare cases, and the Foreman's title was composed by hand and could lose the machine code. chantier now prints the exact title where the session starts. Nothing is refused.

## Deliverables

- `seat take` with no `--title` (or an empty one) still succeeds and prints the title, the host's rename means and the command that records it.
- The Chief of Staff's brief states its session title, and its card and first-turn path say to use it.
- `brief foreman` on a batch prints the Foreman's title with the machine code; on a batch steered in direct mode it prints two labelled titles, the Chief of Staff's and a Foreman's.
- Run by hand in a throwaway repository (excerpt: the watcher line and the rest of the brief's output are left out):

```text
$ chantier seat take mcp:demo-thread --env Mac --link "[L'état](t3-thread://v2/env/demo)"
seat mcp:demo-thread
title: none given; this session's title is "[Battle] 💬 Demo · CoS"
rename it now ($CHANTIER host set-own-title): `t3_thread_update` with `action: "rename"` and `title: "[Battle] 💬 Demo · CoS"` (omit `threadId` for the current thread).
then: $CHANTIER seat take mcp:demo-thread --env Mac --title "[Battle] 💬 Demo · CoS" --link "[L'état](t3-thread://v2/env/demo)"

$ chantier brief foreman --epoch 1
session title: [Battle] ⚙️ Demo · Foreman (Batch 01)
```

## Blast radius

Added output on `seat take` and `brief`, plus card and host-row wording. A `git revert` restores the previous behaviour; no recorded data changes format.

Grade: 1

## Autonomous decisions

- Guide, do not refuse: a missing title prints what to do, and a title that was given is not checked.
- `seat take` run again with no `--title` still erases the recorded title, as before; the new lines then ask for it again.
- In a cloud session `brief` prints the machine's name; `seat take --env Remote` gives the `Remote` code.
- `--title ""` now records no title instead of an empty string.
- A `"` inside `--link` is printed, and so recorded, as `&quot;`: Windows PowerShell 5.1 drops a literal quote passed to a program. The link renders the same.

## Known gaps

- The tests cannot prove that an agent follows the printed lines; the first real start of each role after the merge shows it.
- In a cloud session the brief's title carries the machine's name; passing it to `seat take --title` with `--env Remote` does not turn the code into `Remote`.
- The printed `then:` line was not run by hand under PowerShell 7, Linux or macOS; CI's tests cover what its runners provide.
- No local Windows `scenario` run: in this stack only the top PR owes it. The pipeline's `just scenario (ubuntu-latest)` job is green.

<details>
<summary>Details</summary>

## Changes

- `commands/session_title.py`: the one title builder, moved out of `brief_issue.py`, shared by `seat.py` and `brief.py`.
- `commands/seat.py`, `commands/brief.py`: the new lines, and the quoting of the `then:` line for POSIX shells and PowerShell.
- References: `chief-of-staff.md`, `topics/first-turn.md`, `topics/foreman-start.md`, `topics/titles.md`, the three `start-foreman` host rows.
- Byte budgets of the cards and help topics raised by the cost of these lines, with the reason in the tests.

## Impacts

A session that takes the seat without a title sees a few more lines. The Griller titles are unchanged.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `fce40a7`: None: the PR's CI is the pre-push gate
- [x] Evidence: before at `19ec4d0`, after at `fce40a7`
- [x] Review: approved at `fce40a7`
- [x] Verified at `fce40a7`
- [x] CI green at `fce40a7`

</details>

## Internal references

CR-665, stacked on CR-661.


## After the stack restack

Head `f82fbe2`: the stack was rebased on CR-673 (#720) without conflicts, so the review and Verifier verdicts carry to this head. The SHAs above are older ones.
