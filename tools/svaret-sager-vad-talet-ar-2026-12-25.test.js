/* Kvalitetslyftet omgång 291: textfrågor får ett svar som säger vad talet är. Raderna finns i .txt-filen med samma namn. */
const {test} = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const FILER = {matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2'};
const B = Object.fromEntries(Object.entries(FILER).map(([k, f]) => { const w = {}; new Function('window', fs.readFileSync(path.join(__dirname, '..', f + '.js'), 'utf8'))(w); return [k, new Map(Object.values(w).find(Array.isArray).map(q => [q.id, q]))]; }));
const rader = fs.readFileSync(path.join(__dirname, 'svaret-sager-vad-talet-ar-2026-12-25.txt'), 'utf8').split(/\r?\n/).filter(r => r && !r.startsWith('#'));

test('svarsraderna i listan står i kortet och i delkortet', () => {
  assert.ok(rader.length >= 55);
  for (const rad of rader) {
    const [nyckel, svar] = rad.split(' | '), [, kurs, id, del] = nyckel.match(/^(\w+) ([\d.]+)([a-z]?)$/), q = B[kurs].get(id);
    assert.ok(q.s.includes(`Svar:</strong> ${svar}</p>`), nyckel);
    if (del) assert.ok(q.spelDelar.find(d => d.etikett === del).s.includes(`Svar:</strong> ${svar}</p>`), nyckel + ' delkortet');
  }
});

test('det rätta talet finns kvar i svaret', () => {
  for (const rad of rader) {
    const [nyckel, svar] = rad.split(' | '), [, kurs, id, del] = nyckel.match(/^(\w+) ([\d.]+)([a-z]?)$/), q = B[kurs].get(id);
    const r = del ? [q.rättSvar].flat()['abcdef'.indexOf(del)] : [q.rättSvar].flat()[0];
    if (typeof r !== 'number') continue;
    const tal = (svar.replace(/−/g, '-').replace(/\{,\}/g, ',').match(/-?\d+(?:,\d+)?/g) || []).map(t => +t.replace(',', '.'));
    assert.ok(tal.some(t => Math.abs(t - r) <= Math.max(0.01, Math.abs(r) * 0.005)), `${nyckel}: ${r} saknas i "${svar}"`);
  }
});
