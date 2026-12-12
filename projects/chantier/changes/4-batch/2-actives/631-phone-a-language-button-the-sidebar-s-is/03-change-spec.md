# Change Specification: a language button on the phone

Short name: `phone-language`

## Behaviour
- At 760px or less, and on every width where the sidebar is hidden, the board shows a language button that switches French and English exactly as the desktop button does, and shows the name of the other language.
- It sits in the phone's top bar (`.phonebar`), at the end, and stays in reach on every page; it takes no slot in the bottom bar.
- The desktop is unchanged: one button only per screen (the sidebar's on a desktop, the phone's on a phone; never both visible).
- The choice is kept as it is today (and `?lang=` still sets it).

## Where
`clients/web/` (read its `DESIGN.md` first and keep it true: the phone section and the foot of the sidebar). `index.html` (`.phonebar`), `js/main.js` (`[data-lang]` already delegates the click), `css/shell.css`, `css/sidebar.css`, the words in `i18n/en.js` and `fr.js` (reuse `lang.switch`).

## Acceptance
- A test that the phone's button exists and that a click changes the language, on a touch emulation at 390px; at 1280px only the sidebar's is visible.
- Screenshots (phone, both languages) in the PR per `.agents/guidelines/screenshots.guidelines.md`; the PR says "not tried on a real phone".
- The long gate applies (the web client ships in the CLI package).
