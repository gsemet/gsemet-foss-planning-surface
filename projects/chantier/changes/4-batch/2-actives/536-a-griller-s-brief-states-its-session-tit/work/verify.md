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

Re-judged after the description's correction. The forge copy equals `work/pr-body.md` (`gh pr view 512 --json body`, saved as `verifier/forge-body.md`; `diff` differs by one trailing blank line only). PR head `6bf92dc10f23fd5471c74025fe647cbe16a22719`, draft, base the CR-535 branch.
Fixed since the earlier pass, checked here: the ceiling (`5,100 -> 5,700`, 5,614 bytes = `test_brief_bytes -s -k griller` at the head, run 1 below); step 2 quoted as `$CHANTIER host set-own-title` (card at the head, run 2); the host row named on one line, not printed (run 2: `=== host rows: t3code` / `$CHANTIER host <capability>` prints one: set-own-title, ...); the proofs name `6bf92dc` or `carried from 691f916` with a reason; CI at `6bf92dc` (`gh pr checks 512`: 5 of 5 pass, run 46826829113); Known gaps updated.

```text
run 1  $ uv run --locked --group dev pytest -q -s tests/test_brief_bytes.py -k griller   -> brief-bytes role=griller bytes=5614 ; 2 passed
       $ pytest -q -n auto tests/test_brief.py tests/test_brief_bytes.py                  -> 67 passed
run 2  $ chantier brief griller (uv --project <worktree>, batch host t3code), then grep the brief file
       10: 2. **Title.** ... (`$CHANTIER host set-own-title`) ...
       64: session title: [Battle] 💬 Chantier · Griller
       67: `$CHANTIER host <capability>` prints one: set-own-title, start-spec-critic, ...
```

Two defects remain (`help verifier-description`):

a. A role name is the doer of the work outside Internal references: Test plan, Evidence line: "the brief's text above, regenerated by the verifier on the T3 Code and Claude Code hosts". "Verifier" is a chantier role (pr-template, "The rules": no role as the one who did the work). Fix: "regenerated at `6bf92dc` on the T3 Code and Claude Code hosts".

b. A figure stated as fact does not hold at the head: Choices, last bullet: "the three steps (+554 bytes of card, measured before CR-520's cut, less the pointer they replace)". At the head, `git show HEAD:skills/chantier/references/griller-skill.md | wc -c` is 4267 against 3749 at the base (+518 net); the `## Start` section alone is 567 bytes, the pointer it replaces about 51; the title line is 49 bytes (`session title: [Battle] 💬 Chantier · Griller
`). 554 matches neither, and no proof carries it. Fix: state the figures of the head (+518 bytes of card net, +49 for the title line, +15 for the row's name; 5,614 in all) or drop the figure.

The code, tests, the card and the brief at the head are correct (claims 1 to 5; spot-checked again here, claim 5's runs and the brief's lines above).

NOT VERIFIED
