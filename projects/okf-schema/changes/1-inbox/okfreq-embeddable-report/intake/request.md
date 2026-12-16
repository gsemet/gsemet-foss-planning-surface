# okfreq: report pages another site can embed, with a manifest

okf-schema and Markdown OKF Studio agree on a sharing strategy, so Studio can embed the okf-schema requirements report without redeveloping its own graph and views.

The user's plan, in order: (1) agree on the strategy with Studio; (2) okf-schema does its part and publishes its own report website with its own style; (3) okf-schema releases; (4) Studio updates, removes as much custom code as possible and keeps only a minimal adaptation layer.

Today `okfreq generate-report --html-site` (0.20.0) writes full HTML pages only. A host site cannot put its own header and navigation around them.
