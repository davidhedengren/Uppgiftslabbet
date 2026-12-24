// Kvalitetslyftet omgång 224: det som står under svarsrutan är aldrig svaret på frågan.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const FILER = { fy1: 'uppgifter', fy2: 'uppgifter2', ma1: 'uppgifterma1', matf1: 'uppgiftermatf1', mato1: 'uppgiftermato1', mato2: 'uppgiftermato2' };
const bank = Object.fromEntries(Object.entries(FILER).map(([kurs, fil]) => {
  const w = {};
  new Function('window', fs.readFileSync(path.join(__dirname, '..', `${fil}.js`), 'utf8'))(w);
  return [kurs, Object.values(w).find(Array.isArray).filter((q) => !q.historisk)];
}));
const kort = (kurs, id) => bank[kurs].find((q) => q.id === id);
const UPP = '⁰¹²³⁴⁵⁶⁷⁸⁹';
const tal = (h) => {
  const t = String(h || '').replace(/<[^>]+>/g, ' ').replace(/[\u00a0\u202f]/g, ' ').replace(/−/g, '-')
    .replace(/\s*·\s*10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)/g, (m, e) => 'e' + [...e].map((c) => (c === '⁻' ? '-' : UPP.indexOf(c))).join(''));
  return [...t.matchAll(/(?<![\w,])-?(?:\d{1,3}(?: \d{3})+|\d+)(?:,\d+)?(?:e-?\d+)?/g)].map((m) => +m[0].replace(/ /g, '').replace(',', '.'));
};
const platt = (r) => (Array.isArray(r) ? r.flatMap(platt) : [r]);

test('inget numeriskt svar står i instruktionen', () => {
  const fel = [];
  for (const kurs in bank) {
    for (const q of bank[kurs]) {
      const kolla = (id, svar, instruktion) => {
        for (const a of platt(svar)) {
          if (typeof a !== 'number' || (Number.isInteger(a) && Math.abs(a) < 13)) continue;
          if (tal(instruktion).some((b) => b && Math.abs(b - a) <= Math.abs(a) * 0.005)) fel.push(`${kurs} ${id}: ${a}`);
        }
      };
      kolla(q.id, q.rättSvar, q.kgInstruktion);
      const delar = q.spelDelar || [];
      delar.forEach((d, i) => kolla(q.id + d.etikett, d.rättSvar ?? (Array.isArray(q.rättSvar) && q.rättSvar.length === delar.length ? q.rättSvar[i] : null), d.kgInstruktion));
    }
  }
  assert.deepEqual(fel, []);
});

test('exemplet på skrivsätt är inte svaret', () => {
  const fel = [];
  for (const kurs in bank) {
    for (const q of bank[kurs]) {
      const ex = /[Ss]kriv ((?:sqrt|ln|lg|sin|cos)\([^)]*\)|\S*[\^/*]\S*) för /.exec(q.kgInstruktion || '');
      if (ex && platt(q.rättSvar).some((s) => typeof s === 'string' && s.replace(/\s/g, '') === ex[1])) fel.push(`${kurs} ${q.id}`);
    }
  }
  assert.deepEqual(fel, []);
});

test('facit hänvisar inte till en tabell som inte finns', () => {
  for (const id of ['2.104', '2.169', '2.188', '3.132']) assert.doesNotMatch(kort('fy1', id).s, /tabellen/i, id);
});

test('Fy2 2.85: punkten är ritad närmare högtalaren med det kortare avståndet', () => {
  const t = kort('fy2', '2.85').t;
  const cy = +/<circle cx="[\d.]+" cy="([\d.]+)" r="5\.2"/.exec(t)[1];
  assert.ok(cy < 100, String(cy));
});
