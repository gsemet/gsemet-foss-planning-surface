# CR-565 verification: the posted PR description, second pass

Head: 7831e8856656a8a9e3ee93d8c6b48410f4e1f9c4

Short pass on the description of PR #558 alone, after `verify-description.md` (NOT VERIFIED on F1).
`verify.md` (VERIFIED for the code at the same head) and `verify-description.md` are left as they are.
The specification was not run again. Result: **VERIFIED**.

All claims below were judged at `7831e885`.

## The posted text and the head: PASS (7831e885)

`git rev-parse HEAD` in the worktree, and `gh pr view 558 --json headRefOid,baseRefName,isDraft,state,body`:

```text
7831e8856656a8a9e3ee93d8c6b48410f4e1f9c4
7831e8856656a8a9e3ee93d8c6b48410f4e1f9c4 main draft OPEN
posted==pr-body.md True
```

## Only the two edits since the previous pass: PASS (7831e885)

`git diff --word-diff HEAD -- <CR folder>/work/pr-body.md` in the planning surface, `HEAD` being
`5a9500519` (11:34:25, before the previous pass was written at 11:35:30; that pass quotes this
version's two sentences). Two hunks, no other:

```text
... at `7831e88` it finds the thread and prices [-it-]{+its own transcript+} (89 model calls, none
[-unpriced, and-]{+unpriced). It also finds+} the 9 tasks the thread [-started).-]{+started, their
transcripts on disk; their cost was not priced in this check.+}

- [-A docstring-]{+Two docstrings+} in `evals/kit/audit.py` still [-writes-]{+write+} the command as
`foreman transcript <uuid>`. Wording only, outside what this change touches.
```

## F1, the real T3 Code store paragraph: PASS (7831e885), fixed

The sentence now says only the steering thread's own transcript was priced, and that the 9 tasks'
cost was not. `cat verifier/evidence/6-real-store.txt`:

```text
tasks the thread started: 9
priced: yes; rows (main + subagents): 1; priced calls: 89; unpriced calls: 0; figure above zero: yes
task threads with a Claude part: 9; transcripts on disk: 9
--- base 0abd6260, same store, same bare id
base parts(bare) empty: yes; base parts(full): 1
```

The store was not read again: the evidence names this head.

## The `evals/kit/audit.py` bullet: PASS (7831e885)

Python `ast` over the docstrings of `evals/kit/audit.py`, matching
`foreman\s+transcript\s+<uuid>` (one of the two is split over two lines):

```text
Module <module> 1
FunctionDef claim_call 1
docstring occurrences 2 whole-file occurrences 2
```

`git diff --quiet 0abd6260 HEAD -- evals/kit/audit.py` -> exit 0 (outside what the change touches).

## Rendering, images, marks: PASS (7831e885)

`gh api repos/gsemet/chantier/pulls/558 -H "Accept: application/vnd.github.full+json"`, `body_html`:

```text
h2: ['Summary', 'Deliverables', 'Blast radius', 'Autonomous decisions', 'Known gaps', 'Changes', 'Human decisions', 'Impacts', 'Test plan', 'Internal references']
table 1 details 1 tasks 6 mermaid True pre 2
STALE False images False userpath False
```

Both edited sentences render in their paragraph and their bullet.

VERIFIED
