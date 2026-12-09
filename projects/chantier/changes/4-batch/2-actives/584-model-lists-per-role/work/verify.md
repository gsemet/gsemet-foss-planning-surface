# Verification of CR-584 (PR 593)

Head: d09f50aa1fad61d1a91b486f165e88499dd803fa

Verdict in one line: the one failure of the judgment at 6f99a2b (`just check`, and the test plan line
claiming it) is fixed; the behaviour claims are carried; VERIFIED.

`<worktree>` is the CR's worktree, `<CR>` the CR folder, `<ev>` is
`<CR>/work/verifier/evidence/head-6f99a2b/`, `<ev2>` is `<CR>/work/verifier/evidence/head-d09f50a/`.
Each claim names the SHA it was judged at. The CR's worktree was left untouched (clean, at d09f50a).

## Judged at d09f50a

### M1. The move since the last judgment is one test file, on the same base (d09f50a)

Commands: `git -C <worktree> diff --stat 6f99a2b3 d09f50aa`;
`git -C <worktree> range-diff 7fc12a6d..6f99a2b3 7fc12a6d..d09f50aa`;
`git -C <worktree> merge-base d09f50aa 7fc12a6d`; `git -C <worktree> rev-parse origin/<CR-587 branch>`

```text
skills/chantier/scripts/cli/tests/test_brief_bytes.py | 6 +++---
1 file changed, 3 insertions(+), 3 deletions(-)
1:  6f99a2b3 = 1:  6f99a2b3 feat: ordered model lists per role
-:  -------- > 2:  d09f50aa test: raise the coder and verifier brief figures
7fc12a6de38de19adc96392c1698c07a2addc6c2   (merge base)
7fc12a6de38de19adc96392c1698c07a2addc6c2   (CR-587's remote head)
```

The diff raises `coder` 4_200 to 4_300 and `verifier` 6_400 to 6_500, and the docstring's "nine"
to "eleven".

### F1 judged again. `just check` passes at the head: YES (d09f50a)

Command: a local clone of the repository under `<CR>/work/scratch/q`, `git checkout --detach d09f50aa`
(removed afterwards), then `just --justfile <export>/justfile --working-directory <export> check`,
on Windows. Full output: `<ev2>/just-check.log`.

```text
877 files already formatted
All checks passed!
Success: no issues found in 619 source files
Checked 190 files in 255ms. No fixes applied.
3860 passed, 39 skipped in 331.49s (0:05:31)
release-notes: docs/release-notes/2026-12-04-v0.16.0/release-notes.md ok
[exit 0]
```

Same clone, `just ... test skills/chantier/scripts/cli/tests/test_brief_bytes.py`:
`20 passed in 60.87s` (at 6f99a2b: 2 failed, 18 passed).

### C12. The PR's description, as posted (d09f50a)

- Command: `gh pr view 593 --repo gsemet/chantier --json body -q .body | diff - <CR>/work/pr-body.md`:
  the only difference is one trailing empty line. `--json headRefOid,baseRefName,isDraft,state`:
  d09f50aa1fad61d1a91b486f165e88499dd803fa, the CR-587 branch, draft, OPEN.
- "`just check` (3860 passed, 39 skipped)" at `d09f50a`: the same counts as F1's run.
- "`just eval-dry-run` (35 cases) ... (carried from `b76c21b`)": `<CR>/work/eval-dry-run-prepush.log`
  ends `dry run: 35 of 35 cases as expected`, `EXIT 0`; `gh pr checks 593` shows
  `just eval-dry-run (ubuntu-latest) pass` on run 48195415312 at this head.
- "Eleven pinned brief sizes were raised by 100 bytes": `git -C <worktree> diff 7fc12a6d d09f50aa --
  .../test_brief_bytes.py` raises cr-driver, stack-driver, coder, debugger, inspector, investigator,
  verifier, spec-writer, spec-critic, griller and foreman, each by 100.
- "Review: approved at `6f99a2b`": `chantier log CR-584`:
  `r3 approved at 6f99a2b37fc625c2bda3cdc16916863571d435a3, committed as d09f50aa`.
- "Verified at the pushed head" and "CI green at the pushed head" are unchecked.
- The proofs marked `carried from b76c21b` (matrix, the two real starts) rest on a patch the
  rebase left unchanged (C1) plus one test-only commit (M1).

## Carried

### C1. The patch is the one judged at b76c21b (6f99a2b)

carried from 6f99a2b: that commit is unchanged under d09f50a (M1)

Command: `git -C <worktree> range-diff 99d463eb..b76c21b 7fc12a6d..6f99a2b3`

```text
1:  b76c21b3 = 1:  6f99a2b3 feat: ordered model lists per role
```

`git -C <worktree> diff --stat 99d463eb 7fc12a6d`: ci.yml, CONTRIBUTING.md, evals/README.md,
justfile, pyproject.toml, uv.lock and the cards coder.md, inspector.md, verifier.md (9 files; no
CLI source, config or agent file).

### C2. Shipped lists, before and after (6f99a2b)

carried from 6f99a2b: no shipped list or agent file moved (the move is one test file, M1)

Command, for each of 7fc12a6d and 6f99a2b3:
`git -C <worktree> show <sha>:config/chantier.defaults.yml | grep -cE "model: inherit|escalation: inherit"`

```text
7fc12a6d: 18   (T3 Code runs the parent's model; retro-critic claude-opus-5-5 on claude)
6f99a2b3: 0
```

The critics' lists follow the user's correction: claude `[claude-fable-5-2, claude-opus-5-5]`;
t3code `[claude-fable-5-2, gemini-4-neon, gpt-6.2-astra, claude-opus-5-5, gpt-6.1-sol]`; copilot the
same in its own spelling. `git -C <worktree> grep -nE "^model:" 6f99a2b3 -- agents com.github.copilot/agents`:
retro-critic and spec-critic declare Fable 5.2 on both hosts, spec-writer and board-griller Opus 5.5,
every other Claude agent claude-sonnet-5-5.

### C3. Host and default matrix, `playbook` and one `brief` start block per cell (6f99a2b)

carried from 6f99a2b: no CLI source or configuration moved (the move is one test file, M1)

Command: `uv run --no-sync --project <worktree> python <CR>/work/scratch/verifier_matrix_r3.py <worktree>`
Output (`<ev>/checks.txt`, 480 PASS, 0 FAIL; full output of each cell in `<ev>/A-*` to `G-*`):

```text
A: 60/60   B: 15/15   C: 72/72   C-E: 17/17   D: 69/69   E: 71/71
F: 87/87   G: 16/16   fallback: 33/33   live: 29/29   setup: 11/11
```

- Claude Code, shipped: `retro-critic: ... model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (...) effort=medium`.
  A user list replaces it with its layer (`B-claude-user-list.txt`).
- T3 Code, Claude, Gemini only and OpenAI only offered, shipped and user list: each role takes its
  column. Gemini only: `coder: ... model=antigravity/gemini-4-carbon skipped=claude-sonnet-5-5 (not offered), gpt-6.1-sol (not offered) escalation=antigravity/gemini-4-neon ...`,
  `foreman: model=antigravity/gemini-4-carbon ... effort=medium`.
- T3 Code, none offered (exit 2, no prompt):
  `error: role "coder": none of its models is available: claude-sonnet-5-5, gemini-4-carbon, gpt-6.1-sol; add one under hosts.t3code.roles.coder.model, or set model: inherit there to run the parent's model`
- T3 Code spelling and provider: `brief coder CR-101 --offered antigravity/claude-sonnet-5-5 --offered claudeAgent/claude-sonnet-5.5 --provider claudeAgent`
  prints `model: claudeAgent/claude-sonnet-5.5 ...` and `escalation: none of its models is available: ...`, exit 0.
  Without `--offered`: `offered: not told (pass --offered <provider>/<model>)`.
- Flags off T3 Code: `error: --offered and --provider are for T3 Code only: this host is Claude Code` `[exit 2]`.
- Critics with Fable not offered: Opus when only Claude is offered, `codex/gpt-6.1-sol` when only
  Sol and Terra are (`CE-t3-critics-correction.txt`).
- Copilot: shipped lists, a user list, identifiers outside the catalog accepted and marked generic,
  contract lines in the brief file (`F-copilot-critic-contract.txt`); malformed, `inherit`, and the
  user's own agent with a model refused, e.g.
  `chantier.yaml:6: role "retro-critic": Copilot cannot start a named agent with a model (...)` `[exit 2]`.

### C4. `fallback` is refused (6f99a2b)

carried from 6f99a2b: no CLI source moved (the move is one test file, M1)

Same command; `<ev>/X-fallback-{claude,copilot,t3code}.txt` (three hosts, three layers, `default`
and `open` included):

```text
$ chantier brief coder CR-101
error: brief: the configuration (chantier.yaml) is not valid (1 problems)
chantier.yaml:3: hosts.claude.fallback is gone: write each role's list instead, hosts.claude.roles.<role>.model: [<first>, <next>], and remove "fallback"
[exit 2]
```

`git -C <worktree> ls-tree -r --name-only 6f99a2b3 | grep -i fallback`: no file (exit 1).

### C5. A list changed after `open` shows in the next `brief` (6f99a2b)

carried from 6f99a2b: no CLI source moved (the move is one test file, M1)

Same command; `<ev>/X-live-claude.txt` (and copilot, t3code), `batch.json` unchanged:

```text
# as opened      model: sonnet (claude-sonnet-5-5, ...)   effort: medium
# list written   model: opus (claude-opus-5-5, ...)       effort: low
# list changed   model: fable (claude-fable-5-2, ...) next=opus (...)
# list removed   model: sonnet (claude-sonnet-5-5, ...)
```

### C6. A batch record of the old shape reads (6f99a2b)

carried from 6f99a2b: no CLI source moved (the move is one test file, M1)

`<ev>/Y-old-record.txt`: a batch opened and taken by the code of 99d463eb (record holds models,
escalation and effort) on claude, t3code and copilot; with the head's code `status`,
`playbook --batch batch-01`, `brief coder`, `brief cr-driver`, `round`, `handoff` and `next` each
exit 0, and the start blocks follow the current configuration.
Command: `uv run --no-sync --project <worktree> python <CR>/work/scratch/verifier_oldshape.py ...`;
21 commands of the head (7 per host), 21 `[exit 0]`, e.g. on copilot:

```text
[head] $ chantier brief coder CR-101
model: gpt-6.1-sol (gpt-6.1-sol, GPT-6.1 Sol)
escalation: claude-opus-5.5 (claude-opus-5.5, Claude Opus 5.5) (generic)
[exit 0]
```

### C7. Team lines carry no model, escalation or effort (6f99a2b)

carried from 6f99a2b: no CLI source moved (the move is one test file, M1)

`verifier_team.py`, `<ev>/T-team-lines.txt`, on a configuration setting model and effort too:

```text
$ chantier round CR-101 --lease 1
round 1 of 3 for CR-101
team: coder agent=my-coder [repository] skills=my-skill [repository]
```

`brief cr-driver CR-101 --lease 1`: `model: sonnet (claude-sonnet-5-5, Claude Sonnet 5.5)`,
`effort: medium` under `=== start`.

### C8. The format refusals (6f99a2b)

carried from 6f99a2b: no CLI source moved (the move is one test file, M1)

`<ev>/Z-format.txt`, each `[exit 2]` naming `chantier.yaml:5: role "..."`: empty list (`"model" is an
empty list: name at least one model`), a model twice, `inherit` in a list (`"inherit" stands alone`),
a model unknown on Claude Code, `escalation` on a role with none and on the foreman, an ambiguous or
malformed Copilot name and `inherit` there.

### C9. The web board: view data and Models tab, checked in a browser (6f99a2b)

carried from 6f99a2b: no CLI source or web client file moved (the move is one test file, M1)

Own throwaway surface, `serve --ui <worktree web> --port 0 --stop-idle --host 127.0.0.1` as a host
background task, source `<worktree>`.

`python verifier_api.py <worktree> view` (12 PASS, 0 FAIL, `<ev>/W-board-api-view.txt`):

```text
PASS claude fallback field kept and empty: {"layers": {"defaults": null, "surface": null, "surface project": null, "repository": null}, "effective": [], "layer": null, "overridden_by": null}
coder | ['claude-opus-5-5', 'claude-sonnet-5-5'] [surface project] | ... | esc ['claude-fable-5-2', 'claude-opus-5-5'] [surface project]
inspector | ['claude-haiku-5-5', 'claude-opus-5-5'] [repository]
```

`python verifier_browser.py ...`, headless Chrome (14 PASS, 0 FAIL, `<ev>/W-board-browser.txt`):

```text
PASS every cell matches the view data (27 lists: ids in order, no control, layer named; 30 one-value cells: one enabled control)
PASS no fallback block or word on the Models tab
PASS the config page says when a change applies: ["A batch is open (batch-01): a change of a model or escalation applies at the next start; a change of an agent, at the next batch."]
PASS French: the list's layer line: ["dans cet ordre (defaults)", ...]
PASS no script error on the page
```

Screenshots opened and read (table rows only, no user name or home folder): `<ev>/W-models-claude.png`,
`W-models-t3code.png`, `W-models-copilot.png`.

### C10. A change of `fallback` is refused; saves behave (6f99a2b)

carried from 6f99a2b: no CLI source moved (the move is one test file, M1)

`python verifier_api.py <worktree> put` (21 PASS, 0 FAIL, `<ev>/W-board-api-put.txt`):

```text
PASS config.put claude fallback=[] refused 409: 409 hosts.claude.fallback is gone: write each role's list instead, ...
PASS config.put with a list value is refused: 400 'value' is a text, or null to inherit
PASS the refused puts wrote nothing
PASS a model save says it applies at the next start: ["wrote projects/demo/chantier.yaml", "applies at the next start"]
PASS the lists and comments of the other keys are kept
```

Also: three hosts, three `fallback` values each refused 409; a read-only key gets 403. The told line
of a journal `config@1` says "applies at the next start" for a model or escalation, "at the next
batch" for an agent, and an old `.fallback` line stays readable (`<ev>/W-config-told-lines.txt`).

Stop: `python verifier_api.py <worktree> stop`: `server.stop: {"stopping": true, "pid": 26448}`,
the server entry gone, the address no longer answers; PID gone, background task ended (exit 0),
headless Chrome ended, scratch boxes removed.

### C11. Cards, rules and documentation (6f99a2b, spot checks by text)

carried from 6f99a2b: no card, rule or documentation file moved (the move is one test file, M1)

- `git -C <worktree> show 6f99a2b3:skills/chantier/references/floor.md`: `3. No model outside the
  role's list without the user's yes to that model; no look-alike tool or agent.`
- `git grep -n "escalation: no model can start" 6f99a2b3 -- skills/chantier/references`:
  `concepts.md:155` and `topics/trouble-worker.md:7` stop the unit and ask the user.
- `git grep -niE fallback` over AGENTS.md, CONTRIBUTING.md, README.md, docs and the cards: what is
  left is the refusal of the old key, the protocol's empty field, the `fallback-start` row, the
  `fallback:` note of a switch and unrelated uses of the word.
- `git grep -nE "playbook. printed|every role is .?.?inherit|a bare id being Claude|Fable on request" 6f99a2b3 -- skills docs README.md`:
  none of those wordings; the matches left for `$CHANTIER playbook` are reads, not starts.
- `docs/proofs/t3code.md` holds the three spelling trials and the `thought_level` values, dated
  2026-12-08.

## Not proven by me

- The two real starts (Gemini investigator on T3 Code, retro critic on `claude-fable-5-2` under
  Claude Code): the Driver's record `<CR>/evidence/real-starts.md`, made at b76c21b. I did not rerun
  them or read the hosts' own records, and the earlier matrix probe did not cover them.
- CI at d09f50a: not complete when last read (ubuntu check, both Windows halves and eval-dry-run
  pass; both macOS halves and scenario pending); the Driver reads it. `just scenario` is the pipeline's long
  gate and I did not run it: no local run is owed here (CR-589 stacks above), and
  `chantier handoff CR-584` shows `[ ] long gate passed`.
- `just roles`: not run.

## Noted, no claim failed

- With a `fallback` key in the file, `playbook --batch` exits 0 and prints
  `models: not readable: <the gone line>` (6f99a2b).
- `playbook --batch` still heads its output "chantier.yaml as batch-01 opened it" while the models
  are read live (6f99a2b).

VERIFIED
