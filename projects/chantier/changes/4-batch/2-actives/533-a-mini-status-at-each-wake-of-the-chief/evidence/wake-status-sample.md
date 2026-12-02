# A mini status written from a real `status`

Source: a plain `$CHANTIER status` of the running batch (batch-33), the Driver's session, 2026-12-02 about 01:00 local. Excerpt: the header line, the lines of five CRs the batch still held, no ask line. Other lines are left out; nothing is edited.

## What `status` printed (excerpt)

```
batch-33 running steering Foreman shape stack live 4/4 queued 14 foreman ... e2 heartbeat 9 min spent unknown
batch: shape stack; slots 4/4; steering Foreman; rounds 3; budget none (spent unknown); ...
CR-520 working r2/3 - | long gate waived → CR-548 | step: coder r2 | lease not confirmed since 23:59 (0 min ago) | -
CR-521 queued r0/3 - | long gate waived → CR-548 | waits for CR-520 working | ...
CR-533 working r1/3 - | long gate waived → CR-548 | step: coder r1 | -
CR-535 working r1/3 - | long gate waived → CR-548 | step: coder r1 | lease not confirmed since 23:48 (11 min ago) | -
CR-536 working r1/3 - | long gate waived → CR-548 | step: inspector r1 | -
```

## The mini status the Chief of Staff writes from it

Nothing needs you at this wake, and I did nothing but read the status.

- CR-520 brief-names-host-rows: coder, round 2 of 3 (its lease is not confirmed since 23:59).
- CR-521 (queued): queued behind CR-520.
- CR-533 wake-status: coder, round 1 of 3.
- CR-535: coder, round 1 of 3 (its lease is not confirmed since 23:48, 11 minutes).
- CR-536: an inspector is checking round 1.

Spent: unknown; no budget set.

## Check

Every figure of the message is a printed one: the rounds (`r2/3`, `r1/3`), the steps (`coder r2`, `coder r1`, `inspector r1`), `waits for CR-520`, the lease words, and `spent unknown` with `budget none`. No cost, time or step is invented.
