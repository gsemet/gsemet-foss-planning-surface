# T3 Code: no turn ends on a background wait; a calmer steering wake

On T3 Code a Driver or stack driver that ends its turn on a background wait (CI) is not woken: its thread completes and a "Background shell command didn't finish before the previous session ended" notice is lost. Eval run 6: three such notices in CR-105's Driver; of the Foreman's 20 wakes on a Driver's completion, 13 were hand-backs and 7 were stops on a wait, each costing a resume. The Foreman had 50 wakes against 7 in run 4, with a heartbeat every 15 minutes.

Fix:
1. `hosts/t3code.json` row `end-turn-background`: a completed thread is not woken by its background task; do not end the turn on one.
2. `topics/ci.md`, `cr-driver.md` and `stack-driver.md` on t3code: a bounded in-turn poll (one command that waits and returns, at most the tool's timeout) in place of "end your turn"; other hosts unchanged.
3. The T3 steering wake (heartbeat) default is 30 minutes in `config/chantier.defaults.yml` and the host row; a user's project setting still ranks above.
4. `help stack` says a stack is rebuilt only while two PRs remain, and which hand-back follows (the forge refuses a stack of one PR, HTTP 422).
