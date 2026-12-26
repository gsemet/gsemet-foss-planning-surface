// Probe the rows model at the worktree's head: the description's claims about the merge.
import { pathToFileURL } from 'node:url';

const root = process.argv[2];
const m = await import(
  pathToFileURL(
    `${root}/skills/chantier/scripts/cli/src/chantier/clients/web/js/model/environments.js`,
  )
);

const before = [
  { name: 'X', slots: 1, main: true },
  { name: 'Y', slots: 1 },
];
const rows = m.rowsOf(before);

const moved = m.marked(rows, 'e1', true);
console.log('mark moved X->Y, X removed by another writer:');
console.log(JSON.stringify(m.listValue(m.merged(rows, moved, m.rowsOf([{ name: 'Y', slots: 1 }])))));

const typed = rows.map((r) => (r.name === 'Y' ? { ...r, slots: '7' } : r));
console.log('same field edited by both (mine 7, theirs 9):');
const theirs = [before[0], { name: 'Y', slots: 9 }];
console.log(JSON.stringify(m.listValue(m.merged(rows, typed, m.rowsOf(theirs)))));

console.log('blank added row:');
console.log(JSON.stringify(m.listValue([...rows, m.blankRow('n1')])));
console.log('file row emptied:');
const emptied = rows.map((r) =>
  r.name === 'Y' ? { ...r, name: '', tags: '', slots: '', about: '' } : r,
);
console.log(JSON.stringify(m.listValue(emptied)));
