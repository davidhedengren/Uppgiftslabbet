// Kvalitetslyftet, omgång 230: frågan säger vad t är och i vilken enhet.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const FILER = { fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', ma3c: 'uppgiftermato1', ma4: 'uppgiftermato2' };
const bank = {};
for (const [k, f] of Object.entries(FILER)) {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w);
  bank[k] = Object.values(w).find(Array.isArray).filter(q => !q.historisk);
}
const kort = (k, id) => bank[k].find(q => q.id === id);
const fragor = q => [q.t, ...(q.spelDelar || []).map(d => d.t || (q.spelIntro || '') + d.fraga)].filter(Boolean)
  .map(t => t.replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' '));
const alla = Object.entries(bank).flatMap(([k, l]) => l.map(q => [k, q]));

test('en variabel är ett antal dagar eller år, inte "är dagar"', () => {
  const fel = alla.filter(([, q]) => fragor(q).some(t =>
    /där \\\([a-zA-Z]\\\) är (år|dagar|timmar|minuter|sekunder|månader|veckor|dygn)(?!\p{L})/u.test(t)));
  assert.deepEqual(fel.map(([k, q]) => k + ' ' + q.id), []);
});

test('läge och höjd som funktion av tiden säger vad t är', () => {
  for (const id of ['3.955', '3.984']) assert.match(kort('ma3c', id).t, /meter efter \\\(t\\\) sekunder/);
  for (const id of ['3.137', '3.138']) assert.match(kort('fy2', id).t, /\\\(t\\\) är tiden i sekunder/);
  assert.match(kort('ma4', '2.689').t, /vinkeln \\\(30t\\\) är i grader/);
});

test('ingen formel i Ma4 inleds med "Funktionen" och avslutas med "är given"', () => {
  const fel = bank.ma4.filter(q => fragor(q).some(t => /Funktionen \\\[[^\]]*\\\] är given/.test(t)));
  assert.deepEqual(fel.map(q => q.id), []);
});

test('tåg och cyklister accelererar rimligt i sträckmodellerna', () => {
  const fel = [];
  for (const [k, q] of alla) for (const t of fragor(q)) {
    const m = t.match(/(?<!\p{L})(tåg|cyklist)[^.]*\.?[^.]*?[sx]\(t\)=([^\\]*?)t\^2/iu);
    if (!m) continue;
    const a = 2 * (parseFloat((m[2].match(/(\d+(?:\{,\}\d+)?)$/) || ['', '1'])[1].replace('{,}', '.')));
    // Cyklisten i 2.1646 rullar nedför en backe.
    if (a > 3 && q.id !== '2.1646') fel.push(k + ' ' + q.id + ' ' + a);
  }
  assert.deepEqual(fel, []);
});

test('sensorkortet räknar gånger under ett varv', () => {
  const q = kort('ma4', '1.529');
  assert.equal(q.rättSvar, 6);
  let n = 0;
  for (let v = 0; v < 360; v++) if (Math.abs(Math.cos((3 * v - 60) * Math.PI / 180)) < 1e-9) n++;
  assert.equal(n, 6);
  assert.match(q.t, /under ett varv/);
});
