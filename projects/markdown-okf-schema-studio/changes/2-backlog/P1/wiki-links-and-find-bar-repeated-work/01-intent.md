# Intent

## Why

The performance and security review of 2026-12-25 found two places that repeat a whole search for
nothing. Each time the reader comes back to the preview, every wiki link in view searches the whole
workspace again. Each character typed in the find bar reads the whole page again. The first cost
grows with the workspace, the second with the document. The owner asked on 2026-12-27 to have this in
batch-16, before release 1.19.0.

## What

Measure both, in a large workspace and in a large document. Then keep the results between two events
and drop them when a file or the content changes. The links found and the matches shown stay the same.
