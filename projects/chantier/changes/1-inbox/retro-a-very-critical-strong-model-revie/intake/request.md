# Retro: a very critical strong-model review keeps only what matters

The owner asks: after a retro (or any list of recommendations chantier makes on its own), always run a VERY critical review by a strong model, Fable or Gemini 4 Neon, and keep only the points that matter and will have an effect.

Principle (the owner's): a sum of local optimisations does not converge to a global optimum, and above all too many rules written to the letter kill the agents' contexts. The backlog must stop growing.

Bar for keeping a point: a real defect whose fix is worth more than letting an agent lose a round now and then. Default: drop. Keeping nothing is a good result. A fix that only adds rule text to a card or CLI surface counts that cost against itself.

The review checks each point against the sources, not its wording: did it happen as described, is it already fixed or already reported, how often can it recur and what does it cost, how big is the fix.

Evidence (one batch): the retro critic kept 14 points of 21. The steering session then recommended 8 of them without checking the sources. A critical Fable review of those 8, reading events and code, kept none: two were factually wrong (the proposed check already existed; a stale lease is already refused), one was already fixed, the others cost less than their fix.

Notes for the grill:
- chantier already has a retro-critic: rework it (its bar and its model) rather than add a second step, and grow no card.
- The model is a configured default of the role, so no agent chooses a costlier model on its own judgment (see issue #582).
- The steering session offers only what the review kept, with no recommendation of its own over it.