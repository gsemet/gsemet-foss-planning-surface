# Intent: comment threads stop blocking the editor

Source: `intake/request.md` and the Chief of Staff's launch order of 2026-12-27.

## Who has the problem

A person who writes or reviews a large Markdown document that holds comment threads. Studio reads the threads, and checks where a new comment goes, by parsing the whole document on the thread that VS Code shares between all extensions. While it does, Studio and every other extension there wait. The larger the document, the longer the wait.

## What is wanted

1. First, a measure that says where the time goes when threads are listed and when a comment is created in a large document with threads.
2. Then the change that measure supports. The intake names two candidates: do this work in the render worker, or check only the parts of the document the markers touch.

## Timing

Relayed by the Chief of Staff: the owner wants this change in batch-16, before release 1.19.0.

## What the sources do not settle

- Whether a free editor is enough, or whether the wait after Save must also become shorter. No target is given.
- Whether moving the work to the render worker is accepted. The intake calls it a design change.

## Not part of the request

- Repeated work on overlapping threads in a malformed file: backlog P3, `overlapping-thread-comments-repeated-work`.
