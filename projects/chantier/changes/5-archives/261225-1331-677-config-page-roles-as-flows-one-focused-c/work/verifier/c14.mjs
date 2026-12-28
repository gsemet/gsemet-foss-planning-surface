// Read-only check of the web client's words and tokens at the head (C14).
// usage: node c14.mjs <web folder of the head> <web folder of the base>
import { readFileSync, readdirSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
import { join } from 'node:path';

const [head, base] = process.argv.slice(2);
const load = async (root, name) => (await import(pathToFileURL(join(root, 'js/i18n', name)))).default;
const walk = (dir) => readdirSync(dir, { withFileTypes: true })
  .flatMap((d) => (d.isDirectory() ? walk(join(dir, d.name)) : [join(dir, d.name)]));

const en = await load(head, 'en-board.js');
const fr = await load(head, 'fr-board.js');
const wasEn = await load(base, 'en-board.js');
const only = (a, b) => Object.keys(a).filter((k) => !(k in b));
console.log('en keys', Object.keys(en).length, 'fr keys', Object.keys(fr).length);
console.log('in en, not fr:', only(en, fr), 'in fr, not en:', only(fr, en));
const added = only(en, wasEn);
console.log('new keys against the base:', added.length, 'removed:', only(wasEn, en).length);
console.log('new keys whose fr text equals en:', added.filter((k) => en[k] === fr[k]).map((k) => `${k}=${en[k]}`));

const code = walk(join(head, 'js')).filter((f) => !f.includes('i18n')).map((f) => readFileSync(f, 'utf8')).join('\n')
  + readFileSync(join(head, 'index.html'), 'utf8');
const literal = [...code.matchAll(/\bt\(\s*['`](config\.[A-Za-z0-9_.]+)['`]/g)].map((m) => m[1]);
console.log('config.* keys asked literally:', new Set(literal).size, 'with no word:', [...new Set(literal)].filter((k) => !(k in en)));
const prefixes = [...new Set([...code.matchAll(/[`'](config\.[A-Za-z0-9_.]*?)(?:\$\{|['`]\s*\+)/g)].map((m) => m[1]))];
const unused = Object.keys(en).filter((k) => k.startsWith('config.'))
  .filter((k) => !code.includes(`'${k}'`) && !code.includes(`\`${k}\``) && !prefixes.some((p) => p !== 'config.' && k.startsWith(p)));
console.log('built-key prefixes:', prefixes);
console.log('config.* words no code names:', unused);

const css = (root) => walk(join(root, 'css')).map((f) => readFileSync(f, 'utf8')).join('\n');
const defined = (text) => new Set([...text.matchAll(/^\s*(--[A-Za-z0-9-]+)\s*:/gm)].map((m) => m[1]));
const now = defined(css(head));
const then = defined(css(base));
console.log('custom properties defined now and not at the base:', [...now].filter((p) => !then.has(p)));
