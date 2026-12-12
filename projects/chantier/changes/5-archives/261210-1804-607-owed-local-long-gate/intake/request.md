# An owed local Windows long gate is shown passed or skipped

- A stack top whose local long gate was only carried from a head without the CR below was shown `passed`, and the stack-ready ask went out on it, although the project's AGENTS.md asks a real run at the top's head (ask A-19; events.jsonl 3490, 3491, 3494; CR-571).
- Drivers handed back with `--no-gate`, citing the pipeline job, for CRs that owe the local run: CR-571 was taken back for a second Driver, and CR-566 merged with no full local Windows long gate (events.jsonl 3399, 3405).

Wanted: `status` and `next` say the run is still owed when a pass is carried across a new CR below; `handback` and `judge` say the local run is owed unless a CR stands above it in a forge stack.

From the batch-33 retro (points kept by the retro critic), filed in P1 on the owner's word of 2026-12-04, for later.