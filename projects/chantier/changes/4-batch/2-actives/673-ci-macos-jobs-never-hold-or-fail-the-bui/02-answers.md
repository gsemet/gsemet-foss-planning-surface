# Answers

Chief of Staff, not the owner's answers (urgent order, 2026-12-24): defaults taken on the specification's two open questions.

1. macOS runs on pushes to `main` and on demand, not on pull requests: a queued macOS job would otherwise leave every PR pending, against the owner's "it must not fail the build". Cost: a macOS-only fault shows after the merge.
2. The PR goes to the bottom of the batch's stack, as the owner asked, and the stack is restacked once, when this PR is green.
