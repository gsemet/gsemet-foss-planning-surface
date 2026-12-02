# CR-536 verification

Head: 6bf92dc10f23fd5471c74025fe647cbe16a22719

Judged at the restack head `6bf92dc` (move `691f916..8e93914`, conflict, then restacked on CR-535 `a4b692d`).
Neighbours read: CR-520 (`c8c86c7c`) now makes the steering, Griller and Driver briefs *name* their host rows on one line
instead of printing them; CR-535 and the CoS status card change nothing this CR touches.
Runs: the head's code, `uv run --no-sync --project <worktree> chantier --project <planning project> brief griller`
(the live batch records host `t3code`, which wins over `CHANTIER_HOST`; the `claude` host is covered by the structure test).
Copies: `verifier/evidence/griller-brief-t3code.md` (and `-claude.md`, same run: batch host t3code), `verifier/evidence/just-check.log`.
Long gate: waived (O-11, stack; validated by CR-548), not run.

## 1. The Griller's facts hold the `session title:` line built by the rule (6bf92dc)

`hostname` on this machine -> `battlestation`; expected code `Battle` (first label, first 6 characters, first letter uppercase), project `chantier` -> `Chantier`.

```text
$ grep -n "session title" verifier/evidence/griller-brief-t3code.md
session title: [Battle] 💬 Chantier · Griller        (under === facts, after the CLI/repo/host/prompt lines)
```

The five name cases (`mac`->`Mac`, `BattleStation`->`Battle`, `gaetans-macbook.local`->`Gaetan`, `studio`->`Studio`, `box.example.org`->`Box`) are the parametrized test below, whose expected titles are literals in the test's cases.

## 2. The card holds the three start steps in order and no longer the pointer (6bf92dc)

```text
$ sed -n '/^## Start/,/^## How you grill/p' verifier/evidence/griller-brief-t3code.md
1. **Seat.** Read it: `$CHANTIER seat` (`help seat` ...). A Griller takes no seat; ...
2. **Title.** Rename the session to the facts' `session title:` line by the host's means (`$CHANTIER host set-own-title`); a host that cannot rename: nothing, no workaround. The rule's home: `help titles`.
3. **Subject.** Once the user's subject is known, add a few of their words (not a slug) after the title, ` · <subject>`, and rename the session again by the same means.
$ grep -c "Your seat and title: \`help seat\`, \`help titles\`" verifier/evidence/griller-brief-t3code.md
0
```

Step 2 names `$CHANTIER host set-own-title` (the moved neighbour, CR-520, names the rows rather than printing them) instead of "the `set-own-title` row below". The means exists: see claim 3.

## 3. The host row for renaming is reachable from the Griller's brief (6bf92dc)

```text
$ sed -n '/=== host rows/,$p' verifier/evidence/griller-brief-t3code.md
=== host rows: t3code
`$CHANTIER host <capability>` prints one: set-own-title, start-spec-critic, end-turn-background, compact, reload-after-compact
$ chantier host set-own-title        (head's CLI, live batch host t3code)
set-own-title: Set a session's own title (proved)
  `t3_thread_update` with `action: "rename"` and `title: "<title>"` ...
```

`skills/chantier/references/hosts/{claude-code,copilot,t3code}.json` each carry `set-own-title` with `griller` in `roles` (marks untested, untested, proved; no mark moved: `git diff` touches no `hosts/` file).

## 4. The Chief of Staff's brief holds no `session title:` line; no other role changed (6bf92dc)

`git diff <base>..HEAD` touches `brief.py` (`griller_title`, `_facts` branch for `griller` only), `griller-skill.md`, `roles.yaml` (the griller's `rows` only), `test_brief.py`, `test_brief_bytes.py`. The test asserts `"session title:" not in chief`; it passed (claim 5).

## 5. Structure tests, byte figure, `just check` (6bf92dc)

```text
$ uv run --locked --group dev pytest -q -n auto tests/test_brief.py tests/test_brief_bytes.py tests/test_card_names.py tests/test_card_homes.py
87 passed in 9.01s
$ uv run --locked --group dev pytest -q -s tests/test_brief_bytes.py -k griller
brief-bytes role=griller bytes=5614   ; 2 passed
$ just check          (verifier/evidence/just-check.log)
3219 passed, 39 skipped in 500.33s ; release-notes ... ok ; exit=0
```

`BRIEF_BYTES["griller"]` goes 5,100 -> 5,700: the measure on the `claude` host is 5,614, rounded up to the next 100, as the specification says.
`just eval-dry-run`: CI job `just eval-dry-run (ubuntu-latest)` pass at `6bf92dc` (`gh pr checks 512`, run 46826829113, whose headSha is the head); the local log `work/gates/eval-dry-run.log` ends `dry run: 26 of 26 cases as expected` (its head not named in its first line: not relied on). The macOS job was still pending when read; not judged.

## 6. The PR description is consistent with the diff at the head: FAILED (6bf92dc)

`gh pr view 512 --json body` (pushed description) says:
- "the Griller's brief byte ceiling ... goes from 6,500 to 7,300: the brief measures 7,244 bytes ... at the base of this branch"; the diff at the head moves it **5,100 -> 5,700** (measure 5,614), since CR-520 cut the briefs.
- "the host's `set-own-title` row printed in the brief" / the Deliverables block quotes step 2 as "(the `set-own-title` row below)" and a printed `set-own-title:` row under `=== host rows`; at the head the card says `$CHANTIER host set-own-title` and the brief only names the row on one line (claims 2 and 3).
- the Test plan and Deliverables proofs are all "at `691f916`" (`just check` 3102 passed, "Verified at `691f916`", "CI green at `691f916`"), with no `carried from <sha7>: <reason>`; the head is `6bf92dc`.
- the Known gap "The Griller's byte ceiling was measured at the base of this branch; the rewrites ... below it can change the measure" is now exactly what happened and is not updated.

`help verifier-description`: a description inconsistent with the diff at the pushed head, or a proof that names no head or a carried one, fails. The code and tests are correct; the description must be refreshed (ceiling figures, step 2 wording, host-row wording, proof SHAs or `carried from`).

NOT VERIFIED
