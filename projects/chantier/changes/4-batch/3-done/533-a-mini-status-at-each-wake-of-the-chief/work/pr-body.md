## Summary

When the Chief of Staff wakes up on its own (a watcher event, a scheduled check), the person it works for gets either nothing or a bare "nothing to do". This change makes every such wake end with a short plain message, in the person's own language, that says first whether anything needs them, what the Chief of Staff did at the wake, what each open ask really is, where each change request of the running batch stands, and the spend. The full Progress report stays for "status?", for a change ready to merge and for the end of a batch.

## Deliverables

What the reader gets: one new help page, `help wake-status`, that holds the rule and the shape, and four small sentences elsewhere that pointed the other way and are now true.

```mermaid
flowchart LR
  W[watcher block or scheduled check] --> S["status (the one tool call)"]
  S --> R{CR ready to merge, or batch at its end?}
  R -- yes --> P[Progress or Completion report, once]
  R -- no --> M[mini status]
  M --> M1[1 first sentence: what needs the owner, what was done]
  M --> M2[2 each open ask in one sentence]
  M --> M3[3 one line per CR still held]
  M --> M4[4 spend as status prints it]
```

A real sample: an excerpt of a plain `status` of the running batch (batch-33, 2026-12-02), and the mini status the Chief of Staff writes from it. Every figure of the message is a printed one.

| What `status` printed (excerpt) | The mini status written from it |
| --- | --- |
| `batch: shape stack; slots 4/4; ... budget none (spent unknown)` | Spent: unknown; no budget set. |
| `CR-520 working r2/3 ... step: coder r2 \| lease not confirmed since 23:59` | CR-520: coder, round 2 of 3 (its lease is not confirmed since 23:59). |
| `CR-521 queued r0/3 ... waits for CR-520 working` | CR-521 (queued): queued behind CR-520. |
| `CR-533 working r1/3 ... step: coder r1` | CR-533: coder, round 1 of 3. |
| `CR-535 working r1/3 ... step: coder r1 \| lease not confirmed since 23:48 (11 min ago)` | CR-535: coder, round 1 of 3 (its lease is not confirmed since 23:48, 11 minutes). |
| `CR-536 working r1/3 ... step: inspector r1` | CR-536: an inspector is checking round 1. |
| no ask line | Nothing needs you at this wake, and I did nothing but read the status. |

Choices made:
- One home for the rule: `topics/wake-status.md`; the Chief of Staff's card carries one sentence because it applies at every wake.
- A wake that finds a change ready to merge, or the batch at its end, gets the report alone: one message per wake.
- The wake's one tool call is a plain `status`, never `status --refresh`; the spend is the last recorded one, printed as is (`spent unknown`, `at least $x`, `none yet`, `budget none`), never an invented 0.
- No CLI change: the message is written by the agent from what `status` prints, and states no figure the CLI did not print.

## Blast radius

Grade: **1**. Cards, one host row and tests only; a plain `git revert` restores the previous wakes.

## Autonomous decisions

- The specification named pages that an earlier change had since merged (`wakes-p2`, `watcher-events-p2`): the same sentences were edited in `wakes.md` and `watcher-events.md`. Its sentence "Then one message, in the report format" no longer exists, and the `steering` topic it bundled the page into is gone (`steering-reports` holds the report rules only), so `wake-status` is registered as its own topic and the card points to it.
- `watcher-events.md`: the other `board wrote` line ("one line, no tool call, no action") now also says "said in the mini status's first sentence", since it was false for the same reason.
- `hosts/t3code.json`, row `run-watcher`: adding the mini status to the means line made it longer than the 160-character limit of the host-rows test, and the row already had four lines, so "deletes the task when no batch runs or is paused" moved into the last line ("Delete it ... once no batch runs or is paused, when you arm your heartbeat, at your `final` (Foreman)").
- The Chief of Staff brief's size ceiling in `test_brief_bytes.py` goes from 26,000 to 26,100 bytes (measured 26,036 with the card's new sentence), as earlier changes raised it for their card lines.

## Known gaps

- The long gate is waived for this change in a stack batch and validated by another change of the batch; it was not run here.
- The new page is 1.9 KB, about 380 bytes over the "about 1.5 KB" the specification aimed at.
- No real Chief of Staff wake was observed with the new cards: the sample is written from a real `status` output by hand, not by a running session. **UNVERIFIED:** that a Chief of Staff session follows the page at a real wake.

<details>
<summary>Details</summary>

## Changes

- `topics/wake-status.md` (new) and its entry in `topics.json` (`wake-status`, role chief-of-staff).
- `chief-of-staff.md`: one paragraph before the Direct mode paragraph.
- `status-layout.md`: the intro says the mini status is a third message, not a report.
- `topics/wakes.md`: a Chief of Staff's wake ends with its mini status, the Foreman's with nothing more.
- `topics/watcher-events.md`: the config, `tracker saw`, `surface pull brought`, `another session wrote` and other `board wrote` lines are told in the mini status's first sentence; "no action" and "record nothing" stay.
- `hosts/t3code.json`: the `run-watcher` row's task answers with the mini status.
- Tests: `test_help_topics.py` (`help wake-status` prints whole with no project; `help --for chief-of-staff` lists it, the other roles do not), and the Chief of Staff brief ceiling in `test_brief_bytes.py`.

## Impacts

At each wake the person reading the Chief of Staff's session sees a short status instead of nothing. No visual change to any product screen.

## Test plan

- [x] New or changed tests (the new `wake-status` row fails on the previous code)
- [x] Local gates at `cec5188`: `just check` pass (Windows)
- [x] Evidence: the real sample, at `cec5188`
- [x] Review: approved at `a11c696`, committed as `cec5188`
- [x] Verified at `cec5188`
- [x] CI green at `cec5188`: `gh pr checks 511`, five checks pass

## Internal references

CR-533 a-mini-status-at-each-wake-of-the-chief (batch-33, stack). The sample's file: `evidence/wake-status-sample.md` in the CR's folder.

</details>
