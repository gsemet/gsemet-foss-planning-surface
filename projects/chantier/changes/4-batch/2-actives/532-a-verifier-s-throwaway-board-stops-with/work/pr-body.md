## Summary

A Verifier proves a claim by running the real thing, and sometimes that means starting a throwaway board (`chantier serve --port 0`) over a scratch project. Nothing told the Verifier to stop that board, so it could outlive the Verifier, keep its file watch on the scratch folder, and make the later cleanup fail on Windows with `WinError 5` until someone stopped the process by hand.

The Verifier's scratch-project topic now says how to start such a board (`--port 0 --stop-idle`) and how to stop it before the Verifier ends, with the board's own published stop, and what to do when that stop does not happen.

## Deliverables

What the Verifier reads, as a sequence (a new section "A board you start" in the `verifier-scratch` help topic):

```mermaid
sequenceDiagram
    participant V as Verifier
    participant B as Throwaway board
    participant S as Scratch folder
    V->>B: serve --port 0 --stop-idle (scratch project only)
    Note over V: keeps address and key, never writes the key to a file
    V->>B: POST /api/v1/call/server.stop, X-Chantier-Board-Key: key
    B-->>V: {stopping, pid}
    V->>S: server entry gone and address silent, then remove the folder
```

Choices made:

- No code change: the board already has `server.stop` (a private-key op) and `--stop-idle`; the topic only teaches their use.
- A stop that does not happen (409 while a command runs, no answer, refused key, entry still present) is a refusal reported with its exact text, the board's address and PID. The scratch folder stays, no process is killed and no `sleep` is run: the user stops it by hand.
- The key stays out of the CR's folder: the stop call is quoted with `<key>`.
- A structure test reads the shipped topic and the shipped source, so the topic cannot drift from the code (`server.stop`, `--stop-idle`, the `X-Chantier-Board-Key` header).

## Blast radius

Grade: 1. One help topic of the cards and one structure test; nothing under the CLI's runtime code changes. A plain `git revert` restores the previous behaviour.

## Autonomous decisions

- The new section is placed at the end of the topic, after its bullet list and its long-path paragraph, rather than directly after its first paragraph, so the existing bullets keep reading as part of the scratch-project rules and not of the new section.
- The structure test checks the header name against the board's key module (`board/key.py`), the place the server reads it, and `server.stop` and `--stop-idle` where the board's protocol and `serve` declare them.

## Known gaps

- The topic says the board's `server` entry is in "the scratch repository's `chantier/server.json`"; the file is in the repository's git folder, `<scratch>/.git/chantier/server.json`, so a reader who looks at `<scratch>/chantier/` finds nothing there. The wording follows the specification; naming the git folder would close it.
- The 409 case of the stop (a client's command running) was not triggered in the real run; the 401 (wrong key) and 403 (read-only key) refusals were, and left the entry in place, as the topic's refusal route expects.
- The shell topic tells a worker to run no background task, while starting a board needs one; where a Verifier may start it is left to the shell topics.
- Why the board of the original incident outlived its Verifier beyond the card's silence is not investigated here; nothing in the code starts a board for a Verifier.

<details>
<summary>Details</summary>

## Changes

- `skills/chantier/references/topics/verifier-scratch.md`: new section "A board you start" (start with `--port 0` and `--stop-idle`; keep address and key; stop with `server.stop` before replying and before removing the scratch folder; confirm; a failed stop is reported, not worked around).
- `skills/chantier/scripts/cli/tests/test_help_topics.py`: one parametrized test, `test_the_verifiers_board_stop_names_what_the_code_reads`, three cases.

## Human decisions

- A Verifier's throwaway board stops when the Verifier ends and never outlives it.

## Impacts

Verifiers that start a throwaway board stop it before they end; a board that cannot be stopped is reported to the Driver with what the user needs to stop it. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code), at `07d3463` (carried from `24251d7`): the topic names `server.stop`, `--stop-idle` and `X-Chantier-Board-Key`, and the shipped source holds each
- [x] Local gates at `07d3463` (carried from `24251d7`): `just check` passes (2996 passed, 19 skipped)
- [x] Evidence: before at `2f1b7e8` (the topic said nothing of a started board), after at `07d3463`: the Verifier's real run on Windows, rename refused (`WinError 5`) while the board ran, `server.stop` answered 200, the `server` entry went, the address stopped answering, the rename then worked
- [x] Review: approved at `07d3463` (carried from `24251d7`)
- [x] Verified at `07d3463`
- [x] CI green at `07d3463`

## Internal references

CR-532 a-verifier-s-throwaway-board-stops-with (batch-33, stacked after CR-517). Coder report: `work/coder/r1.md`.

</details>
