# Answers

- **Grid:** shows the whole photo library, newest at the bottom like the iOS Photos app, with continuous scrolling.
- **Open a photo:** a tap opens it full screen.
- **Paper:** the print preview offers a format picker (10x15 cm / 4x6 in, 13x18 cm, A4, ...); the user chooses.
- **Date:** the capture date of the photo (fallback: creation date), small, centered at the bottom, formatted for the device's language (e.g. "19 December 2026").
- **Printing:** the first CR includes real printing: from the preview, a button opens the iOS print sheet (AirPrint).
- **Look:** very close to the iOS Photos app.
- **Where it runs:** implementation drivers on the MacBook Pro; planning on the surface.- **Multi-selection (supersedes the one-photo-at-a-time idea):** in scope now. A Select mode like Photos, then Print for all the chosen photos (the preview and AirPrint cover the whole selection).
- **Access to the library:** denied: a screen explains why access is needed, with a button to Settings. Limited: the grid shows only the authorized photos.
- **Devices:** iPhone only; iPad is not supported in this CR.
- **Proof (on the MacBook Pro):** unit tests (date, paper formats), then the app run in the iOS simulator with screenshots of the grid, the full-screen photo and the print preview.
- **Agentic base (same CR):** the repository gets the foundations to be extended by agents: a minimal `AGENTS.md` (always-applicable rules, as short as possible) and a `constitution.md` (rules for changing the project: how to build, how to add a patch, iOS technology conventions, plus easily avoidable pitfalls). Both kept as small as possible: trust the models with modern conventions, note only the small, easily avoided problems.

Destination: next batch
