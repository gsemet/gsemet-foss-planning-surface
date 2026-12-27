# Six smaller renderer and host costs from the review

Source: `intake/request.md`, from the performance and security review of 2026-12-25. The owner filed it in P1 on 2026-12-27. The Chief of Staff's request for this specification says the owner wants it in batch-16, before release 1.19.0.

## What is asked

Remove six costs the review found, kept in one item so that none is lost:

1. two scans of a long line in `prepareDollarAmounts`;
2. the work of the Auto width mode at each layout pass;
3. a request for the Git `user.name` at each render when `comments.authorName` is empty;
4. the render worker that stops after 5 minutes idle and loses its cache;
5. the time of a document with thousands of footnotes;
6. the render that throws on a few thousand unclosed tags.

Each point can leave this item as its own change request, or close with a measure.

## Why

The preview should stay quick on long lines, on many tables or notes and after a pause, and should show a page, not an error, for a very deeply nested document.

## State

Not grilled: there is no `02-answers.md`. The intake proposes a direction for points 3, 4 and 6. It leaves open what the user sees for point 6.
