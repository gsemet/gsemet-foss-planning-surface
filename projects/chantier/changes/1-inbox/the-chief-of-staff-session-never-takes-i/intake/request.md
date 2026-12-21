# The Chief of Staff session never takes its canonical title

Observed more than once, last on 2026-12-21 (project markdown-okf-schema-studio, /chantier:chief-of-staff factory): the session is never renamed. 'help titles' says to rename as soon as the role is set (host set-own-title) and to pass the title to 'seat take --title'. Here the Chief of Staff ran 'seat take' with no title and never renamed; the Foreman it started also got a title without the machine code, '[Battle]'.

Expected: after the role is set, the session carries '[<code>] 💬 Project · CoS' (and ' (Batch nn)' while steering), the seat records it, and the Foreman prompt's title carries the code.

Find why it is skipped (the rule sits in a rare-case topic, 'help titles', that the brief only lists; the first-turn path never forces it) and make it systematic: for example a step of the start sequence that 'seat take' refuses or warns about while no title is given, or that prints the exact title and rename command.