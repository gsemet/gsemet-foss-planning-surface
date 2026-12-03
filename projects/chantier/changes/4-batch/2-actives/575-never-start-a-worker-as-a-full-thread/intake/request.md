# Never start a worker as a full thread

Never start a worker as a full thread.

Measured (cost study, 2026-12-03): on T3 Code some workers were started as full threads (run 8: 4, $2.05; run 6: 13, $4.85); such a worker costs about twice a native subagent (verifier $0.68 against $0.49, inspector $0.33 against $0.17, coder $0.37 against $0.18). Why a Driver chose a thread is not established: find it first.

Scope: the host rows and Driver cards say which means starts a Driver and which starts a worker.

Done when the batch's closing eval counts no worker started as a thread.
