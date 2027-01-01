# Fix just mutation-core, broken with the locked TypeScript

just mutation-core does not run on main: its checker's self-test fails to load typescript/unstable/sync with the locked TypeScript 7.1.2 (seen during CR-758, pre-existing).