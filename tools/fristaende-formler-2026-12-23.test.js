// Omgång 64: fristående formler i facit står i en egen ruta som kan rullas i sidled, och delarna
// a), b) … är märkta på samma sätt i alla facit.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const BANKER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
function kort(b) {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', b + '.js'), 'utf8'))(w);
  return Object.values(w)[0];
}
const facit = (q) => [q.s, ...(q.spelDelar || []).map((d) => d.s)].filter((s) => typeof s === 'string');

for (const b of BANKER) {
  test(`${b}: formler i ruta, enhetliga delmärken och hela taggar`, () => {
    const fel = [];
    for (const q of kort(b)) for (const s of facit(q)) {
      const utan = s.replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<div class="facit-matte">[\s\S]*?<\/div>/g, '');
      if (/\\\[/.test(utan)) fel.push(`${q.id}: formel utanför facit-matte`);
      if (/\.\s*\\\]/.test(s)) fel.push(`${q.id}: punkt sist i formeln`);
      if (/<p>\s*<strong>\s*[a-h]\)\s*<\/strong>\s*<\/p>/.test(s)) fel.push(`${q.id}: delmärke som eget stycke`);
      if (/data-facit-revision|<p>\s*<\/p>/.test(s)) fel.push(`${q.id}: rest av gammal märkning`);
      if ((s.match(/<div\b/g) || []).length !== (s.match(/<\/div>/g) || []).length) fel.push(`${q.id}: obalanserade div`);
      for (const m of s.matchAll(/\\begin\{aligned\}([\s\S]*?)\\end\{aligned\}/g)) {
        if (!m[1].replace(/&(?:lt|gt|amp);/g, '').includes('&')) fel.push(`${q.id}: aligned utan justering`);
      }
    }
    assert.deepEqual(fel, []);
  });
}
