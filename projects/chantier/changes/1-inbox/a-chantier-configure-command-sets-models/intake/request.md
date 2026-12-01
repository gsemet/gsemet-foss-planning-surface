# A /chantier:configure command sets models and fallbacks in the chat

A /chantier:configure command sets models and fallbacks by questions in the chat

Part (b) of the `chantier-configure` CR (split on the spec-critic's finding, 2026-12-01). The owner's words (2026-12-01): « /chantier:configure pour setup les modèles, taille de contexte etc, par questions réponses dans le chat. Le but est d'aider le user configurer ses modèles favoris dans son harnais (ex: dans T3 code on a accès à Claude codex,.. ). Chacun aura ses préférences mais tu peux donner des recommandations. Il faut au moins 1 ou 2 fallback en cas de problèmes de weekly limits etc par ex ».

What is asked: a new skill `skills/configure/SKILL.md` and a card `references/configure.md`: it asks in the chat each role's model, the fallback list (one or two models; the key `hosts.<host>.fallback` comes from the part (a) CR) and the context size when the project's configuration carries it, with recommendations by what the host offers; after a full restatement and the user's yes it edits the project's `chantier.yaml`, then shows `playbook`. It adds no CLI command. The five-skill ripple (manifests, `install_t3code_skills.py`, `version.py`, README, tutorial, tests) is part of it. See `1-inbox/chantier-configure/work/spec-v1-before-split.md` for the first specification's text of this part.
