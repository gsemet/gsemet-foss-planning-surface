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

Before (`312e962`), after (`b7ccf2b`), on the fictional demo with a delivery set in a throwaway copy. The base shows the same "Stack · Foreman" for both deliveries, so one "before" stands for each size.

Laptop: before, continuous after, final after.

![before-laptop](https://github.com/user-attachments/assets/ff4eaa50-72f7-42a4-b947-736a53289c6d)

![after-continuous-laptop](https://github.com/user-attachments/assets/c59df285-e50b-40e5-a751-8dab3cee9db3)

![after-final-laptop](https://github.com/user-attachments/assets/4a00f327-5e97-4ff1-8101-f24f05f41822)

375 px wide (a narrow desktop window: the touch-phone view opens scrolled past the title row, on the base and here): before, continuous after, final after.

![before-375](https://github.com/user-attachments/assets/69f024b3-701d-4f42-908d-f4f91623e8be)

![after-continuous-375](https://github.com/user-attachments/assets/8c15bfac-e51b-4427-bcc6-7a14562f1a3a)

![after-final-375](https://github.com/user-attachments/assets/1e128bd6-a8b4-4384-9541-e8e22073c6fa)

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
- A stack opened without naming a delivery records none, so its chip reads "Stack" and not "Continuous stack".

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

- [x] New or changed tests (they fail on the previous code): the six new ones fail on `312e962`
- [x] Local gates at `b7ccf2b`: the new test file and the title row's tests, 11 passed; otherwise the PR's CI is the pre-push gate
- [x] Evidence: before at `312e962`, after at `b7ccf2b`
- [x] Review: approved at `b7ccf2b`
- [x] Verified at `b7ccf2b`
- [x] CI green at `b7ccf2b`: every Ubuntu and Windows job, the long gate `just scenario (ubuntu-latest)` included; the macOS jobs, which do not fail the run here, were still pending

</details>

## Internal references

CR-672, batch-37.

## After the stack restack

Head `eb06a9e`: the stack was rebased on CR-673 (#720) without conflicts, so the review and Verifier verdicts carry to this head. The SHAs above are older ones.
The local `just scenario` run passed at `eb06a9e`.
