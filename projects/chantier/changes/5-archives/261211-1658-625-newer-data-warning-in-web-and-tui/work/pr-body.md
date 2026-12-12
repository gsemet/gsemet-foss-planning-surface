## Summary

A web board or a `chantier live` left running while chantier is updated reads data written by a newer version and gives no clear sign of it. Both now say so in a permanent banner, and the board acts on nothing until it is restarted on the newer build. Each page keeps showing what it can read. Only a really higher version number counts.

## Deliverables

- A banner on every page of the web board and at the top of `chantier live` (and first in `--once`): some data was written by a newer chantier, with the cause, and the remedy (`chantier serve --restart`, or restart `chantier live` when only the TUI is older).
- A read-only board while the finding holds: writes, Griller sends, configuration saves and every remote command are refused with one line that names the remedy. Reads, stopping a Griller run, the writer's sync and stopping the server stay allowed.
- A new `newer` field on `board.get` and the `board` topic, `null` or `{since, running, cause}`.

```
newer data found (any one cause, kept until the process ends)
  own build's __version__ higher on disk (checked at most every 60 s)
  higher journal v, batch.json version, batch-NN.json / waits.json / issues.json / summary.json schema
  higher version declared by a chantier client holding the private key
        |
        v
board.newer set --> banner (web, chantier live) + write ops refused (409)
        |
        v
chantier serve --restart on the newer build --> finding gone
```

Home page

| Before (`6a0e121`) | After (`0d41fc7`) |
|---|---|
| ![before-home-pc](https://github.com/user-attachments/assets/6faa455f-2718-41f3-b93a-a633fa86f6fc) | ![after-home-pc](https://github.com/user-attachments/assets/49c4e6ff-8716-4bc6-9c92-83d6e8845bad) |

Triage page

| Before (`6a0e121`) | After (`0d41fc7`) |
|---|---|
| ![before-triage-pc](https://github.com/user-attachments/assets/df04ea20-5bae-4e4a-a7a2-00f35ead7340) | ![after-triage-pc](https://github.com/user-attachments/assets/b1e7f014-5a6f-4cd6-bb9a-bc409c7fe1ad) |

Configuration page

| Before (`6a0e121`) | After (`0d41fc7`) |
|---|---|
| ![before-config-pc](https://github.com/user-attachments/assets/f8330b0c-10aa-43d0-9027-18109baca573) | ![after-config-pc](https://github.com/user-attachments/assets/9d7a115c-5bee-4226-b922-7f52828b4ae8) |

Phone width

| Before (`6a0e121`) | After (`0d41fc7`) |
|---|---|
| ![before-home-phone](https://github.com/user-attachments/assets/26eb5272-911b-4f70-a20c-25ac65923a53) | ![after-home-phone](https://github.com/user-attachments/assets/b5942992-818d-4d27-b3bd-e4e76edb0c3b) |

`chantier live --once`

| Before (`6a0e121`) | After (`0d41fc7`) |
|---|---|
| ![before-tui-live-once](https://github.com/user-attachments/assets/6241e1d0-abef-4363-a923-ff3a7f1d7039) | ![after-tui-live-once](https://github.com/user-attachments/assets/ba7e2fd8-d3d4-4bc9-a380-e4cac099c3b4) |

A `chantier live` older than its board (after, `0d41fc7`; the base has no such line):

![after-tui-own-older](https://github.com/user-attachments/assets/accd58b1-dab7-4f0b-ba14-2d78e23b0d49)

## Blast radius

Writes to the board go through one new check, and several record readers report a higher version. A wrong finding would make a board read-only until restarted; `chantier serve --restart` and reverting the commit both undo it. No file format changes.

Grade: 2

## Autonomous decisions

- The finding is held once per process, so the readers that have no server context can report it; command-line runs set it too, with no effect.
- A direct API write that is itself the first read of a newer `summary.json` passes once: the refusal is checked before the handler runs.
- Two test ceilings on the size of the help texts are raised to hold the new line of the restart topic.

## Known gaps

- A newer installed plugin copy updated by a host may not be found through the build's own version: only a checkout is proved. The other causes still apply.
- A build whose files change at the same version number is not detected, on purpose.
- Keyboard shortcuts that reach a write are not all disabled in the web client; the server refuses them.
- The web client's tests are static (markup, translation keys, refreshed fields): no test runs its JavaScript. The banner and the disabled controls were checked in a browser at `0d41fc7`.

<details>
<summary>Details</summary>

## Changes

- `core/newer_data.py`: the sticky first-cause finding and the version comparison.
- Readers that already open the versioned files report a higher value; WebSocket `hello` and HTTP `User-Agent` report a higher client, private key only.
- `board/api/ops.py`: an allow-list while the finding holds, so an op added later is refused by default.
- Web client: banner in the header's notice area, write controls disabled, "The newer-data notice" in `DESIGN.md`.
- TUI: wrapped banner rows above the header, plus its own check of the server's version.
- Documents: `AGENTS.md`, `docs/server-api.md`, the board restart help topic.

## Human decisions

- The warning is a permanent banner at the top of every web page and of the TUI, until the restart.
- While the board is older than the data it is read-only.
- Only a really higher version number counts: no comparison of files or data at the same version.
- A remote command is refused entirely, reads included, with a line that says to restart on the server's machine.

## Impacts

- A remote CLI or other chantier client of a higher version, connecting with the private key, makes the board read-only for everyone until its restart.

## Test plan

- [x] New tests in `tests/test_newer_data.py` (they fail on the previous code)
- [x] Local gates at `0d41fc7`: `just scenario` passed
- [x] Evidence: before at `6a0e121`, after at `0d41fc7`
- [x] Review: approved at `0d41fc7` (carried from `d9d8f9d`)
- [x] Verified at `0d41fc7`
- [x] CI green at `0d41fc7`

</details>

## Internal references

CR-625, `newer-data`.
