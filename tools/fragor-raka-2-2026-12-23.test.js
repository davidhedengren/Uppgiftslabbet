/* Kvalitetslyftet omgång 126: dubbla frågor ställs direkt, och enheten står vid svarsrutan, inte i instruktionen.
   Se tools/fragor-raka-2-2026-12-23.py. */
const { test } = require('node:test'), assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const ROT = path.join(__dirname, '..');
const bank = f => { const w = {}; new Function('window', fs.readFileSync(path.join(ROT, f + '.js'), 'utf8'))(w); return Object.values(w).find(Array.isArray); };
const FILER = ['uppgifter', 'uppgifter2', 'uppgifterma1', 'uppgiftermatf1', 'uppgiftermato1', 'uppgiftermato2'];
const fragor = q => [q.t, ...(q.spelDelar || []).flatMap(d => [d.t, d.fraga])].filter(Boolean).join(' ');

test('Inga frågor av typen "Bestäm när … och ange det största värdet"', () => {
  const fel = [];
  for (const f of FILER) for (const q of bank(f)) {
    if (q.historisk) continue;
    const m = fragor(q).match(/Bestäm (?:när|hur många av varje|vilken (?:modell|kurva|massa|temperatur)|vilket värde|hur stort? (?:kraft|felet))[^.<]*/);
    if (m) fel.push(`${f} ${q.id}: ${m[0]}`);
  }
  assert.deepEqual(fel, []);
});

test('Instruktionen säger inte "Svara i mg/h" när rutan rättas automatiskt', () => {
  const ENH = /(?:Svara|Ange [^.]*) i (?:hela )?(?:minuter|timmar|sekunder|månader|år|veckor|dygn|liter|kr|tusen kronor|kilometer|°C(?:\/min)?|m²|(?:cm³|mg|g|kr|kWh|fynd|medlemmar|ärenden|individer)\/[a-zåäö²]+)(?=[ .,]|$)/;
  const fel = [];
  const koll = (id, instr, ratt) => { if (instr && ENH.test(instr) && ratt != null) fel.push(id + ': ' + instr); };
  for (const f of FILER.slice(2)) for (const q of bank(f)) {
    if (q.historisk || q.alternativ) continue;
    koll(`${f} ${q.id}`, q.kgInstruktion, q.rättSvar);
    (q.spelDelar || []).forEach((d, i) => koll(`${f} ${q.id}${d.etikett}`, d.kgInstruktion, d.rättSvar ?? (Array.isArray(q.rättSvar) ? q.rättSvar[i] : null)));
  }
  assert.deepEqual(fel, []);
});

test('Lika många enheter som svar, och 6.175 räknas i kPa', () => {
  const Q = new Map(bank('uppgiftermato1').map(q => [q.id, q]));
  for (const id of ['2.780', '2.781', '2.782', '2.783', '2.784', '2.786', '2.787', '2.788', '2.789', '2.790', '2.791', '2.792', '2.793', '2.794', '2.796', '2.797', '2.799', '2.820', '2.821'])
    assert.equal(Q.get(id).svarEnhet.length, Q.get(id).rättSvar.length, id);
  const gas = bank('uppgifter').find(q => q.id === '6.175');
  assert.ok(Math.abs(gas.rättSvar - 100 * 1.2 / 0.6 * 500.15 / 300.15) < 0.01);
  assert.equal(gas.svarEnhet, 'kPa');
});

test('6.175: svaret med 273 i stället för 273,15 följer med till kPa', () => {
  const w = {}; new Function('window', require('node:fs').readFileSync(require('node:path').join(__dirname, '..', 'uppgifter.js'), 'utf8'))(w);
  const q = w.BANK.find(x => x.id === '6.175');
  require('node:assert/strict').ok(Math.abs(q.rättSvar273 / q.rättSvar - 1) < 0.001);
});
