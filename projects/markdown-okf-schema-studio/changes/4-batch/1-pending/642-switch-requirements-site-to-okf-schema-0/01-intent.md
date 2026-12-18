# Intent

Studio's requirements site stops using its own viewer and is rebuilt from okf-schema 0.20.0's
embeddable chunks, as close as possible to the current site (same pages, cream look, light mode).
The owner's go (2026-12-18, CoS chat): "quand la 0.20 sera dispo tu feras la transition dessus et
tu retireras ton site pour utiliser les chunks et reconstruire au maximum le même site".
On 2026-12-18 the owner said 0.20 is tagged; at spec time origin shows no `v0.20.0` tag and PyPI still
serves 0.19.0 (main holds the version commits, CI still running), so the coder first checks that
0.20.0 is installable from PyPI; if not, the CR waits and says so.

See `intake/request.md` for the work list. Out of scope: any change of requirement texts.
