# Before and after: CR-686

Before: base `68cc7ebc86bc48a8b8b59456c3d60fd1def8e8f8`. After: head `411c0a2404ee9b2405f7c1301b8d6771339e39d2`.

The before is not a detached worktree (one under the scratch folder would be too deep for Windows, and no other folder is in my write list): the head CLI ran with the base's `commands/help.py` and `declare/help.py` put over it in the same process. They are the only CLI source files the CR changes. Scripts: `../base_cli.py`, `../run.py`. No screenshot: plain text output, no colour.

Each call below ran in a folder with no project.

## `help lease nope leese`

Before, exit 2, stdout empty, stderr:

```text
error: no topics nope, leese (did you mean lease?); nothing printed; help lists them all
```

After, exit 0, stderr empty: the `lease` topic as `help lease` prints it (25 lines), then

```text
no topic or command: nope, leese (did you mean lease?); help lists the topics, chantier --help the commands
```

## `help summary`

Before, exit 2:

```text
error: no topic summary (did you mean ticket-summary?); nothing printed; help lists them all
```

After, exit 0:

```text
command summary: chantier summary --help
usage: chantier summary [-h] lint|set|label|group ...
(then the rest of `chantier summary --help`, byte for byte)
```

## `help ci host end-turn-background --host t3code`

Before, exit 2:

```text
error: no topics host, end-turn-background; nothing printed; help lists them all
```

After, exit 0: the `ci` topic, then `command host: chantier host --help` and its help, then

```text
no topic or command: end-turn-background; help lists the topics, chantier --help the commands
```

## `help leas`

Before, exit 2:

```text
error: no topic leas (did you mean lease or titles?); nothing printed; help lists them all
```

After, exit 2:

```text
error: no topic or command: leas (did you mean lease?); help lists the topics, chantier --help the commands
```

## The spec-writer's card

Before: `summary lint <the CR's folder>`, then `summary set` (no syntax).

After: `` `$CHANTIER summary lint <the CR's folder>`, then `$CHANTIER summary set <the CR's folder> --title "…" --summary "…"` ``
