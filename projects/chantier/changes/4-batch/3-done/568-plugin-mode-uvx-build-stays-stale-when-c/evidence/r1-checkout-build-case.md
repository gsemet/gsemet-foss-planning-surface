# CR-568 round 1: the scenario case `checkout_build`, run on a throwaway commit of the round's changes (Windows 11, uv 0.13.6)

`parallel` unit: 319/319 checks, 297.0 s (budget 380). Paths under the unit's temporary world are written `<world>`.

```text
## 19f. A checkout's plugin build points at its source (its own uv cache, so a download)
    $ uvx --from <world>/cb/c chantier --skill <world>/cb/c/skills/chantier help  → exit 0
      topics: 193; help <topic> prints one, help --for <role> lists a role's
- [x] `help`'s printed line is edited in the throwaway copy (one)
    $ uvx --from <world>/cb/c chantier --skill <world>/cb/c/skills/chantier help  → exit 0
      topics one: 193; help <topic> prints one, help --for <role> lists a role's
- [x] a plugin-mode call of a checkout prints an edit of its source, with no version change
    $ uv sync --locked --project <world>/cb/c  → exit 0
- [x] `help`'s printed line is edited in the throwaway copy (twice)
    $ uv sync --locked --check --project <world>/cb/c  → exit 0
    $ uvx --from <world>/cb/c chantier --skill <world>/cb/c/skills/chantier help  → exit 0
      topics twice: 193; help <topic> prints one, help --for <role> lists a role's
- [x] after a sync and a further edit the dev check stays green and the plugin call prints the newest line
- [x] the checkout's `git status` lists only the edited source file
    $ uvx --from <world>/cb/n chantier --skill <world>/cb/n/skills/chantier help  → exit 0
      topics: 193; help <topic> prints one, help --for <role> lists a role's
- [x] `help`'s printed line is edited in the throwaway copy (one)
    $ uvx --from <world>/cb/n chantier --skill <world>/cb/n/skills/chantier help  → exit 0
      topics: 193; help <topic> prints one, help --for <role> lists a role's
- [x] a copy with no `.git` keeps its build: the same edit and call print the old line
    $ uvx --from git+file://<world>/cb/c@e91d6ddfaff9cd2d303a4f0326b9dab939cb8617 python -c import chantier, pathlib; site = pathlib.Path(chantier.__file__).parents[1]; print(site.name); print(len(list(site.glob('_chantier_checkout.pth'))))  → exit 0
      site-packages
      0
- [x] a `git+file://` build, made from uv's cache, holds the package copy and no `.pth` file
```

Without the remedy (the base's `pyproject.toml`, no hook), the same case alone: 6 checks pass, 2 fail, each printing the old line (`topics: 193; ...`): "a plugin-mode call of a checkout prints an edit of its source" and "after a sync and a further edit ... prints the newest line".
