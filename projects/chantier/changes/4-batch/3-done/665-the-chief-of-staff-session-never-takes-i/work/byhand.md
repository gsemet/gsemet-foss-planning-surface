# CR-665 by hand

A throwaway repository `demo` (its own home and config folders, a made-up thread id), host `t3code`, the worktree code. Never the real seat.

## `seat take` with no `--title`

```text
$ chantier seat take mcp:demo-thread --env Mac --link "[A thread](t3-thread://v2/env/demo)"
seat mcp:demo-thread
title: none given; this session's title is "[Battle] 💬 Demo · CoS"
rename it now ($CHANTIER host set-own-title): `t3_thread_update` with `action: "rename"` and `title: "[Battle] 💬 Demo · CoS"` (omit `threadId` for the current thread).
then: $CHANTIER seat take mcp:demo-thread --env Mac --title "[Battle] 💬 Demo · CoS" --link '[A thread](t3-thread://v2/env/demo)'
watch: not running: for the Chief of Staff, start in the background: uvx --from "<worktree>" chantier --skill "<worktree>/skills/chantier" watch --after 1; after the user's no, at each user message: uvx --from "<worktree>" chantier --skill "<worktree>/skills/chantier" watch --once --after 1
another session wrote 1-inbox/fix-login (new in 1-inbox); for the Chief of Staff: tell the user, act on nothing
```

## The printed `then:` command, run as printed

```text
$ chantier seat take mcp:demo-thread --env Mac --title "[Battle] 💬 Demo · CoS" --link '[A thread](t3-thread://v2/env/demo)'
seat mcp:demo-thread
watch: not running: for the Chief of Staff, start in the background: uvx --from "<worktree>" chantier --skill "<worktree>/skills/chantier" watch --after 1; after the user's no, at each user message: uvx --from "<worktree>" chantier --skill "<worktree>/skills/chantier" watch --once --after 1
```

`seat.json` after it:

```json
{
  "session": "mcp:demo-thread",
  "transcript": "mcp:demo-thread",
  "env": "Mac",
  "title": "[Battle] \ud83d\udcac Demo \u00b7 CoS",
  "link": "[A thread](t3-thread://v2/env/demo)"
}
```

## Round 2: the `then:` line's quoting, a link with an apostrophe

The two outputs above are round 1's: the `then:` line now quotes that link `"..."`, not `'...'`.
Same kind of throwaway repository, removed after; the printed `then:` arguments, unchanged, run by
Windows PowerShell 5.1 and by `sh`.

```text
then: $CHANTIER seat take mcp:demo-thread --env Mac --title "[Battle] 💬 Demo · CoS" --link "[L'état](t3-thread://v2/env/demo)"
```

`seat.json` after each of the two runs: `"title": "[Battle] 💬 Demo · CoS"`, `"link": "[L'état](t3-thread://v2/env/demo)"`.

## `brief foreman` on an open batch

```text
$ chantier brief foreman --epoch 1
session title: [Battle] ⚙️ Demo · Foreman (Batch 01)
Read <throwaway>/demo/.git/chantier/briefs/demo/batch-01/none-foreman.md whole, first.
=== start (not part of the prompt)
model: claude-sonnet-5-5 next=gemini-4-carbon, gpt-6.1-terra
effort: medium
offered: not told (pass --offered <provider>/<model>)
```

The `session title` lines of the brief file:

```text
session title: [Battle] ⚙️ Demo · Foreman (Batch 01)
```
