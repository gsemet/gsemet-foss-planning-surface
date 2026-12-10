# The last CR of a shrunk stack keeps its stacked flag and cannot be asked

At 55ae4bba, after the other CRs of a stack have merged, the one CR left keeps its `stacked` flag. `shape_blockers` counts a stacked CR as its own blocker, so `asks "ready-to-merge"` is refused for it: `judge` prints `no ask:` and the shape line says `alone asks: refused`; only `--outside-stack` with the user's word lets it through. The forge refuses a stack of one PR (HTTP 422), so a stack that shrinks to one PR ends in this state (eval run 6, T3 Code: stack #31/#32 dissolved after the merges of CR-102 and CR-103).

To decide: clear the flag when a stack shrinks to one PR (and say which command does it), so that the ordinary ready-to-merge ask goes through. Found by the spec-writer of `t3-steering-wake-is-30-minutes-help-stac`; not specified, not in batch-33.
