// Kvalitetslyftet omgång 40: figurerna i Ma1 och Matf1 ska stämma med uppgiftstexten och får inte visa svaret.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const path = require('path');
const las = (fil, namn) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', fil), 'utf8'))(w); return w[namn]; };
const ma1 = las('uppgifterma1.js', 'BANKMA1');
const matf1 = las('uppgiftermatf1.js', 'BANKMATF1');
const fig = (s) => (String(s || '').match(/<svg[\s\S]*?<\/svg>/g) || []).join('');
const kort = (bank, id) => bank.find((q) => q.id === id);

test('träddiagrammen i frågan visar inte produkterna som eleven ska räkna ut', () => {
  const fel = ma1.filter((q) => q.id !== '5.656' && /y="240\.0"[^>]*fill="#f4f1fa"/.test([q.t, ...(q.spelDelar || []).map((d) => d.t)].map(fig).join(''))).map((q) => q.id);
  assert.deepEqual(fel, []);
});

test('lån A har rak amortering och lån B lika stora betalningar i figuren till 3.99', () => {
  const ytor = [...fig(kort(ma1, '3.99').t).matchAll(/<path d="M([^"]*)Z" fill="#(C9DAEA|F3CFC6)"/g)].map((m) => [...m[1].matchAll(/ (\d+\.\d)/g)].map((x) => +x[1]));
  assert.equal(ytor.length, 4);
  assert.equal(new Set(ytor[0]).size, 1, 'amorteringen i lån A är konstant');
  assert.equal(new Set(ytor[3].slice(0, 13)).size, 1, 'betalningen i lån B är konstant');
});

test('diametern ritas tvärs över hela cylindern', () => {
  for (const id of ['4.713', '4.715']) assert.doesNotMatch(fig(kort(ma1, id).t), /<line x1="130\.0"/, id);
});

test('fordonen och stegarna i Matf1 rör sig åt det håll som texten säger', () => {
  assert.match(fig(kort(matf1, '3.09').t), /kör söderut[\s\S]*kör österut/);
  assert.match(fig(kort(matf1, '3.112').t), /väster om korsningen och kör österut[\s\S]*kör norrut/);
  for (const id of ['3.19', '3.47']) for (const s of [kort(matf1, id).t, kort(matf1, id).s]) assert.match(fig(s), /<polygon points="172,210 182,205 182,215"/, id);
});

test('linjen y = 4 − x och ytan under den i Matf1 3.28 stämmer', () => {
  const f = fig(kort(matf1, '3.28').t);
  const y = (px) => (220 - px) / 45;
  const [, x1, y1, x2, y2] = f.match(/M(\d+) (\d+) L(\d+) (\d+)" fill="none"/).map(Number);
  for (const [px, py] of [[x1, y1], [x2, y2], ...[...f.match(/<path d="([^"]*)Z"/)[1].matchAll(/(\d+) (\d+)/g)].slice(0, 2).map((m) => [+m[1], +m[2]])]) assert.equal(y(py), 4 - (px - 60) / 60);
});

test('genitiv-s står aldrig som formel', () => {
  for (const [fil, namn] of [['uppgifter.js', 'BANK'], ['uppgifter2.js', 'BANK2'], ['uppgifterma1.js', 'BANKMA1'], ['uppgiftermatf1.js', 'BANKMATF1'], ['uppgiftermato1.js', 'BANKMATO1'], ['uppgiftermato2.js', 'BANKMATO2']]) {
    assert.deepEqual(las(fil, namn).filter((q) => /[A-Za-zÅÄÖåäö]:\\\((?:s|ens?|n|t)\\\)/.test(JSON.stringify(q).replace(/\\\\/g, '\\'))).map((q) => q.id), [], fil);
  }
});
