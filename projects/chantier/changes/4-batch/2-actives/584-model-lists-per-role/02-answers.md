Short name: `model-lists`

Answers first given while grilling the retro critic (its `retro-bar-Q5` to `Q8`, 2026-12-08):

1. **The need** (the user's words): « Il faut pouvoir supporter plusieurs modèles car on peut avoir plusieurs gammes de modèles dispo. Chantier dans T3code peut ne pas avoir accès au modèles Claude ou OpenAI. C’est donc une feature normale que de choisir un ou plusieurs modèles en fonction du harnais ou du provider disponible. [...] c’est important de le faire bien car c’est pas une exception c’est une normalité. Pareil si un utilisateur de T3code n’a que Gemini il lui faut par défaut le mapping pour chaque puissance de modèle pour chaque rôle. Préféres les modèles Claude par défaut mais il faut que chantier soit livrer avec les alternatives en fonction de Gemini OpenAI ou Claude ». Configurable by the user « dans le yaml ou le CLI ou la UI ».
2. retro-bar-Q6: its own CR, the retro critic's CR stacked above it.
3. retro-bar-Q7: **Shape.** B: a list of models written role by role, not strength levels.
4. retro-bar-Q8: **When the next model is taken.** A: when the one before is not available on the host, or a limit refuses it; `playbook` shows the one chosen.
5. model-lists-Q1: **Who picks the Gemini and OpenAI models.** A: the Chief of Staff proposes a role by role table, the user corrects it before the specification (2026-12-08).
6. model-lists-Q2: **A CLI command.** B: add one, to read and set the model lists (2026-12-08).
7. model-lists-Q3: **The user's own list.** A: it replaces the shipped one; if none of its models is available, chantier stops and says so (2026-12-08).
8. **Gemini strength** (the user's words, 2026-12-08): « Hydrogène est moins fort que carbone qui est moins fort que néon ». So Hydrogen < Carbon < Neon.

Proposed table (Chief of Staff, corrected by point 8; not yet validated as a whole). Order: Claude, then Gemini, then OpenAI.

| Roles | Claude | Gemini | OpenAI |
|---|---|---|---|
| retro-critic | Fable 5.2 (medium) | 4 Neon | Astra |
| spec-writer, spec-critic, board-griller | Opus 5.5 | 4 Neon | Astra |
| escalation (coder, debugger, conflict-resolver) | Opus 5.5 | 4 Neon | Astra |
| foreman | Sonnet 5.5 (medium) | 4 Carbon (medium) | GPT-6.1 Terra (medium) |
| cr-, stack-, release-, qa-driver | Sonnet 5.5 (medium) | 4 Carbon (medium) | GPT-6.1 Terra (medium) |
| coder, inspector | Sonnet 5.5 | 4 Carbon | GPT-6.1 Sol |
| conflict-resolver, debugger, verifier | Sonnet 5.5 | 4 Carbon | GPT-6.1 Terra |
| investigator, demo-explorer | Sonnet 5.5 | 4 Hydrogen | GPT-5.6 Luna |

The exact identifier of "Astra" is not in the repository; Codex is disabled on this machine.

9. model-lists-Q4: **The old per-host `fallback` list.** A: replaced by the per-role lists; a yaml that still holds `fallback` is refused with one line saying how to write it (2026-12-08).
10. model-lists-Q5: **Grilled enough.** A: specify, for the running batch, after the restatement shown (the corrected table validated with it; GPT-6.1 Sol stands in the OpenAI column of the strong roles until "Astra"'s identifier is given; the rule becomes "no model outside the role's list, shipped or the user's"; CR-581's yes rule stays; no release holds CR-581 without this CR) (2026-12-08).

Spec critic: yes, it touches the configuration format, every host and a base rule.

Destination: running batch batch-34.

## Spec-critic fixes for the writer (not the user's answers; apply each, or say why not)

- F1. Every session that reads `playbook` to start or recommend a model on T3 Code passes `--offered`, the Griller and `/chantier:configure` included (§6 names the Chief of Staff only; `griller.md` also starts the Spec writer and critic; the `models` host row names only `chief-of-staff` and `foreman`).
- F2. Evidence: `thought_level` cannot be read back by `model-ran-on` (it returns `providerInstanceId`, `model`, `executedModel`, and `executedModel` was `null` on Antigravity, `docs/proofs/t3code.md`). Read the model back that way, and name another proof for `thought_level` or list it as a known gap.
- F3. Fable is the Retro critic's only Claude Code entry and was never started there: require one real start of `chantier:retro-critic` on Fable under Claude Code before the PR is ready, not a known gap.
- F4. §8: add the Effort paragraph and the default-models paragraph of `docs/agents-and-models.md`, which become wrong with the Retro critic on Fable at medium.

## Answers after the spec critic (2026-12-08)

11. model-lists-Q6: **Split.** A: two CRs, both in batch-34, no release holding the first without the second. This CR is the core: the list format, the shipped lists, the choice, the rules, host rows and docs, plus only what the board needs to show lists and drop the fallback block. The command `chantier models` and the board's list editor go to a second CR stacked above it (it supersedes points 6 and, for the CLI and UI editing, 1 for this CR only).
12. model-lists-Q7: **Copilot** (the user's words): « On pourra griller copilot plus tard mais il prend potentiellement plusieurs modèle par rôle ça permettra par exemple de couvrir les déprécations et les modèles internes ». So: Copilot accepts a list per role like every host, which covers deprecations and internal models; its shipped preferred models are not changed by this CR (each role keeps today's model, a list of one); which shipped lists Copilot gets is grilled later, out of this CR.
13. model-lists-Q8: **Astra** (the user's words): « GPT 6.2 Astra ou le plus proche ». So: the OpenAI entry of the strong roles and of the escalations is GPT-6.2 Astra, else the closest Astra (`gpt-6-astra` is in Copilot's catalog); GPT-6.1 Sol no longer stands in. The writer checks which identifiers exist and says what it could not check.
14. model-lists-Q9: **A yes outside the list.** A: with the user's explicit yes for that model an agent may start on a model outside its role's list; the rule reads "no model outside the role's list without the user's yes to that model".
15. model-lists-Q10: **Another spelling** (the user's words): « Je ne sais pas. Tu es dans T3code cherche comment faire et teste. Dans copilot c’est gpt-6.2-astra par exemple ». Tried by the Chief of Staff on T3 Code, 2026-12-08, with `delegate_task`: (a) `claudeAgent` + `claude-sonnet-5.5` started and ran `claude-sonnet-5-5` (`executedModel`); (b) `antigravity` + `claude-sonnet-5.5` refused, code `model_unavailable`, "Model claude-sonnet-5.5 is not advertised by provider antigravity. Advertised models: ..."; (c) `claudeAgent` + `gpt-6.2-astra` refused the same way, naming the advertised models. So a provider cannot be relied on to accept another spelling. Consequence for the specification: chantier matches a listed model against the offered ids treating `.` and `-` in a version as the same, and prints the provider's own offered spelling for the start; a `model_unavailable` refusal is an "unavailable" that moves to the next entry; none left: stop and say it. Not tried: a Copilot or OpenAI provider on T3 Code (none enabled here).
16. model-lists-Q11: **Which provider.** A: the parent that starts the agent keeps its own provider when it offers the model.
17. model-lists-Q13: **A limit on the Chief of Staff's own session.** A: it gives the exact refusal and names no model.
18. model-lists-Q12: **A list changed during a batch** (the user's words): « Pour moi comme la réponse au modèle à utiliser vient du CLI ça doit être immédiatement pris en compte au prochain lancement ». So: the lists are read live; a change applies at the next start. How the CLI hands the model at each start is being confirmed with the user.
19. Settled by the Chief of Staff, told to the user (they may change them): the Retro critic's `medium` effort applies to whichever model of its list runs; the published API stays protocol 1, the `fallback` field kept and always empty.
20. model-lists-Q14: **The model at each start.** Yes (the user's « Super », 2026-12-08, to the Chief of Staff's proposal): at a start one command only, `brief`, gives the prompt, the chosen model, the next ones and the effort, read live; `playbook` stays for looking at and checking the setting, and no start depends on it.

For the writer: rewrite `03-change-spec.md` to match points 11 to 20. The second CR is `1-inbox/models-command-and-editor` (point 11): leave its command and board editor out.
21. model-lists-Q15: **A Copilot model outside the catalog.** A: a user's list accepts any well-formed identifier; a refusal at the start moves to the next entry; a typo shows only at the start (2026-12-08).

For the writer: apply point 21.

## Answers after the spec critic's second pass (2026-12-08)

22. model-lists-Q16: **Astra entries.** B: `gpt-6.2-astra` only; `gpt-6-astra` is not added.
23. model-lists-Q17: **Escalation with no usable model.** A: that unit stops, chantier says which models failed and asks the user.
24. model-lists-Q18: **A T3 Code user with none of the three families.** A: stop, and the line also says that `model: inherit` runs the parent's model.

## Spec-critic fixes of the second pass (apply each, or say why not)

- F5. Known gaps: no Gemini batch (Foreman, Driver, then its workers) was run unless one was seen; the board Griller's T3 Code list has no effect today (`board/griller_host.py`).
- F6. The PR records the point 15 trials and the `thought_level` listing, dated, in `docs/proofs/t3code.md`.

For the writer: apply points 22 to 24, F5 and F6. CR-581 (`foreman-model-without-asking`) merged into main on 2026-12-08: read the code at that head.

## The user's correction while CR-584 is worked (2026-12-08)

The user, verbatim: "pour tous les critiques, si fable n est pas dispo (organisation desactivant les modeles les plus chers), met quand meme du Opus. Pareil, si Astra nest pas dispo il faut utiliser Sol. Dans copilot ou T3Code on preferera pour les modele Fable > Neon > Astra > Opus > Sol"

What it changes against the specification as written (the Chief of Staff's reading):

- Critics are `retro-critic` and `spec-critic`. Both get the same shipped list.
- T3 Code and Copilot: `claude-fable-5-2` > `gemini-4-neon` > `gpt-6.2-astra` > `claude-opus-5-5` > `gpt-6.1-sol` (each host's own spelling of the ids). This replaces the critics' three-column row, "Copilot: unchanged models" for the two critics, and the spec critic's Opus as first model.
- Claude Code: Fable 5.2, then Opus 5.5 when Fable is not available (an organisation may disable the dearest models).
- `agents/spec-critic.md` therefore moves to Fable like `agents/retro-critic.md`; "Fable on request" for the spec critic no longer holds.
- The other roles' lists are unchanged.
