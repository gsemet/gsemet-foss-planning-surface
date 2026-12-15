Short name: demo-driver
Destination: a Demo driver role, its card, the Chief of Staff's and the Release driver's cards
Spec critic: not run yet

# Answers

Q1. What is wanted?
A1. A Demo driver, a new driver (the existing `demo-explorer` is never seen running): after merged pull requests, and ideally once before each release, it demonstrates what was delivered since the last release or by one finished stack, as a supervised review for the project owner (user, 2026-12-13).

Q2. What does it do?
A2. Finds the bounds (from which version, what to show); guides the owner through the software, mainly the UI: writes or shows captures of the before, opens the page at the right place and says what is there now and what clicking does; lets the owner experience the behaviour they agreed in the grill and spot implications or design choices they missed; also shows the big choices and architecture changes (performance, simplification), pointing to the docs or other resources.

Q3. When does it start?
A3. (a) When a stack is delivered entirely and the batch pauses: the Chief of Staff offers a demo of the whole stack before the merge; never for one PR of a stack. (b) Before a release: the Release driver notes the parts not yet demonstrated and starts the Demo driver on them.

Q4. Limits?
A4. Not remote: it needs the project running locally (a UI or an integrated browser).

Q5. Priority?
A5. P1, to be done next time. Not grilled yet.

Q6. During the demo, who handles the software?
A6. A: the user clicks and the agent guides (user, 2026-12-15).
7. demo-driver-Q7: **Grilled enough?** Yes, after the restatement (user, 2026-12-15).
Destination: running batch batch-36.
