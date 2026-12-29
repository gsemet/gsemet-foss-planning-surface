# Answers

Asked by the Chief of Staff on 2026-12-29, answered by the owner.

**Q.** The measured implementation renders a small document directly in the extension host while the
render worker is not ready. A worker can be stopped when a render hangs; the extension host cannot.
How is it delivered?

**A.** Keep the worker (recommended option). Remove the direct render, keep the other gains, start
the worker as early as possible and measure again. The gain will be smaller, by an amount not yet
measured.

Delivered as a change request of batch-16.
