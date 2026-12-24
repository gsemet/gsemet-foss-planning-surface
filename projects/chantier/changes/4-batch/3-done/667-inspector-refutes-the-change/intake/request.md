# The Inspector tries to refute the change

The Inspector starts from the idea that the diff is wrong and tries to prove it; it approves when it has looked and found nothing blocking.

User's order, 2026-12-23: "ok pour 1, 2, 3 en CR P1" (this is 3 of 3). Not grilled, not specified.

## Today (read at v0.19.0)

- The Inspector's card says what to judge, what is blocking and what counts as evidence. It says nothing about the stance.

## Wanted, as proposed to the user

- One sentence in the Inspector's card: its job is to refute the change, not to confirm it.
- Unchanged: a blocking item is a defect worth another round, grounded in a command run at the head; style with no project rule stays `minor`.

## Risk

- More rounds, so a higher cost, or defects made up to satisfy the stance. The effect on rounds and cost is unknown: compare both in the next cost eval, and take the sentence out if rounds rise with no real defect found.

## To settle in the grill

- Whether the Verifier's card and the added review steps get the same sentence.
- What result of the eval keeps it or removes it.

## Origin

The comparison with AWS Labs' AI-DLC workflows (v2.12.0): its reviewers' "Adversarial Posture" ("Your job is to REFUTE this design, not to confirm it", `core/agents/aidlc-architecture-reviewer-agent.md`), which is paired with "Ground every finding in checkable evidence".
