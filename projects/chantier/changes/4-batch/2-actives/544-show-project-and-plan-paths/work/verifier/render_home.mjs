// Render the shipped client's Project block and Home with a real board payload, in node (no DOM needed).
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
const [, , web, payload, project, lang] = process.argv;
globalThis.localStorage = { getItem: () => null, setItem() {}, removeItem() {} };
globalThis.document = { documentElement: {} };
const js = (p) => import(pathToFileURL(`${web}/js/${p}`).href);
const store = await js('core/store.js');
const words = await js('model/words.js');
words.setLanguage(lang);
const board = JSON.parse(readFileSync(payload, 'utf8'));
Object.assign(store.snapshot(), { board, project, view: 'home' });
const { projectBlock } = await js('views/home-project.js');
console.log('--- projectBlock', lang);
console.log(String(projectBlock(store.snapshot())));
try {
  const home = await js('views/home.js');
  const out = String(home.render(store.snapshot()));
  const at = (re) => out.search(re);
  console.log('--- home render: offsets (project block, batch block)');
  console.log('pjt at', at(/class="pjt/), '; first block after tiles:', out.slice(out.indexOf('class="blocks"'), out.indexOf('class="blocks"') + 80));
} catch (e) { console.log('home render not run in node:', e.message); }
