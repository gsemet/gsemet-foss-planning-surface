# context.py: the context of chantier's sessions in a window

Measures, from Claude Code transcripts, how many tokens each role's sessions carry: the first
call, the average per session and the average per call. CR-650 wrote it to give the baseline of
batch-35 (the table of its specification, section 4) and so that the next real batch is measured
the same way. It reads only, uses only the Python standard library, and prints one table. It is
not shipped in the repository, and no transcript text is copied.

## Command

```text
python context.py <transcripts folder> <from> <to>
python context.py <folder> 2026-12-10T10:20:00Z 2026-12-12T19:52:00Z
```

`<transcripts folder>` is the folder of the project's own transcripts (Claude Code keeps one per
working folder; give that one, not the folder of all projects, whose sessions of other work and
other projects would count too). It is searched for `*.jsonl`, at any depth (Claude Code keeps a session's
transcript in a folder of its project, and its subagents' transcripts beside it). `<from>` and
`<to>` are UTC instants; a call counts when its timestamp is within them, ends included.

## Method

- A session is one transcript file, subagents' files included. Its role is the one named by the line
  `chantier <role> for ...` in its first user message that holds one: T3 Code puts a line of its own
  before it, so the line may not be the first. A file with no such line is not counted.
- A call is one assistant message of a Claude model, inside the window. A message written several
  times in the transcript (same message id) counts once, at its first record.
- A call's context is its input, cache read and cache write tokens, added.
- First call: the context of a session's first call in the window, averaged over the role's sessions.
- Average per session: the mean of each session's calls, then the mean of those means. This is the
  reference for the retro: each session counts once, however long it is.
- Average per call: the sum over all the role's calls, divided by their number. It gives long
  sessions more weight.

The roles shown are `cr-driver`, `verifier`, `inspector` and `coder`, in the table's rows CR Driver,
Verifier, Inspector and Coder.

## Output

```text
| Role | Sessions | First call, average | Context, average per session | Context, average per call |
```

Batch-35's window (2026-12-10 10:20 UTC to 2026-12-12 19:52 UTC), on the transcript folder of the
project's main checkout, gave (run again by CR-650's Coder, same figures), for a CR Driver, 35 sessions,
69,888 / 130,417 / 136,991; Verifier 88, 31,127 / 70,202 / 89,902; Inspector 80, 30,851 / 65,331 /
75,126; Coder 60, 31,663 / 78,527 / 96,080.
