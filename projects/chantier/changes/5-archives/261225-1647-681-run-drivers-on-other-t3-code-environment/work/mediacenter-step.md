# Your step on mediacenter (needed for C14, and for CR-684 C8)

Cost: one install and one or two sign-ins.

**Why.** T3 Code on mediacenter finds neither `claude` nor `codex`, so no agent can run there.

**Where.** A terminal on mediacenter, as the user that runs T3 Code.

**Do, and paste.**

```bash
curl -fsSL https://claude.ai/install.sh | bash
~/.local/bin/claude          # then type /login and sign in, then /exit
gh auth status || gh auth login
```

If `gh` is not installed: https://github.com/cli/cli/blob/trunk/docs/install_linux.md, then `gh auth login`.

**Then.** Restart T3 Code on mediacenter. If its Claude provider still says the CLI was not found, set
Settings, Providers, Claude, Binary path to the full path of `~/.local/bin/claude`.

**What you should see.** The Claude provider of mediacenter ready, with no "not found on PATH" line.

The restart and the binary path setting are untested here.

The rest (uv, the clone, the T3 project, the plugin at the PR's head, `chantier login`, the throwaway
surface and Board, the run) is the Driver's, through an agent started on mediacenter.
