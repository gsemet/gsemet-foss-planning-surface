# Lighter context: a short AGENTS.md, lean Driver threads, terse returns

## Problem

Cache writes are about 47% of batch-35's $289 and cache reads about 29%: every token that enters a context is paid once at 25 times a read, then read again at each later call. Measured from the batch's Claude transcripts (2026-12-13 cost study; method and scripts in the sibling CR "Verify once"'s `experiments/`):

- `AGENTS.md` is 51 KB, about 13k tokens, loaded in every session of this repository (about 300 sessions, about 8,500 calls in the batch): about $20-25 per batch. A worker starts at about 31k tokens, 40% of it this file. Most of it is the named exceptions of the CLI's scope, which an agent rarely needs.
- A Driver's first call already holds about 70k tokens: about 22k of tool schemas (T3 Code orchestration and other plugins' tools), 14k of `AGENTS.md` and memory, 10k of skill listing, 6k of agent listing. A Driver needs few of these.
- Drivers grow to 212-238k tokens: they keep every worker's report (about 13 per CR, about 2k tokens each), re-read `verify.md` and `pr-body.md` whole (about 27k characters each), and one `help` topic dump returned 27k characters, the first CLI listing 37.7k.

## Outcome

- `AGENTS.md` keeps the working rules every session needs (about 15 KB) and a few lines of principle on the CLI's scope, with a pointer. The CLI's scope, its named exceptions and their history (about 36 KB) move to one `CONSTITUTION.md` at the root, read on demand by section. A test guards `AGENTS.md` at 500 lines and 18 KB (lighter-context-Q3, Q7, Q8).
- A Driver's start gets lighter by the shorter `AGENTS.md` alone; how Drivers are started does not change, and the host row `start-driver` says the new measured first call and what the host does not allow (Q4).
- Each worker's notes file opens with a head block of at most 15 lines (verdict, open points); a Driver reads it, then only the range it must act on, and never reads a notes file whole again. Worker replies already cap at ten lines (Q5).
- The heaviest CLI outputs a Driver reads in its loop, found in the batch-35 transcripts, are shortened (the essential first, the rest behind a pointer), and a test guards their size (Q6).
- Measured on the next real batch: a Driver's first call and average context and a worker's start context, against batch-35; about -9k tokens a session expected, no target; the frozen 5-CR eval still passes its whole audit (Q9).

## Not in scope

- Which checks run and when: the sibling CR "Verify once".
- The steering sessions' wakes (watcher noise, heartbeats).
