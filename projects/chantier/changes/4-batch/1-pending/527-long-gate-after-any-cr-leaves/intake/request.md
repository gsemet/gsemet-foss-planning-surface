# Run the Windows long gate on main after any CR can leave a batch

## Origin

The owner waived the local Windows long gate of `any-cr-leaves-a-batch` (2026-12-01, answers 2 and 26 of that change request). This change request is the follow-up the waiver names.

## Asked

- After `any-cr-leaves-a-batch` is merged, run the local long gate (`scenario`) on Windows at the head of main that holds it.
- A failure is fixed here.

## Also (2026-12-01)

The owner waived the local Windows long gate of `t3-watcher-through-monitor` too (its answer 18), onto this same follow-up: the head of main this change request runs on holds both.
