# Intent

The user remembers a demo role (today `demo-explorer`, the Chief of Staff's, with the `demo` help topic)
and has never seen it run. It disappoints them. They want a real **Demo driver**: after a series of
pull requests has been merged, and ideally at least once before each release, it shows the project
owner what was delivered, since the last release or for one finished stack. It is a supervised review
led by the agent.

## What it does (the user's words, restated)

- **Finds the bounds**: from which version it starts, and what it shows.
- **Guides the owner through the software**, mainly the user interface: it can write, or show
  captures of what it was before, then open the page at the right place and say "here, now, there is
  this; if you click here, you get that message", and so on.
- **The owner experiences what was delivered** and checks it is the behaviour they agreed during the
  grill; they may not have understood some implications or design choices. Reviews and PR screenshots
  give pieces, rarely the whole view.
- **Shows the big choices too**: the architecture changes of the iteration; more performance, less
  something, simplification. It may point to the docs or to other resources it finds useful.
- The agent behaves as a demo guide for the owner, not a tester.

## When it triggers

- **A finished stack**: the stack is delivered entirely (not partially), the batch pauses; the Chief of
  Staff asks "do you want a demo of this whole stack before you merge it?". The demo runs at the
  level of the stack, never at one PR (not when a single PR of five is ready).
- **Before a release**: the Release driver notices that some parts have not been demonstrated to the
  owner and starts the Demo driver on those points.

## Constraints

- It cannot work remotely: it needs the project running locally (a UI or an integrated browser).

## Priority

P1 (the user's word: "note it in P1 for next time"). No grill yet; the questions are for the next time.
