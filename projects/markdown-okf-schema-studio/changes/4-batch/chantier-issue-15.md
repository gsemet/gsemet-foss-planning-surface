Bug: a costlier Foreman model can be started without asking the user

## What happened

On T3 Code, the Chief of Staff started the Foreman on a model far costlier than Sonnet. It read the
model from a loosely worded sentence of the user about "supervision", never asked a clear question,
and only mentioned the model in one line after the start. Nothing in the skill or the CLI stopped
it. The user did not accept that model, and found out from the cost report at the end of the batch,
where the Foreman was about a quarter of the spend.

Why nothing stopped it on this host:

- `config/chantier.defaults.yml` has no `foreman` role under `hosts.t3code.roles`, and
  `playbook` prints no Foreman line.
- The `start-foreman` host row takes an optional `modelSelection`, with no rule for its value.
- `help foreman-start` says nothing about the model.

## Long-term fix

1. In the skill (Chief of Staff card and `help foreman-start`): the Foreman, and any agent or
   session, runs the configured default model. Any other model needs a direct question to the user
   first (the host's question tool), naming the role, the model and its effect on cost, and an
   explicit yes. A vague or indirect phrase, a grant of autonomy, or a notice after the start is
   not a yes.
2. On every host, T3 Code included: give the Foreman a configurable default model (Sonnet), printed
   by `playbook` and carried by the `start-foreman` row, so the model is never left to the session's
   judgment.
3. If the CLI can see the model: refuse or flag a Foreman claim on another model without the
   user's recorded yes.

## Context

- chantier 0.16.0, host T3 Code with the Claude provider.
- The user asked for this report directly.
