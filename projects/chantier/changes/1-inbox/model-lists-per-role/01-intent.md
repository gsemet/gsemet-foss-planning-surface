# Shipped model lists per role: Claude, Gemini and OpenAI

Which models a role runs depends on what the harness and provider offer: that is the normal case.
chantier must ship, for every role, Claude models preferred and Gemini and OpenAI alternatives, so
that a T3 Code user with only Gemini has a working default for every role. The user can change
them.

CR-581 (foreman-model-without-asking) sets the T3 Code Foreman to a Claude model: until this CR
ships, a user with no Claude model cannot start a Foreman there. No release should hold CR-581
without this one. The retro critic's CR (retro-a-very-critical-strong-model-revie) builds on it.
