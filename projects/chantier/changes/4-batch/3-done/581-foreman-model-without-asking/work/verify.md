# CR-581 verification

Head: 82429e9f90db2da4afc8cc62b41e1271ae46e24d

PR https://github.com/gsemet/chantier/pull/584, base 132e222bc9e60b9259810d08ecd1a79f31e6c87d.
Worktree clean at that head (`git -C <worktree> status --porcelain`: empty; `rev-parse HEAD`: the SHA above).

Placeholders: `<worktree>` the CR's worktree, `<vf>` this Verifier's scratch folder under `work/scratch/`
(removed after the run), `<vm>` the matrix probe's. Every probe ran on throwaway repositories with no
`CHANTIER_*`, host, session or git variable of this session, HOME and the config home inside the
scratch folder. No gate was run: a local `scenario` gate of this CR was running and was not touched.

## 1. The `foreman:` line per host, shipped default and configured (spec 1, 2; evidence matrix)

SHA 82429e9. carried from 82429e9: same head, no move since the matrix probe (`work/verifier/matrix-r2.md`).
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`

```text
claude, shipped        foreman: model=sonnet (claude-sonnet-5-5, Claude Sonnet 5.5) effort=medium
claude, opus/high      foreman: model=opus (claude-opus-5-5, Claude Opus 5.5) [surface project] effort=high [surface project]
claude, repository     foreman: model=haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository] effort=medium
claude, surface effort foreman: model=sonnet (claude-sonnet-5-5, Claude Sonnet 5.5) effort=low [surface]
t3code, shipped        foreman: model=claude-sonnet-5-5 (claude-sonnet-5-5, claude-sonnet-5-5) effort=medium
t3code, provider/model foreman: model=claudeAgent/claude-opus-5-5 (...) [surface project] effort=medium
t3code, codex/high     foreman: model=codex/gpt-5.6-sol (...) [surface project] effort=high [surface project]
t3code, inherit        foreman: model=inherit (inherit, Inherit parent thread) [surface project] effort=medium
copilot, shipped       foreman: model=claude-sonnet-5.5 (claude-sonnet-5.5, Claude Sonnet 5.5)
copilot, configured    foreman: model=claude-opus-5.5 (claude-opus-5.5, Claude Opus 5.5) [surface project]
copilot, effort        exit 2: projects/p/chantier.yaml:5: role "foreman": Copilot cannot start an agent with an effort (references/hosts/copilot.json, row "effort-at-start"): remove "effort" for foreman under hosts.copilot.roles
count of `foreman:` lines in each passing run: 1
```

## 2. Before and after, resets and bad values

SHA 82429e9 (base 132e222b). Command: `python <vf>/probe.py`, running `python -m chantier playbook` with
`PYTHONPATH` on the base tree (`git archive 132e222b`) or on `<worktree>`'s `src`.

```text
base, claude / t3code / copilot: exit 0, foreman lines []
head, same three hosts: the three shipped lines of claim 1
claude `foreman: {effort: default}` and `cr-driver: {effort: default}`:
  cr-driver: agent=chantier:cr-driver model=(its file's) effort=(none) [reset in repository]
  foreman: model=sonnet (...) effort=(none) [reset in repository]
`model: default, effort: high`: foreman: model=sonnet (...) effort=high [repository]
`foreman: default`: the shipped line, effort=medium
`model: gpt-nope`: exit 2, chantier.yaml:5: role "foreman": model "gpt-nope" is unknown on Claude Code; known: claude-opus-5-5 (...), claude-sonnet-5-5 (...), claude-haiku-5-5 (...)
`effort: huge`: exit 2, chantier.yaml:5: role "foreman": effort "huge" is not one of low, medium, high, xhigh, max
```

## 3. The refused keys; nothing else gains them

SHA 82429e9. carried from 82429e9: same head (`matrix-r2.md`, three hosts each; `config.put` too).
Command: as claim 1.

```text
agent, escalation, skills, tools under foreman, on claude, t3code and copilot (12 cells): exit 2,
  projects/p/chantier.yaml:5: role "foreman": "<key>" is not set on a session, which is not an agent: one of model, effort
chief-of-staff, griller: exit 2, projects/p/chantier.yaml:4: role "<name>" is not one of the plugin's roles: board-griller, coder, conflict-resolver, cr-driver, debugger, demo-explorer, foreman, ...
config.put foreman agent / escalation -> 409, file unchanged: True
```

## 4. The Foreman is a session by data, never an agent

SHA 82429e9.
Command: `git diff -U4 132e222b..82429e9 -- skills/chantier/roles.yaml`; then the same range over the CLI's
`src/` and `roles.yaml` without i18n and DESIGN.md, `| grep -niE "^[+-].*foreman"`.

```text
roles.yaml, role foreman: + session_model: true
changed lines of the CLI naming the Foreman: none
```

Command: `python <worktree>/scripts/roles_check.py` (the `just roles` recipe's script)

```text
roles: 18 roles, 15 wrappers on 2 hosts agree
exit 0
```

Command: `git diff --stat 132e222b..82429e9 -- agents com.github.copilot/agents .../board/api/protocol.json skills/chantier/references/configure.md`

```text
(empty)
```

Command: probe of claim 2, lines of `playbook` naming foreman, base then head: the same three Chief of
Staff prompt lines (retro-critic, spec-critic, spec-writer); the head adds only the `foreman:` line.

## 5. `playbook --batch` keeps the batch's Foreman; no `team:` line for it

SHA 82429e9. carried from 82429e9: same head (`matrix-r2.md`). Command:
`chantier open <cr>`, the file changed, then `playbook` and `playbook --batch batch-01`.

```text
claude  opened opus/high, file removed:  playbook -> shipped line; --batch -> model=opus ... [repository] effort=high [repository]
t3code  opened claudeAgent/claude-opus-5-5/high, file removed: --batch keeps it
copilot opened claude-opus-5.5, file removed: --batch keeps it
each host opened on the shipped default, file then written: --batch -> the shipped line
```

The matrix's `take` and `handoff` printed no `team:` line at all there, so the non-vacuous proof is the
test with a configured `coder` beside the Foreman (claim 8):
`test_a_batch_keeps_its_foreman_and_no_driver_is_told_of_it` (claude, t3code) asserts the `team:` roles of
`take` and `handoff` are exactly `["coder"]`; `team_lines` (`playbook/lines.py:263`) skips `start == "session"`.

## 6. A batch opened before this change, and an older version reading the key (PR: Known gaps, Blast radius)

SHA 82429e9. Command: `python <vf>/probe.py` (batch opened by the base code, read by the head's).

```text
claude: playbook --batch batch-01 -> foreman: model=sonnet (claude-sonnet-5-5, Claude Sonnet 5.5)   (no effort)
t3code: playbook --batch batch-01 -> foreman: model=claude-sonnet-5-5 (...)                          (no effort)
live playbook there -> effort=medium
```

Command: `python <vf>/older.py`: a `chantier.yaml` with `hosts.<host>.roles.foreman.model: default`.

```text
base code, claude / t3code / copilot: exit 2, chantier.yaml:4: role "foreman" is not one of the plugin's agents: board-griller, coder, ...
head code, same files: exit 0, the shipped foreman line
```

## 7. The board's Models tab, drawn (spec 5)

SHA 82429e9. Command: `python <vf>/board.py`, a host background task: `python -m chantier --project <vf>/s/projects/p serve --port 0 --host 127.0.0.1 --stop-idle` from `<worktree>`'s `src`, the page read in headless
Chrome and compared with `config.get`.

```text
board: pid 3268 port 56285; served source: the worktree's; view writable: True
claude, copilot, t3code: drawn roles equal the view's, same order (16 rows)
view foreman: session true, start "session", agent null, model claude-sonnet-5-5 / claude-sonnet-5.5 / claude-sonnet-5-5, layer defaults, escalation.allowed false
drawn foreman: agent cell "", escalation cell "", one field: select:model:enabled (claude, copilot), input:model:enabled (t3code); "session, not an agent: the model is given at its start"
drawn coder fields: agent, model, escalation
save through the page: claude -> claude-opus-5-5, t3code -> claudeAgent/claude-opus-5-5
  notes: wrote projects/p/chantier.yaml / applies at the next batch
  chantier.yaml holds hosts.claude.roles.foreman.model and hosts.t3code.roles.foreman.model
  journal: config@1 board hosts.claude.roles.foreman.model claude-sonnet-5-5 -> claude-opus-5-5
  journal: config@1 board hosts.t3code.roles.foreman.model claude-sonnet-5-5 -> claudeAgent/claude-opus-5-5
POST server.stop (header key <key>) -> 200 {"stopping":true,"pid":3268}
server exit code 0; recorded PID 3268 alive: False; server entry present: False; port answers: False
```

Screenshots, each opened: project `p`, no path, no user or home folder name:
`work/verifier/evidence/models-claude.png`, `models-copilot.png`, `models-t3code.png`,
`models-t3code-saved.png`. The Driver's `evidence/models-tab-foreman-row.png` was opened too: same row,
same look. The saves of all three hosts over the API: carried from 82429e9 (`matrix-r2.md`, same head).

`protocol.json` is unchanged (claim 4); `config.get`'s rows gain `session` and the new row: an addition.
`clients/web/DESIGN.md` gains the paragraph on a `session` row, which matches the drawn page
(`git diff 132e222b..82429e9 -- .../clients/web/DESIGN.md`).

## 8. Tests: pass at the head, fail on the previous code

SHA 82429e9. Command: `python -m pytest skills/chantier/scripts/cli/tests/{test_session_models,test_playbook_layers,test_playbook_timing,test_brief_bytes,test_help_topics,test_t3code_host,test_board_config}.py -q -p no:cacheprovider`

```text
157 passed in 127.82s
```

Same head test files (without the unchanged test_board_config) over the base tree's code
(`PYTHONPATH` and `--rootdir` on `<vf>/b`; `chantier.__file__` confirmed there):

```text
26 failed, 109 passed in 43.42s
failed: the 21 cases of test_session_models, 4 of test_playbook_layers, 1 of test_t3code_host
```

The changes of test_brief_bytes, test_help_topics (byte figures) and test_playbook_timing (a helper) pass
on the base, as figures and helpers would.

## 9. Host rows and cards (spec 3, 4)

SHA 82429e9. Command: a python read of `references/hosts/*.json`, row `start-foreman`.

```text
claude-code.json start-foreman | mark untested | model words []
copilot.json start-foreman | mark untested | model words []
t3code.json start-foreman | mark untested | model words []
```

Command: `grep -n "foreman:\` line|another model|other than the configured|explicit yes" skills/chantier/references`
and `sed -n` of the lines found.

```text
hosts/claude-code.json:12  `model`, `effort`: the `foreman:` line's start value and effort; ...
hosts/copilot.json:11      `create_session` with `model` = the `foreman:` line's start value, ...
hosts/t3code.json:12       `modelSelection`: the `foreman:` line's model (`<provider>/<model>`, a bare id being Claude's), effort in `options`; `inherit`: no model.
chief-of-staff.md:18       item 6: a model other than the configured one: ask first, directly, naming role, model and effect on cost; only an explicit yes, for that role and model; never a vague or indirect phrase, a grant of autonomy or a notice after the start; already a yes: a written model, the escalation, the next fallback; start the Foreman only with the `foreman:` line, checked before the start
concepts.md:80             "No other model without the user's yes": the same rule for every parent; silence is none; a parent that cannot ask starts on the configured model or sends the question on
foreman.md:13              "another model only on the user's yes, by an ask"
topics/foreman-start.md:5  step 4: the model and effort of the `foreman:` line of `playbook --batch`, passed explicitly and compared before the call; restart, switch back, reused session; read back by `host model-ran-on`
```

`configure.md` unchanged (claim 4): it offers the printed roles, which now hold `foreman`.

## 10. Documentation (spec 6) and the PR's "docs updated too"

SHA 82429e9. Command: `git diff 132e222b..82429e9 -- docs CONTRIBUTING.md config/chantier.defaults.yml`

```text
defaults: foreman on claude (claude-sonnet-5-5, medium), t3code (same), copilot (claude-sonnet-5.5, no effort); header comment on the session entry
agents-and-models.md: Foreman Copilot cell Claude Sonnet 5.5; T3 Code exception; effort paragraph; the "No other model without your yes" paragraph
CONTRIBUTING.md: the model is in config/chantier.defaults.yml, read by playbook
web-board.md: the foreman row of the Models tab
hosts.md, tutorial-claude-code.md: the sentences "all roles inherit" and "chantier cannot configure" corrected
proofs/claude-code.md, proofs/t3code.md: say the start with these parameters was not seen
```

## 11. The PR's description and gates

SHA 82429e9. `gh pr view 584`: OPEN, draft, head 82429e9f..., base 132e222b...; the posted body equals
`work/pr-body.md`, "Closes #582", no image. Its before/after table, Blast radius and Known gaps agree with
claims 1, 6, 7 and 9.

Local gates, cited by the logs' first line (they are the pre-push runs) and by `handoff CR-581`:

```text
check-82429e9.log        first line: uvx ruff@0.17.5 format --check skills scripts
                         3850 passed, 39 skipped in 238.20s; release-notes ... ok
eval-dry-run-82429e9.log first line: uv run --locked python evals/kit/dry_run.py
                         dry run: 35 of 35 cases as expected
handoff CR-581: before first push at 82429e9: just check: pass / just eval-dry-run: pass
                r2 approved at 132e222b..., committed as 82429e9f...
```

CI as read by `gh pr view 584 --json statusCheckRollup` when judged: `just check (ubuntu-latest)`,
`just scenario (ubuntu-latest)`, `just eval-dry-run (ubuntu-latest)` SUCCESS; `just check (macos-latest)`
and `(windows-latest)` IN_PROGRESS. The PR does not claim them green. The local long gate was still running.

## 12. Description pass: the posted body of PR 584

SHA 82429e9. A short pass; claims 1 to 10 are not judged again. Supersedes the CI and long gate state of claim 11.

Command: `gh pr view 584 --json body,headRefOid,files`, `gh api repos/gsemet/chantier/pulls/584` (body_html),
and the body diffed with `work/pr-body.md`.

```text
head 82429e9f90db2da4afc8cc62b41e1271ae46e24d, base 132e222b..., OPEN, draft
posted body equals work/pr-body.md (one trailing newline aside); STALE marks and home paths: 0; images: none
rendered: headings, table, fenced yaml, lists, one <details> with its summary and task list, closed at the end
layout: Summary, Issues References, Deliverables, Blast radius, Autonomous decisions, Known gaps; the rest folded
```

Command: `git diff 132e222b..82429e9` over references, roles.yaml, config, evals, docs and the CLI's `src/`;
read against the body, `02-answers.md` and `work/coder/r1.md` "Open points".

```text
Deliverables "before" column: Claude row named the model, T3 Code "optional `modelSelection`", Copilot claude-opus-5.5: as the diff's removed lines
start-foreman on T3 Code: mark proved -> untested; foreman-start.md: a stopped session on another model: start a new one
unknown-role refusal: "agents" -> "roles"; quiz.py: --model needed for chief-of-staff and griller only
Human decisions agree with 02-answers.md (Q1, Q2, Q3, Q4, Q5, Q7, Q8)
Known gaps: both UNVERIFIED claims, the coder's open points, the older batch (claim 6), grill-critic.md:5, no screenshot
```

Command: `gh pr checks 584`

```text
just check (ubuntu-latest), (macos-latest), (windows-latest): pass
just eval-dry-run (ubuntu-latest): pass; just scenario (ubuntu-latest): pass
```

Command: first and last lines of `work/gates/*.log`; `chantier handoff CR-581`; `chantier log CR-581`.

```text
20261208-200247.log  first: gate CR-581 branch chantier/batch-34/cr-581-... head 82429e9f90db2da4afc8cc62b41e1271ae46e24d
                     $ just scenario; last: result: pass at 82429e9f90db2da4afc8cc62b41e1271ae46e24d
check-82429e9.log    first: uvx ruff@0.17.5 format --check skills scripts; 3850 passed, 39 skipped
eval-dry-run-82429e9.log  first: uv run --locked python evals/kit/dry_run.py; 35 of 35 cases as expected
handoff: [x] long gate passed, [x] verdict VERIFIED, before first push at 82429e9: check and eval-dry-run pass
log: r2 inspector approved at 132e222b...; r2 approved at 132e222b..., committed as 82429e9f... (Review box)
```

Notes, neither fails the description:
- Human decisions says "effort medium ... on every host, Copilot included": Copilot takes no effort. The
  Deliverables table shows its line without one; "effort medium where the host takes one" would be exact.
- `evidence/playbook-foreman-lines.log`, named in Internal references, still has a header naming 132e222b with an
  uncommitted change; the proof of "after at 82429e9" is claim 1 above.

## Not proved

- A real Foreman start with the printed model and effort, on any host (PR: Known gaps).
- That a Chief of Staff follows the card rule (by decision, no CLI check; Known gaps).

## For the Driver (none of these fails a claim)

- `evidence/playbook-foreman-lines.log` says in its header "head 132e222b... with the round's uncommitted
  change", while the Test plan says "after at 82429e9"; claims 1 and 2 hold that proof at 82429e9.
- The PR says `foreman` is a role of the kind "session": in `roles.yaml` its `kind` stays `steering` and the
  flag is `session_model: true`.
- `references/topics/grill-critic.md:5`, unchanged and outside the specification's list, still says "A
  user's word for another model for one run: start it": looser than the new direct-question rule.

VERIFIED
