# A code-cell shows a stray +++ line above its code

# A {code-cell} shows a stray "+++" line above its code

Reported by the Foreman on 2026-12-28, seen on the side while CR-710 (PR #848) was walking the MyST use cases.

- Observed: in the preview, a `{code-cell}` directive shows a stray `+++` line above its code.
- Also present on the base branch, so not introduced by CR-710. Not found by a use-case walk.
- Not reproduced by the Chief of Staff; reproduce first.
