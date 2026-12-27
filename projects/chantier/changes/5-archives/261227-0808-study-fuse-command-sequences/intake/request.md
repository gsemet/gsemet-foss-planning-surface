# Study: fuse the command sequences a Driver always runs together

From the Griller's review of chantier's mechanics, 2026-12-23, kept by the user (proposal B2). Not grilled. Looks like a study: to confirm in the grill, with whether it ends with a PR.

Measured in cost eval run 13 (5 CRs, 10.96 dollars): 643 model calls and 386 chantier commands; the CR Drivers ran 205 commands (41 per CR) in 173 model calls and read 13.6 M cached tokens, about 79,000 tokens read again at each call. The spend follows the number of calls times the context, not the card's size.

Question: which chantier commands are always run one after the other, in the same order, and can become one call (AGENTS.md asks a measured token cost before any new CLI tool)? Second question: why a Driver's first call is about 50,000 tokens when a worker's is about 12,000 (cause not checked: the host's tools, the brief, or else).