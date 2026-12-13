# Lighter context: a short AGENTS.md, lean Driver threads, terse returns

# Lighter context: a short AGENTS.md, lean Driver threads, terse returns

## Problem

Cache writes are about 47% of batch-35's $289 and cache reads about 29%: every token that enters a context is paid once at 25 times a read, then read again at each later call. Measured from the batch's Claude transcripts (2026-12-13 cost study; method and scripts in the sibling CR "Verify once"'s `experiments/`):

- `AGENTS.md` is 51 KB, about 13k tokens, loaded in every session of this repository (about 300 sessions, about 8,500 calls in the batch): about $20-25 per batch. A worker starts at about 31k tokens, 40% of it this file. Most of it is the named exceptions of the CLI's scope, which an agent rarely needs.
- A Driver's first call already holds about 70k tokens: about 22k of tool schemas (T3 Code orchestration and other plugins' tools), 14k of `AGENTS.md` and memory, 10k of skill listing, 6k of agent listing. A Driver needs few of these.
- Drivers grow to 212-238k tokens: they keep every worker's report (about 13 per CR, about 2k tokens each), re-read `verify.md` and `pr-body.md` whole (about 27k characters each), and one `help` topic dump returned 27k characters, the first CLI listing 37.7k.

## Outcome

- `AGENTS.md` keeps the rules every session needs, short; the rest (the CLI's named exceptions and their history) moves to thematic guidelines or docs read on demand, with a pointer. Its size has a guard, like the cards' total size test.
- A Driver's thread starts with only the tools, skills and agents it uses, where the host allows it; what the host does not allow is said in its host row.
- A worker returns a short verdict (a few lines and the path of its full notes); the Driver reads the full notes only for what it must act on, by range.
- The CLI's outputs a Driver reads in its loop (`take`, `next`, `help` topics) stay short; a long one points to a file.
- Measured: a Driver's first call and average context, and a worker's start context, drop on the next real batch (the eval cannot see the `AGENTS.md` part: its workspace is outside this repository); the frozen 5-CR eval still passes its audit.

## Not in scope

- Which checks run and when: the sibling CR "Verify once".
- The steering sessions' wakes (watcher noise, heartbeats).
