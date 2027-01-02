# Speed up the cold load of the preview, rendering stays in the worker

Speed up the first load of the preview in a large workspace.

The owner saw a small document of a large monorepo take several seconds to show, and asked for a
10x faster cold load without breaking anything.

A first implementation exists, local only, not pushed: branch `t3/neon-10x-cold-load-of-t3code`,
commit `37832cd3a7c7346152c50dfab8f4e9d08c45cc65` of this repository. Start from it.

Measured to first contentful paint, cold, medians: side preview 4.71 s to 0.93 s (x5); custom editor
10.7 s to 0.93 s (x11.5, x6.5 against the fastest earlier run).

Owner's decision: keep the rendering in the worker. Remove the in-process render made while no
worker is ready (`inlineWhileWarmingMaxChars`): a render that hangs must stay stoppable, on the first
load and after the worker stopped for idleness. Keep the other gains, start the worker as early as
possible, and measure again. Report the new figures, also if the gain is much smaller.

Also to do in this change:
- The reads that now use Node directly instead of the VS Code file system API must keep every existing
  file access check, and behave the same in remote and virtual workspaces.
- The full unit suite was not run on the final commit.
