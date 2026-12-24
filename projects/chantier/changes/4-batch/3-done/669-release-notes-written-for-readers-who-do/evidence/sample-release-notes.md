<!-- Sample for review: three highlights of 0.19.0 only. The smaller changes and the folded sections of a full set of notes are left out on purpose. -->

# chantier 0.19.0

**A feature release: a map of waits, guided demos and a shared agent limit**

<sub>55 changes since 0.18.0 · Claude Code, GitHub Copilot and T3 Code · MIT</sub>

[Install](https://github.com/gsemet/chantier#install) · [Docs](https://github.com/gsemet/chantier/blob/v0.19.0/docs/chantier-web.md) · [Full changes](https://github.com/gsemet/chantier/compare/v0.18.0...v0.19.0)

## Following a batch

### See which change waits for which

Previously, the web page drew the waits between the changes of a batch (a set of changes chantier works on together) beside one long column, where it was hard to follow what had to finish first. A new **DAG** tab draws them as a map: one card per change, in layers from top to bottom, with an arrow from a change to each change that waits for it. Run `chantier web`, open the link it prints, go to **Batch**, click **DAG** and hover a card to light up its waits. You cannot change the order from this page.

<img src="batch-dag.png" alt="The DAG tab shows one small card per change, laid out in layers and joined by arrows from each change to those that wait for it, with the list of pull requests on the right.">

## Reviewing what was built

### Get a guided demo of what was delivered

You can now try the delivered changes in the running product, so you judge them by using them and not only by reading pull requests. Ask the Chief of Staff, the session that runs your batches, for a demo, or accept its offer when a batch ends or a stack (pull requests built on one another) is ready to merge. A helper, the Demo driver, starts a separate copy of the product and writes the steps, without changing any code. The Chief of Staff guides you one step at a time, and you do the clicking. The copy starts as the **`demo:`** line in the `chantier` section of your `AGENTS.md` says; with no such line, the default, your project's documentation is used. You must be at the computer where the project runs. A demo is not an approval: merging still waits for your word.

## Running several projects

### Limit the agents working at once across your projects

Previously, each batch limited only its own Drivers (the agents that each work on one change), so several projects together could run more than you wanted. You can now set one limit for all projects of a planning surface, a folder outside your code repositories that holds several projects' plans. Set **`surface.slots`** in the `chantier.yaml` at its root, or **Drivers at once on the surface** under **Configuration**, **Limits** on the web page; by default there is no limit. At the limit, a new change does not start and chantier says why. A freed place is held for a while (**`surface.reservation`**, default `3m`) for a waiting project that uses the smallest share of its own limit. Lowering the limit stops no Driver already running.
