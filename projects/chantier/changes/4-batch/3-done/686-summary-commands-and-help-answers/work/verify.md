# CR-686 verification (normal pass)

Result: VERIFIED
Head: 411c0a2404ee9b2405f7c1301b8d6771339e39d2
open: none
Base: 68cc7ebc86bc48a8b8b59456c3d60fd1def8e8f8

## Claims

All judged at 411c0a2. "Head CLI" is the worktree's `.venv` entry point `chantier`, one subprocess per call, `CHANTIER_*` cleared, an empty config folder. Full output: `verifier/help-cases.log`, `verifier/c1-card.log`; scripts: `verifier/run.py`, `verifier/c1.py`; before and after: `verifier/evidence/before-after.md`.

C1: proven at 411c0a2. On a throwaway project (`git init`, `init`, `file`), `brief spec-writer .agents/changes/1-inbox/card-proof` exit 0; the brief file holds `$CHANTIER summary lint <the CR's folder>` and `$CHANTIER summary set <the CR's folder> --title "…" --summary "…"`. With placeholders replaced: `summary lint` exit 2 ("no summary", the expected gap), `summary set` exit 0 ("summary set .agents/changes/1-inbox/card-proof (origin verbal; 2 files)"), `summary.json` holds the title and summary given, `summary lint` again exit 0 ("no gap"). The diff changes only that parenthesis of the card.

C2: proven at 411c0a2. `help lease nope leese` exit 0, stderr empty, stdout equal to that of `help lease` followed by the one line `no topic or command: nope, leese (did you mean lease?); help lists the topics, chantier --help the commands`. Base: exit 2, nothing printed.

C3: proven at 411c0a2. `help summary`, `help abandon`, `help restore` at `COLUMNS` 60, 100 and 160: exit 0, stdout equal byte for byte to `command <name>: chantier <name> --help` plus the stdout of `<name> --help`. Sweep of the 59 names the root parser accepts: all 50 that are no topic answer the same way, none differs.

C4: proven at 411c0a2. `help ci host end-turn-background --host <h>` for t3code, claude and copilot: exit 0, stdout equal to `help ci --host <h>`, then `command host: chantier host --help`, then `host --help`, then `no topic or command: end-turn-background; …`.

C5: proven at 411c0a2. `help leas`: exit 2, stdout empty, stderr `error: no topic or command: leas (did you mean lease?); help lists the topics, chantier --help the commands`. `help nope other`: exit 2, stdout empty, stderr `error: no topic or command: nope, other; …`.

C6: proven at 411c0a2. The names both topic and command are the nine of D3 (park seat board lease conflicts stack retro issues sync); `help <name>` starts with `topic <name>: ` for each; `help lease` has no `command lease:` header.

C7: proven at 411c0a2. In an empty folder outside any repository (`GIT_CEILING_DIRECTORIES`; `git rev-parse` exit 128 "not a git repository"), `help summary` exit 0; after it, `help nope` and `help lease summary nope`, that folder and the config folder are still empty.

C8: proven at 411c0a2. 620 calls (`help`, `help topics`, `help --for` each role and an unknown one, `help lease --for cr-driver`, `help --batch batch-4 lease`, `help lease ci lease`, every topic on each of the three hosts) give the same exit code, stdout and stderr with the base's `help.py` as with the head's. `test_help_topics.py` passes; its diff only removes the two replaced tests and one import and adds a comment line, so every other test is unchanged.

C9: proven at 411c0a2. Regex search of the tracked files of `skills/`, `docs/` (release notes skipped), `CONSTITUTION.md`, `README.md`, `AGENTS.md` and the agent folders for the old rule ("whole call", "one unknown", "nothing printed", "unknown name/topic", "help … refus"): no text states it; the one hit on it, `CONSTITUTION.md:632`, states that the owner's answer of 2026-12-24 reverses it. `help --help` states the new rule: "a name that is neither is listed on the last line, and with no known name the call is refused".

C10: proven at 411c0a2. Size tests pass (below). `spec-writer.md` 2,209 -> 2,267 bytes (+58, LF blobs); `references/` 740,209 -> 740,267. `REFERENCES_TOTAL` is not raised by this CR: the base already holds 740,300 (CR-679's raise, below in the stack), measured again after the rebase as the specification says; the test file says so in a comment. `BRIEF_BYTES["spec-writer"]` unchanged, its test passes. The posted body of PR 730 says "The card grows by 58 bytes."

C11: from the forge, not re-run, at 411c0a2: `gh pr checks 730` (PR head 411c0a2404ee9b2405f7c1301b8d6771339e39d2) shows all 6 pass: `just check` ubuntu and windows 1/2, 2/2, `just eval-dry-run` ubuntu and windows, `just scenario (ubuntu-latest)`. Windows gate log `gates/20261225-035428.log`, first line `gate CR-686 branch chantier/batch-37/cr-686-spec-writer-card-gives-the-summary-comma head 411c0a2404ee9b2405f7c1301b8d6771339e39d2`, last `result: pass at 411c0a2…` (`handoff CR-686`: long gate passed). It warns two units over their time budget (release, surface-board).

## Tests

Run under the card's way out: the CR adds and replaces tests of `help`. At 411c0a2, `pytest test_help_names.py test_help_topics.py test_help_pages.py test_near_misses_help.py test_brief_bytes.py`: `121 passed in 76.10s` (`verifier/tests-head.log`). The new `test_help_names.py` over the base's `help.py`: `7 failed, 1 passed` (`verifier/tests-base.log`); the one that passes is `test_help_refuses_a_topic_with_for`, behaviour the CR keeps. So the new tests do fail on the previous code.

## Observations (no claim fails)

- `help summary set` ends `no topic or command: set (did you mean seat?)`. `set` is unknown as the specification says; the guess is unhelpful.
- `help topics lease` prints `lease` and names `topics` unknown (`help topics` alone still lists).
- The scratch project was removed; no background task or board was started; the worktree is clean at 411c0a2.
