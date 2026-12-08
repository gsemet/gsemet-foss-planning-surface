# Real starts, 2026-12-09, at head b76c21b

## Gemini worker on T3 Code

Start block from the branch's `brief investigator CR-584 --offered antigravity/gemini-4-neon
--offered antigravity/gemini-4-carbon --offered antigravity/gemini-4-hydrogen --provider claudeAgent`:

```text
=== start (not part of the prompt)
agent: investigator
model: antigravity/gemini-4-hydrogen skipped=claude-sonnet-5-5 (not offered), gpt-5.6-luna (not offered)
effort: high
```

Call: `delegate_task`, `target: {"providerInstanceId": "antigravity", "model": "gemini-4-hydrogen",
"options": {"thought_level": "high"}}`, `mode: "wait"`, the prompt above `=== start` plus a
probe-only note.

Read back: `providerInstanceId: antigravity`, `model: gemini-4-hydrogen`,
`executedModel: gemini-4-hydrogen-high`, `status: completed`, reply
`probe ok: investigator brief read`.

## Retro critic on Fable under Claude Code

`claude -p` (Claude Code 2.1.337, parent on Sonnet) with `--plugin-dir <worktree>`; the init line
names the plugin `chantier` at the worktree only. One `Agent` call:
`subagent_type: "chantier:retro-critic"`, `model: "fable"`.

Read from that agent's transcript: every message `model: claude-fable-5-2`; its meta record:
`agentType: chantier:retro-critic`, `model: fable`. The agent answered its card's refusal of a
prompt without the role's first line. Not refused by the host.
