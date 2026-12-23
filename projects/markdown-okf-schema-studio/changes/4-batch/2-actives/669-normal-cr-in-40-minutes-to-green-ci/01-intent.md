# The CI of a pull request ends in 10 minutes

## Why
The owner wants a normal change request from start to green CI in 40 minutes, 10 of them for the CI. Today the CI of a pull request with the visual stage takes 12.5 to 18 minutes.

## What
The same checks end sooner: the median of 5 pull request runs with the visual stage is 10 minutes at most, none above 12. No test, scan or check is removed or weakened.

## Normal and heavy change requests
The 40-minute target is for a normal change request. A release, a study, a campaign, a pruning campaign, a wide refactor, or a change that needs a heavy run (`heavy=true`) is out of it.

## Out of scope
The local check and the completion gate (`local-check-ends-on-windows`), the chantier roles, the long gate on `main`, the performance of the product.
