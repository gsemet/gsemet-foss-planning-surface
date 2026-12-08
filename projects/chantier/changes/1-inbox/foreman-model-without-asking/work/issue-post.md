Accepted.

- The Foreman gets a configured default model: Sonnet at medium effort, changeable like the other roles' models, and shown by `playbook`.
- The Chief of Staff's rules require it to check that the Foreman starts with that model and effort.
- Any agent or session on a model other than the configured one needs your explicit yes to a direct question that names the role, the model and the effect on cost. A model you configured yourself already counts as that yes.

Left out: the CLI does not check or refuse the model a session runs on, and context limits do not change.

No date yet; the pull request will be linked here.

<details>
<summary>Plan</summary>

**What changes for you.** A new Foreman starts on Sonnet at medium effort unless you configure another model. Nothing starts on a different model without your explicit yes.

**Limits.** The protection is a rule the Chief of Staff follows, not a check by the CLI: an agent that ignores the rule is not stopped.

**Docs.** The configuration documentation will list the Foreman's model and effort with the other roles.

</details>
