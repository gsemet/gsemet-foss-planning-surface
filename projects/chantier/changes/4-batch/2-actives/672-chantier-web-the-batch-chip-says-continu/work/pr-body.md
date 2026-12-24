## Summary

On Chantier Web's Batch page, the chip in the title row read "Stack · Foreman" for every stack. It now says which kind of stack it is, so the owner knows whether the ask to merge comes as parts become ready or once at the end.

## Deliverables

| Batch | English | French |
| --- | --- | --- |
| stack, continuous delivery | `Continuous stack · Foreman` | `Stack continue · Foreman` |
| stack, final delivery | `Final stack · Foreman` | `Stack final · Foreman` |
| stack with no recorded delivery | `Stack · Foreman` | `Stack · Foreman` |
| series or parallel | unchanged | unchanged |

The steering word after the dot is unchanged.

## Blast radius

One new key in the board's project state and the text and tooltip of one chip. A plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- D1 (an agent's decision, for the owner to check): the labels are "Continuous stack" / "Final stack" and "Stack continue" / "Stack final"; only the chip and its tooltip change; a record that names no delivery reads "Stack".
- The tooltip keeps today's stack sentence and adds one sentence (proposed wording):

| Delivery | English | French |
| --- | --- | --- |
| continuous | You are asked to merge as soon as a part of the stack is ready. | La demande de merge arrive dès qu'une partie de la stack est prête. |
| final | You are asked to merge once, when everything that can be merged is ready. | La demande de merge arrive une seule fois, quand tout ce qui peut l'être est prêt. |

- The new words are in the batch page's translation files (`en-batch.js`, `fr-batch.js`), since `en.js` and `fr.js` are at the lint's line limit.

## Known gaps

- A closed stack's chip reads "Stack", because the closed batch's record does not keep the delivery.

<details>
<summary>Details</summary>

## Changes

- `board/state.py`: the project state's `batch` carries `delivery`, the recorded value in a stack and `null` otherwise.
- `js/model/semantics.js`, `js/views/batch-head.js`: the chip's words come from the batch.
- `DESIGN.md` and `docs/chantier-web.md` describe the chip.
- A state test and a Node test of the shipped chip.

## Human decisions

- The words asked for: "Stack continue ou stack final".

## Impacts

The Stack / Series / Parallel switch and the other pages keep the word "Stack". A switch of the delivery during a batch shows at the board's next refresh.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates
- [ ] Evidence
- [ ] Review
- [ ] Verified
- [ ] CI green

</details>

## Internal references

CR-672, batch-37.
