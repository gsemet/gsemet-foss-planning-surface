# status samples (real `status --refresh` output, lines of the delivery, shape and stack)

One prepared stack batch (CR-101 ready to merge, PR out of draft on main; CR-102 working; CR-103 queued),
run from a test fixture with `open --mode stack [--delivery final]`, then `status --refresh --epoch 1`.

## continuous-stack (the default)

```text
shape stack: next parallel until 2 ready with a PR; stack driver: none; native stack: absent; alone asks: allowed for CR-101 only
shape: stack: read `$CHANTIER help stack` now and after each compaction
stack delivery: continuous-stack (asked as the mergeable part grows)
stack: CR-101 handed back ready-to-merge, no ask yet (`asks "ready-to-merge CR-101 …"`)
```

## final

```text
shape stack: next parallel until 2 ready with a PR; stack driver: none; native stack: absent; alone asks: held until the stack's one ask; delivery: final
shape: stack: read `$CHANTIER help stack` now and after each compaction
stack delivery: final (one ask when the stack is complete; 1 of 3 ready; to come: CR-102, CR-103)
```

(no `stack:` ask line: the ask is not due while CR-102 works.)
