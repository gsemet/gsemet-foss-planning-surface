# Grill answers

Read with `01-intent.md` (decisions of 2026-12-27 and 2026-12-28) and `intake/`.

## Restatement accepted, 2026-12-29 ("grilled enough": yes)

- Chief of Staff: a new multi-project role, the user's deputy and entry point. It never grills and never launches a batch: it relays the user's orders to the project's Site Manager. The Board brings it the important events only: blocks, questions waiting for the user, merges to make, end of a batch, budget exceeded.
- Today's per-project Chief of Staff is renamed Site Manager. The Foreman, Drivers and workers are unchanged.
- Merges, releases and the grill stay between the user and the Site Manager.
- Site Managers may talk to each other: this exists, make it official.
- No backward compatibility; the project's existing history must keep working.
- Documentation and SVG diagrams updated, one SVG showing the multi-project follow-up (see `01-intent.md`).
- The work is delivered in two steps: the rename first, then the new role.
- Specification checked by the spec critic.

## The captain-mode request, 2026-12-29

The user (2026-12-29): "Oui mergés les deux dans un seul P1 pour le prochain batch". The inbox item `chief-of-staff-above-projects-captain-mode` is merged into this CR (`intake/captain-mode-request.md`). The T3 Code captain mode (https://github.com/pingdotgg/t3code/pull/67294) is a point to study later: this CR does not wait for it and does not depend on it. Where that request differs from the answers above (a transition where the old name works; "project lead"), the answers above stand.

Destination: next batch (3-ready).
