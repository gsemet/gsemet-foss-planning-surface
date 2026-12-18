# Intent

Same as `intake/request.md`: a marketplace install of the plugin gives a working canvas, without a local build.
The CR builds on the code of the owner's PR #742 (canvas); it starts once #742 is on main. The distribution mechanism is chosen in the spec
after reading how `copilot plugin install` really fetches (the coder proves it, no assumption); a publication step in the release workflow
must not tag or publish by itself (irreversible actions wait for the owner).
