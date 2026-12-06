/* Builds foundry.html: template.html + content.json inlined.
   Run parse-export.js first (or `node build.js --parse`). */
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const here = __dirname;
if (process.argv.includes('--parse') || !fs.existsSync(path.join(here, 'content.json'))){
  execFileSync(process.execPath, [path.join(here, 'parse-export.js')], { stdio: 'inherit' });
}

const template = fs.readFileSync(path.join(here, 'template.html'), 'utf8');
const data = JSON.parse(fs.readFileSync(path.join(here, 'content.json'), 'utf8'));

// `<` escaped so nothing in the corpus can close the inline <script>;
// U+2028/U+2029 are literal line terminators inside JS string literals.
const LS = new RegExp(String.fromCharCode(0x2028), 'g');
const PS = new RegExp(String.fromCharCode(0x2029), 'g');
const json = JSON.stringify(data)
  .replace(/</g, '\\u003c')
  .replace(LS, '\\u2028')
  .replace(PS, '\\u2029');

const marker = '/*__DATA__*/null';
if (!template.includes(marker)) throw new Error('data marker missing from template.html');

const out = template.replace(marker, function(){ return json; });
const dest = path.join(here, 'foundry.html');
fs.writeFileSync(dest, out, 'utf8');

console.log('wrote', dest, (out.length / 1024).toFixed(0) + ' KB');
console.log('lessons', data.lessons.length, '· decks', data.decks.length,
            '· cards', data.decks.reduce((a, d) => a + d.cards.length, 0));
