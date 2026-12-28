# CR-660 before and after

Before: `1c95153181efd780a7314edf1e6b50719569c49a` (origin/main). After: `9279f80228d9c7606390f5b7d4cf595bbb03d1f6` (PR head).

| Diagram | Before | After | Shows |
| --- | --- | --- | --- |
| `docs/how-chantier-works.svg` | `how-chantier-works-before-1c95153.png` | `how-chantier-works-after-9279f80.png` | Foreman mode box: "Sonnet 5.5 by default" becomes "Sonnet 5.6 by default" |
| `docs/how-chantier-works-simple-foreman.svg` | `how-chantier-works-simple-foreman-before-1c95153.png` | `how-chantier-works-simple-foreman-after-9279f80.png` | Foreman box: the same change |

Reproduce: read each side with `git show <sha>:docs/<name>.svg`, open it alone in Playwright's Chromium with a viewport of the SVG's width and height and `device_scale_factor=2`, take the page screenshot.

Look: all four images opened; the text is legible and fits its box, only the version differs, no username or home path shows.
