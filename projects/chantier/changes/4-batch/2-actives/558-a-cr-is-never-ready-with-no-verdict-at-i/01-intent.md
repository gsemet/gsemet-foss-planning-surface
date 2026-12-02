# A CR is never ready with no verdict at its head after a restack

A CR can reach ready with no verdict at its head. Eval run 6: CR-102's stack driver re-shipped with `--conflict` twice after the Verifier's verdict; `conflict_cut` voids every earlier pass, verdict and carry; the patch-ids were identical after the rebase but `ship` printed "off: no long gate passed at bab09c6" and no `carried:` line, the driver cut the output with `tail`, and the PR merged with no VERIFIED verdict at its head (audit C7).

Fix:
1. `status/ready_line.py` `owed()` lists "no verdict VERIFIED at <head>" when neither a last verdict nor a carry covers the head, so the steering session sees it before the ask.
2. A second `ship --conflict` at a head that already had a `--conflict` ship voids nothing more; `conflicts.md` says the cut is of the first ship after the resolved rebase only.
3. The stack driver's card says never to cut a `ship` output with `tail` or `head`.
