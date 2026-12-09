# CR-584 matrix probe, round 2

Head: b76c21b390e33ccaa3aaf17b917a1f47e3396d2e

VERIFIED: every cell below holds at this head. No verdict, no gate, no before and after, no PR
description check was run (matrix probe).

## How

Command (SHA b76c21b390e33ccaa3aaf17b917a1f47e3396d2e, worktree clean before and after):

    uv run --no-sync --project <worktree> python <CR>/work/scratch/verifier_matrix.py <worktree>

- Deviation from the launch prompt: it named "your detached worktree". My card forbids creating
  one for this, so the probe ran the CR's own worktree at the head (`git status --porcelain`
  empty). Before the first run `uv sync --locked --check` said "Would make no changes" and
  `import chantier` resolved inside the worktree's `skills/chantier/scripts/cli/src`.
- Throwaway git projects under `<CR>/work/scratch/vm/` (removed by the script), with their own
  HOME and `CHANTIER_CONFIG_HOME`; never the real surface. Each ran the real `file`, `open --mode
  stack`, `foreman set`, `take CR-101`, `order qa`, `take stack`, then `playbook` and `brief` for the
  16 roles. The batch has no release CR: the release-driver brief is by role only.
- Expected lists are copied by hand from the spec and the last section of 02-answers.md, not read
  from the shipped file.
- Captures and every single check: `<CR>/work/verifier/evidence/matrix-r2/` (`checks.txt`).
  Counts: A 60/60, B 15/15, C 72/72, C-E 17/17, D 69/69, E 71/71, F 87/87, G 16/16, fallback
  33/33, live 29/29, setup 11/11. In the outputs below `<box>` is the throwaway folder.

## A. Claude Code, shipped: PASS

SHA b76c21b3. `chantier playbook` and `chantier brief <role>` (`A-claude-shipped.txt`).

    coder: agent=chantier:coder model=sonnet (claude-sonnet-5-5, Claude Sonnet 5.5) escalation=opus (claude-opus-5-5, Claude Opus 5.5)
    retro-critic: agent=chantier:retro-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-5, Claude Opus 5.5) effort=medium
    spec-critic: agent=chantier:spec-critic model=fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-5, Claude Opus 5.5)

    $ chantier brief retro-critic --points <box>\cc\points.md
    model: fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-5, Claude Opus 5.5)
    effort: medium
    [exit 0]

All 16 roles match the Claude column. `--offered` and `--provider` are refused here
(`A-claude-flags-refused.txt`):

    error: --offered and --provider are for T3 Code only: this host is Claude Code
    [exit 2]

## B. Claude Code, user list: PASS

SHA b76c21b3. `chantier playbook` and `brief` after writing the lists in chantier.yaml
(`B-claude-user-list.txt`).

    coder: agent=chantier:coder model=opus (claude-opus-5-5, Claude Opus 5.5) next=fable (claude-fable-5-2, Claude Fable 5.2) [repository] escalation=fable (claude-fable-5-2, Claude Fable 5.2) [repository]
    spec-critic: agent=chantier:spec-critic model=sonnet (claude-sonnet-5-5, Claude Sonnet 5.5) [repository]
    # model: default
    $ chantier brief retro-critic --points <box>\cc\points.md
    model: fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-5, Claude Opus 5.5)

The layers `surface` and `surface project` of an external surface are shown the same way
(`X-surface-layers.txt`).

## C. T3 Code, Claude offered: PASS

SHA b76c21b3. `playbook` and `brief ... --offered claudeAgent/{claude-opus-5-5,claude-sonnet-5-5,claude-fable-5-2}`
(`C-t3-claude-shipped.txt`, all 16 roles on the Claude column).

    coder: agent=coder model=claudeAgent/claude-sonnet-5-5 skipped=gemini-4-carbon (not offered), gpt-6.1-sol (not offered) escalation=claudeAgent/claude-opus-5-5 skipped=gemini-4-neon (not offered), gpt-6.2-astra (not offered)
    retro-critic: agent=retro-critic model=claudeAgent/claude-fable-5-2 next=claudeAgent/claude-opus-5-5 skipped=gemini-4-neon (not offered), gpt-6.2-astra (not offered), gpt-6.1-sol (not offered) effort=medium

## D. T3 Code, Gemini only: PASS

SHA b76c21b3. `--offered antigravity/{gemini-4-neon,gemini-4-carbon,gemini-4-hydrogen}`
(`D-t3-gemini-shipped.txt`, all 16 roles on the Gemini column).

    $ chantier brief coder CR-101 --offered antigravity/gemini-4-neon --offered antigravity/gemini-4-carbon --offered antigravity/gemini-4-hydrogen
    agent: coder
    model: antigravity/gemini-4-carbon skipped=claude-sonnet-5-5 (not offered), gpt-6.1-sol (not offered)
    escalation: antigravity/gemini-4-neon skipped=claude-opus-5-5 (not offered), gpt-6.2-astra (not offered)
    effort: high
    [exit 0]

## E. T3 Code, OpenAI only: PASS

SHA b76c21b3. `--offered codex/{gpt-6.2-astra,gpt-6.1-sol,gpt-6.1-terra,gpt-5.6-luna}`
(`E-t3-openai-shipped.txt`, all 16 roles on the OpenAI column).

    coder: agent=coder model=codex/gpt-6.1-sol skipped=claude-sonnet-5-5 (not offered), gemini-4-carbon (not offered) escalation=codex/gpt-6.2-astra skipped=claude-opus-5-5 (not offered), gemini-4-neon (not offered)
    investigator: agent=investigator model=codex/gpt-5.6-luna skipped=claude-sonnet-5-5 (not offered), gemini-4-hydrogen (not offered)

## C to E: user list and stop line: PASS

SHA b76c21b3. A user list replaces the shipped one; with none of its models offered, `brief` stops
with the line of spec section 2, exit 2, and `playbook` prints the same line
(`C-t3-claude-user-list.txt`, `D-t3-gemini-user-list.txt`, `E-t3-openai-user-list.txt`,
`CE-t3-shipped-none-offered.txt`).

    model: codex/gpt-5.6-luna next=codex/gpt-6.2-astra
    escalation: none of its models is available: claude-sonnet-5-5, gemini-4-carbon
    [exit 0]
    error: role "coder": none of its models is available: claude-sonnet-5-5, gemini-4-carbon; add one under hosts.t3code.roles.coder.model, or set model: inherit there to run the parent's model
    [exit 2]

The remedy works (`model: inherit (inherit, Inherit parent thread)`, exit 0). With only a model of
no list offered, every role stops with the shipped list:

    $ chantier brief coder CR-101 --offered opencode/some-other-model
    error: role "coder": none of its models is available: claude-sonnet-5-5, gemini-4-carbon, gpt-6.1-sol; add one under hosts.t3code.roles.coder.model, or set model: inherit there to run the parent's model
    [exit 2]

The critics' corrected order of 02-answers.md holds (`CE-t3-critics-correction.txt`): Claude
without Fable gives `claudeAgent/claude-opus-5-5`, OpenAI without Astra gives `codex/gpt-6.1-sol`.

## F. Copilot, shipped: PASS

SHA b76c21b3. `playbook` and `brief` (`F-copilot-shipped.txt`).

    coder: agent=chantier-coder model=gpt-6.1-sol (gpt-6.1-sol, GPT-6.1 Sol) escalation=claude-opus-5.5 (claude-opus-5.5, Claude Opus 5.5) (generic)
    retro-critic: agent=chantier-retro-critic model=claude-fable-5.2 (claude-fable-5.2, Claude Fable 5.2) next=gemini-4-neon (generic), gpt-6.2-astra (generic), claude-opus-5.5 (claude-opus-5.5, Claude Opus 5.5) (generic), gpt-6.1-sol (gpt-6.1-sol, GPT-6.1 Sol) (generic)

`spec-critic` prints the same five. Every other role is one model, the same as on origin/main
(`git -C <worktree> diff origin/main HEAD -- config/chantier.defaults.yml` changes only the two
critics' entries under `copilot`). The generic critics' brief files carry the role contract
(`F-copilot-critic-contract.txt`).

## G. Copilot, user list: PASS

SHA b76c21b3. `G-copilot-user-list.txt`, `G-copilot-refusals.txt`,
`G-copilot-batch-own-agent.txt`.

    coder: agent=(generic) model=gpt-9.9-nova (generic) next=my.internal:model@2_x (generic), claude-opus-5.5 (claude-opus-5.5, Claude Opus 5.5) (generic), gpt-6.1-sol (gpt-6.1-sol, GPT-6.1 Sol) [repository] tools=(the caller's, not restricted) escalation=gpt-9.9-nova (generic) next=gpt-6.1-sol (gpt-6.1-sol, GPT-6.1 Sol) [repository]

The ids outside the catalog print as written and generic entries are marked. The user's own agent
with a model is refused, also when the model is written after `open`:

    $ chantier brief retro-critic --points <box>\cp\points.md
    error: brief: the configuration (chantier.yaml) is not valid (1 problems)
    chantier.yaml:6: role "retro-critic": Copilot cannot start a named agent with a model (references/hosts/copilot.json, row "model-at-start"): remove "model" for retro-critic under hosts.copilot.roles, or name the model in your agent's own file
    [exit 2]

Malformed ids (`bad id`, `a/b-1`) and `inherit` are refused, exit 2.

## `hosts.<host>.fallback` refused: PASS

SHA b76c21b3. `playbook` and `brief` on claude, copilot and t3code, and in the three layers of an
external surface (`X-fallback-*.txt`).

    $ chantier playbook
    playbook: the configuration (chantier.yaml) is not valid (1 problems)
    chantier.yaml:3: hosts.claude.fallback is gone: write each role's list instead, hosts.claude.roles.<role>.model: [<first>, <next>], and remove "fallback"
    [exit 2]

The same line names `copilot` or `t3code`, and `fallback: default` is refused too. Observed beyond
the cell, not a failure: another host's key is refused as well (`X-edge-fallback.txt`), and
`playbook --batch` exits 0 and prints the line under `models: not readable:`.

## A list changed after `open` shows in the next `brief`: PASS

SHA b76c21b3. On the three hosts: `brief coder CR-101` as opened, after a list was written,
changed, then removed (`X-live-*.txt`).

    # as opened
    model: sonnet (claude-sonnet-5-5, Claude Sonnet 5.5)
    # list written after open
    model: opus (claude-opus-5-5, Claude Opus 5.5)
    # list changed
    model: fable (claude-fable-5-2, Claude Fable 5.2) next=opus (claude-opus-5-5, Claude Opus 5.5)
    # list removed
    model: sonnet (claude-sonnet-5-5, Claude Sonnet 5.5)
