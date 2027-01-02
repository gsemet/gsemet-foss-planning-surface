# After "Replace", the next match may stay out of view

Found while specifying `page-own-scrolls-taken-back` (2026-12-23), by reading the code only, not run: "Replace, then go to the next match" may leave a far match out of view. It changes where the page rests after an edit, so it is kept out of that change.
