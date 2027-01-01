// Probe for CR-767 red 2: keeps one core busy for the given milliseconds, then exits on its own.
"use strict";
const end = Date.now() + Number(process.argv[2] || 30000);
while (Date.now() < end) {}
